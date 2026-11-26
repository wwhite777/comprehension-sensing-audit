"""Refit article-page models and reproduce the earlier position-key comparisons."""
import ast
import hashlib
import json
import os
from pathlib import Path
import sys
import time
from datetime import datetime, timezone

REPO = Path(__file__).resolve().parents[2]
sys.path.append(str(REPO / 'scripts'))
from archive_paths import RESULTS, OUTPUT, HISTORICAL, read_archived_result as read_result

ARCHIVE = RESULTS / 'roamm'
ROOT = OUTPUT / 'roamm'
FEATURES = ARCHIVE / 'roamm_page_features.csv'
KEYMAP = ARCHIVE / 'keymap.csv'
PUBLIC = Path(os.environ['ROAMM_ITEM_FILE']) if 'ROAMM_ITEM_FILE' in os.environ else None
import loo_sensitivity as harness  # sets numerical library thread limits to one
import numpy as np
import pandas as pd
from sklearn.model_selection import GroupKFold
from threadpoolctl import threadpool_limits
from roamm_controls import Analysis, CONTRASTS, C_GRID, GAZE
from reader_sensitivity import interval
from loo_sensitivity import DIFF, GAZE as RAW, COMBINED, RESIDUAL, NESTED, POLICIES
DEMEAN = 'demeaned_gaze9_lr'
STAGES = ['old', 'A', 'B', 'C0', 'C1', 'C2', 'C3', 'C4']
R5PATH = Path(__file__).with_name('audit_r5_online_burden.py')
PUBLIC_HASH = '650b740e86ee4cd67d71d59e06727da49c3bef523847434f0c3a44fa9c38055e'


def read(path):
    return json.loads(path.read_text())


def save(obj):
    ROOT.mkdir(parents=True, exist_ok=True)
    (ROOT/'results_rekey.json').write_text(json.dumps(obj, indent=1, allow_nan=False) + '\n')


def say(message):
    print(datetime.now(timezone.utc).isoformat(), message, flush=True)


class KeyedAnalysis(Analysis):
    def __init__(self, frame, stage):
        super().__init__(frame)
        self.stage = stage
        if stage != 'old':
            self.items = (frame['reading'] + '_' + frame['page'].astype(str)).to_numpy()
        self.pools = {p: {} for p in ('difficulty', 'gaze_plus_difficulty')}
        self.encoder_counts = {'outer': set(), 'inner': set()}

    def difficulty(self, tr, te):
        train, test = super().difficulty(tr, te)
        n = len(np.unique(self.groups[tr]))
        counts = self.encoder_counts['outer' if n == 43 else 'inner']
        if self.stage == 'B':
            # The verified crossed design has one row per reader per item.
            page = pd.Series(self.y[tr]).groupby(self.items[tr])
            peers = page.transform('count').to_numpy() - 1
            assert np.all(peers == n - 1)
            train = (page.transform('sum').to_numpy() - self.y[tr]) / peers
            counts.add(n-1)
        elif self.stage.startswith('C'):
            split = GroupKFold(5, shuffle=True, random_state=int(self.stage[1:]))
            for donors, target in split.split(tr, groups=self.groups[tr]):
                donor_ids = np.unique(self.groups[tr[donors]])
                assert not np.intersect1d(donor_ids, self.groups[tr[target]]).size
                counts.add(len(donor_ids))
                _, train[target] = super().difficulty(tr[donors], tr[target])
        else:
            counts.add(n)
        if n == 43:
            held, = np.unique(self.groups[te])
            self.pools['difficulty'][held] = 1 - train
        return train, test

    def fit(self, kind, params, x, y, max_iter, context):
        clf = super().fit(kind, params, x, y, max_iter, context)
        model, held, *which = context.split('/')
        if model == COMBINED and which == ['outer']:
            self.pools['gaze_plus_difficulty'][held] = 1 - clf.predict_proba(x)[:, 1]
        return clf


def r4_indices():
    # R4 consumed seven 5-seed x 18-reader paired bootstraps and six
    # 18-reader vectors before the first ROAMM interval. No ZuCo outcomes read.
    rng = np.random.default_rng(42)
    for _ in range(7 * 10000):
        rng.integers(5, size=5)
        rng.integers(18, size=18)
    for _ in range(6):
        rng.integers(18, size=(10000, 18))
    return rng.integers(44, size=(10000, 44))


def match_transfer(a, archive, gaze_prompted_at_five_percent):
    ns = harness.selection_module(R5PATH)
    rng, boot = ns['RNG'], ns['BOOT']
    def ci(v, n=10000):
        v = np.asarray(v, dtype=float)
        return np.percentile(v[boot.integers(len(v), size=(n, len(v)))].mean(axis=1),
                             [2.5, 97.5]).tolist()
    def skip(nread, calls):
        for _ in range(calls):
            boot.integers(nread, size=(10000, nread))
    # The preceding 5% and subsequent 20% matched budgets each consume
    # seven 44-reader intervals per policy. Only the 5% jitter precedes 10%.
    rng.random((44,50))
    skip(44, 3*7)
    ns.update(boot_ci=ci, BUDGETS=[.1])
    scores = {p: 1-np.asarray(a.res['models'][m]['oof_probabilities_csv_row_order'])
              for p,m in POLICIES.items()}
    matched = ns['matched_analysis'](a.df,a.readers,scores,'label','sub')['budget_10']
    for block in matched.values():
        del block['net_benefit']
    skip(44, 3*7)
    # Load the original transfer function in isolation. Each (budget, policy)
    # consumes two bootstrap calls over its own prompted population.
    tree = ast.parse(R5PATH.read_text())
    tree.body = [f for f in tree.body if isinstance(f,ast.FunctionDef) and f.name=='transfer_analysis']
    exec(compile(tree,str(R5PATH),'exec'),ns)
    transfer, reader_transfer = {}, {r:{} for r in a.readers}
    fail = 1-a.y
    for b in [.05,.10]:
        for pol in POLICIES:
            if pol == 'gaze':
                if b == .05:
                    skip(gaze_prompted_at_five_percent, 2)
                else:
                    archived = archive['roamm']['transfer']['budget_10'][pol]
                    skip(archived['n_prompted'], 2)
                    transfer[pol] = archived
                continue
            ns['BUDGETS'] = [b]
            if b == .05:
                # We need only the prompted population to advance the stream.
                n = sum((scores[pol][a.groups==r] > np.quantile(a.pools[pol][r],1-b)).any()
                        for r in a.readers)
                if n:
                    skip(int(n),2)
                continue
            transfer[pol] = ns['transfer_analysis'](a.df, a.readers, {pol:scores[pol]},
                a.pools,'label','sub')['budget_10'][pol]
            for r in a.readers:
                mask = a.groups==r
                cutoff = float(np.quantile(a.pools[pol][r],1-b))
                flagged = scores[pol][mask] > cutoff
                reader_transfer[r][pol] = dict(cutoff=cutoff, flagged=int(flagged.sum()),
                    errors=int(fail[mask][flagged].sum()))
    return matched, transfer, reader_transfer


def independent_check(a, matched, r5, independent):
    metrics = {'precision':('precision','precision'), 'coverage':('coverage','failure_coverage'),
               'lift_vs_base':('lift_vs_base','lift_over_base'),
               'lift_vs_content':('lift_vs_content','lift_over_material')}
    failures = np.array([(1-a.y[a.groups==r]).sum() for r in a.readers])
    prevalence = failures/50
    material = np.array([matched['difficulty']['per_reader_precision'][r] for r in a.readers])
    result={}
    per={}
    for policy,row in matched.items():
        v=np.array([row['per_reader_precision'][r] for r in a.readers])
        data={'precision':v,'coverage':v*5/failures,'lift_vs_base':v-prevalence,
              'lift_vs_content':v-material}
        result[policy]={name:interval(x,np.random.default_rng(7)) for name,x in data.items()}
        per[policy]={name:dict(zip(a.readers,x.tolist())) for name,x in data.items()}
    deltas=[]
    different=[]
    def cls(bounds,t):
        return 'above' if bounds[0]>t else 'below' if bounds[1]<t else 'includes'
    for corpus in ['roamm','zuco']:
        for pol in POLICIES:
            for metric,(key,alt) in metrics.items():
                hist = (matched if corpus=='roamm' else r5['zuco']['matched']['budget_10'])[pol][key+'_ci']
                ind = (result[pol][metric] if corpus=='roamm' else
                       independent[f'zuco/selection/budget_10/{pol}'][alt]['ci95_independent_seed7'])
                deltas.append(float(np.max(np.abs(np.array(hist)-ind))))
                levels=([0,.1] if metric=='lift_vs_content' else [0]) if metric.startswith('lift') else []
                for t in levels:
                    if cls(hist,t)!=cls(ind,t):
                        different.append(f'{corpus}/{pol}/{metric}/threshold={t}')
    return result, per, max(deltas), different


def check_old(a, results, old_controls, ratio, r5, independent, standalone):
    b=results['old']
    limited = {p:{k:b['selection'][p][k] for k in ('precision_mean','precision_ci',
        'lift_vs_content_mean','lift_vs_content_ci','per_reader_precision')} for p in POLICIES}
    normal = a.res['contrasts']
    a.res['contrasts'] = b['family']
    checks = harness.comparisons(a,limited,old_controls,r5['roamm']['matched']['budget_10'],
                                 standalone,b['table4_combined_ci'])
    a.res['contrasts'] = normal
    def check(k,x,y):
        if isinstance(y,dict):
            assert x.keys()==y.keys(),k
            for sub,v in y.items():
                check(k+'/'+str(sub),x[sub],v)
            return
        if isinstance(y,str):
            assert x==y,k
            return
        err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
        checks[k]={'status':'exact' if err==0 else 'to rounding' if err<=1e-12 else 'not reproduced',
                   'max_abs_difference':err}
    for model in [DIFF, COMBINED, DEMEAN, RESIDUAL,NESTED]:
        for field in ['auc_mean','ci95','per_reader','oof_probabilities_csv_row_order']:
            check('T005/'+model+'/'+field, a.res['models'][model][field],old_controls['models'][model][field])
    assert a.res['inner_splits']==old_controls['inner_splits']
    assert b['nested_C_by_reader']==old_controls['models'][NESTED]['chosen_hyperparameters_per_fold']
    for p in POLICIES:
        for k,v in b['selection'][p].items():
            check('R5/matched/'+p+'/'+k,v,r5['roamm']['matched']['budget_10'][p][k])
        check('R5/transfer/'+p,b['transfer'][p],r5['roamm']['transfer']['budget_10'][p])
        for k,alt in [('precision','precision'),('coverage','failure_coverage'),
                      ('lift_vs_base','lift_over_base'),('lift_vs_content','lift_over_material')]:
            check('independent/'+p+'/'+k,b['independent_selection_ci'][p][k],
                  independent['roamm/selection/budget_10/'+p][alt]['ci95_independent_seed7'])
    for k,f in b['family_unfloored'].items():
        for field in ['ci95','delta_mean','wilcoxon_p_raw','p_holm','per_reader_delta']:
            check('S7/'+k+'/'+field,f[field],ratio['contrasts'][k][field])
    r4=read_result('r4/equivalence.json')['roamm_gaze_minus_difficulty']
    check('R4/gaze minus material/ci95',b['gaze_minus_difficulty']['ci95'],r4['ci95'])
    check('R4/gaze minus material/mean',b['gaze_minus_difficulty']['delta_mean'],r4['mean'])
    check('R2/gaze minus material/p',b['gaze_minus_difficulty']['wilcoxon_p_raw'],
          a.r2['gaze_vs_difficulty']['p_paired'])
    assert len(checks)>=77
    results['old_key_checks']=checks
    errs=[k for k,v in checks.items() if v['status']=='not reproduced']
    say(f'Old-key gate: original 77 + inventory comparisons = {len(checks)}. Failures: {errs[:8]}')
    save(results)
    if errs:
        raise ValueError('Old-key gate failed: '+str(errs[:8]))


def joined(frame):
    keys=['sub','run','page']
    if PUBLIC is None:
        if harness.digest(KEYMAP) != '82ef3c535fd89a8c33c9cce18f93ee4921ebb5b885f0c38eb788154a5dd6a1ae':
            raise ValueError('Derived article-page key map differs from the released map')
        public = pd.read_csv(KEYMAP)
    else:
        if harness.digest(PUBLIC) != PUBLIC_HASH:
            raise ValueError('Unexpected OpenNeuro page-file SHA-256')
        public = pd.read_csv(PUBLIC, usecols=['sub_id','run','reading','page']).rename(columns={'sub_id':'sub'})
    assert len(frame)==len(public)==2200 and not public.isna().any().any()
    merged=frame.merge(public,on=keys,how='outer',sort=False,validate='one_to_one',indicator=True)
    assert len(merged)==2200 and merged['_merge'].eq('both').all()
    # Stable source order is part of the score-vector and tie-breaking contracts.
    keymap=frame[keys].merge(public,on=keys,how='left',validate='one_to_one',sort=False)
    assert keymap[keys].equals(frame[keys]) and not keymap.isna().any().any()
    runmap=keymap[['sub','run','reading']].drop_duplicates().sort_values(['sub','run'])
    assert len(runmap)==220 and runmap.groupby('sub').reading.nunique().eq(5).all()
    assert len(set(keymap.reading))==5 and set(keymap.page)==set(range(10))
    assert not keymap.duplicated(['sub','reading','page']).any()
    orders=runmap.groupby('sub').reading.agg(list).to_dict()
    frequencies=pd.Series([' → '.join(seq) for seq in orders.values()]).value_counts().sort_index().to_dict()
    assert len(frequencies)==36 and keymap.groupby(['reading','page']).size().eq(44).all()
    ROOT.mkdir(parents=True, exist_ok=True)
    keymap.to_csv(ROOT/'keymap.csv',index=False)
    return frame.assign(reading=keymap.reading),dict(n_local=len(frame),n_public=len(public),
        n_joined=len(keymap),unmatched_local=0,unmatched_public=0,duplicate_keys=0,
        source_order_preserved=True,orders_by_reader=orders,distinct_orders=len(frequencies),
        order_frequencies=frequencies,article_rows=keymap.reading.value_counts().to_dict(),
        outer_test_contributors_per_item={'old':43,'new':43},n_items={'old':50,'new':50})


def main():
    assert harness.digest(FEATURES)==harness.TABLE_HASH
    assert harness.digest(HISTORICAL/'roamm/controls.json')=='e46ff51cee3f433041c9210468270320c562783d82b20b3df3ef69c6b022a56f'
    frame=pd.read_csv(FEATURES)
    assert len(frame)==2200 and frame.groupby('sub').size().eq(50).all()
    assert frame.groupby(['run','page']).size().eq(44).all() and not frame.duplicated(['sub','run','page']).any()
    assert set(frame.label)=={0,1} and frame.groupby('sub').label.nunique().eq(2).all()
    controls=read_result('roamm/controls.json')
    # The distributed transfer summary covers the reported ten-percent cutoff.
    # Rebuild the preceding gaze-only pool size to advance the original bootstrap.
    ns = harness.selection_module(R5PATH)
    position = frame['run'].astype(str) + '_' + frame['page'].astype(str)
    readers, scores, pools = ns['policy_scores'](frame.assign(item=position), GAZE, 'label', 'sub', 'item')
    saved = np.asarray(controls['models'][RAW]['oof_probabilities_csv_row_order'])
    np.testing.assert_allclose(scores['gaze'], 1-saved, rtol=0, atol=1e-12)
    gaze_counts = {q: sum((scores['gaze'][frame['sub'] == r] > np.quantile(pools['gaze'][r], q)).any()
                           for r in readers) for q in (.90, .95)}
    ratio=read_result('roamm/ratio_floor.json')
    r5=read_result('r5/online_burden.json')
    assert gaze_counts[.90] == r5['roamm']['transfer']['budget_10']['gaze']['n_prompted']
    independent=read_result('r5/independent_intervals.json')
    standalone=read_result('zuco/reader_sensitivity.json')['c_roamm_gaze_plus_difficulty']['combined_auc']
    r4_draws=r4_indices()
    results={'plan':'D-047, 2026-11-26T06:27:27Z; fixed before linkage, sequential analysis',
        'definitions':{'auc_mean':'Equal-weight mean of 44 within-reader correctness AUCs; chance 0.5. Risk for failure = 1 - correctness score.',
        'items':'old = (run,page); A/B/C = (reading,page). Each reader has one answer per item.',
        'encoding':'A includes all fitting readers; B excludes the row reader; C0..C4 use shuffled five-reader-group splits, sklearn GroupKFold(5,shuffle=True,random_state=seed) within each fitting partition. Test/validation rows always use all current fitting readers.',
        'nested':'Outer LOSO. Inner GroupKFold(5,shuffle=False), highest equal-reader validation AUC, first on tie. Candidate inverse penalty strengths '+str(C_GRID)+'. Nested C refers to regularization separately from encoding C.',
        'features':GAZE,'demeaning':'Subtract training item gaze mean before training-only scaling. Difficulty appended unscaled.',
        'family':'Three combined-minus-material, four archived fusion-minus-gaze, and fixed demeaned gaze minus .5. Two-sided Wilcoxon on reader differences; Holm separately within each set of eight.',
        'ci95':'2.5th and 97.5th percentiles of 10,000 paired reader resamples; controls seed 42. Standalone Table 4 combined uses seed 0. R4 gaze minus material uses the historical seed-42 stream after ZuCo.',
        'selection':'Five of 50 per reader; top error risk, tie jitter seed 42. Equal reader weights. Precision = selected errors / five; coverage = selected errors / reader errors; base = reader error fraction; lift_vs_content = paired precision minus material. CI from original shared stream seed 7.',
        'transfer':'Strict risk > 90th percentile of same-policy training risks. Achieved budget averaged over 44 eligible readers; precision, base and paired lift averaged over readers with any flag. Gaze-only transfer carried from archive.',
        'independent_selection_ci':'Separate seed-7 interval for each five-flag measure, after interval_checks.py. Maximum endpoint discrepancy includes frozen ZuCo. Decision changes compare the signs/zero exclusion of lifts and 0.10 for material-policy differences.',
        'per_reader_rekey':'One row per encoding and reader; transfer counts and cutoffs for material and combined; blank conditional precision indicates zero flags.',
        'scope':'Only corrected item dependencies inventoried in DEPENDENCY_INVENTORY.md. Saved model scores supply key-independent inputs.'},
        'feature_sha256':harness.TABLE_HASH,'public_sha256':PUBLIC_HASH,'old_inventory_sha256':'72206e4234a21fe2477909c601fe7fd2a3795bc855657be1543abc71021df4cd'}
    rows=[]
    for stage in STAGES:
        if stage=='A':
            say('Old-key gate passed before article merge')
            frame,results['join']=joined(frame)
            say(f'Joined {len(frame)} unique page rows. Distinct article orders: {results["join"]["distinct_orders"]}')
        say('BEGIN '+stage)
        a=KeyedAnalysis(frame,stage)
        a.res['models']=dict(controls['models'])
        assert a.frozen['models'][RAW]['per_subject']==a.res['models'][RAW]['per_reader']
        for model in [DIFF,COMBINED,RESIDUAL,NESTED,DEMEAN]:
            del a.res['models'][model]
        a.run_model(DIFF)
        a.run_model(COMBINED,'gaze9',difficulty=True)
        if stage in ('old','A'):
            a.run_model(DEMEAN,'demeaned_gaze9')
            shared_demeaned=a.res['models'][DEMEAN]
        else:
            a.res['models'][DEMEAN]=shared_demeaned
        a.run_model(RESIDUAL,'demeaned_gaze9',difficulty=True)
        start=time.monotonic()
        a.run_model(NESTED,'demeaned_gaze9',tuned=True,difficulty=True)
        elapsed=time.monotonic()-start
        assert a.res['inner_splits']==controls['inner_splits']
        a.compute_contrasts()
        family=a.res['contrasts']
        # EEG and fusion sensitivity scores are the exact saved vectors.
        saved_models=a.res['models'].copy()
        for name,pair in ratio['model_comparisons'].items():
            a.res['models'][name]=pair['sensitivity']
        a.compute_contrasts()
        unfloored=a.res['contrasts']
        a.res['models']=saved_models
        a.res['contrasts']=family
        gdiff=a.values(RAW)-a.values(DIFF)
        matched,transfer,reader_transfer=match_transfer(a,r5,gaze_counts[.95])
        indep,sel_readers,maxdiff,changed=independent_check(a,matched,r5,independent)
        nested=a.res['models'][NESTED]
        fullmodels={m:{k:d[k] for k in ('auc_mean','ci95','per_reader')} for m,d in a.res['models'].items()
                    if m in (DIFF,RAW,COMBINED,DEMEAN,RESIDUAL,NESTED)}
        b=results[stage]=dict(models=fullmodels,family=family,family_unfloored=unfloored,
            nested_seconds=elapsed,nested_C_by_reader=nested['chosen_hyperparameters_per_fold'],
            convergence_warnings=a.res['convergence_warnings'],
            training_contributors={k:sorted(v) for k,v in a.encoder_counts.items()},
            table4_combined_ci=interval(a.values(COMBINED),np.random.default_rng(0)),
            difficulty_chance_p=a.wilcox(a.values(DIFF)-.5),
            gaze_minus_difficulty=dict(delta_mean=float(gdiff.mean()),ci95=np.percentile(
                gdiff[r4_draws].mean(axis=1),[2.5,97.5]).tolist(),wilcoxon_p_raw=a.wilcox(gdiff)),
            selection=matched,transfer=transfer,independent_selection_ci=indep,
            interval_check_max_all_corpora=maxdiff,interval_check_class_changes=changed,
            transfer_budget_range_all_corpora=[float(fn([block['achieved_budget_mean']
              for source in (transfer,r5['zuco']['transfer']['budget_10']) for block in source.values()])) for fn in (min,max)],
            transfer_by_reader=reader_transfer)
        if stage=='old':
            check_old(a,results,controls,ratio,r5,independent,standalone)
        if stage in ('old','A'):
            say(f'{stage} absolute difficulty AUC {fullmodels[DIFF]["auc_mean"]:.10f}. Training readers per test item: 43.')
        for i,r in enumerate(a.readers):
            failures=int((1-a.y[a.groups==r]).sum())
            row=dict(encoding=stage,reader=r,n=50,errors=failures,flags_per_policy=5,base=failures/50,
                     nested_regularization_C=b['nested_C_by_reader'][r]['C'])
            row.update({'auc_'+m:d['per_reader'][r] for m,d in fullmodels.items()})
            row['gaze_minus_difficulty']=float(gdiff[i])
            for tag,fam in [('frozen',family),('unfloored',unfloored)]:
                for name,d in fam.items():
                    row[tag+'_'+name]=d['per_reader_delta'][r]
            for p in POLICIES:
                row.update({p+'_'+k:v[r] for k,v in sel_readers[p].items()})
            for p,d in reader_transfer[r].items():
                row.update({'transfer_'+p+'_'+k:v for k,v in d.items()})
                row['transfer_'+p+'_precision']=d['errors']/d['flagged'] if d['flagged'] else None
            rows.append(row)
        pd.DataFrame(rows).to_csv(ROOT/'per_reader_rekey.csv',index=False,float_format='%.17g')
        save(results)
        say('END '+stage)
    results['inner_tuning_validation_readers']=a.res['inner_splits']
    save(results)


if __name__=='__main__':
    with threadpool_limits(limits=1):
        main()
