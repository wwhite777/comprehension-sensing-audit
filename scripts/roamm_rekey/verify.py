"""Independently reconstruct reader scores, selection counts and paired tests."""
import hashlib
from collections import Counter
from rekey import (ARCHIVE, REPO, FEATURES, PUBLIC, KEYMAP, HISTORICAL, STAGES, POLICIES, CONTRASTS, GAZE,
                   DIFF, RAW, COMBINED, DEMEAN, RESIDUAL, NESTED, read)
import fitz
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
from pathlib import Path
from tables import LABELS, original, render

def same(actual, expected, tol=2e-14):
    np.testing.assert_allclose(np.asarray(actual,dtype=float),np.asarray(expected,dtype=float),rtol=0,atol=tol)

def hashfile(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    d=read(ARCHIVE/'results_rekey.json')
    assert all(v['status']=='exact' for v in d['old_key_checks'].values())
    assert hashfile(FEATURES)==d['feature_sha256']
    assert hashfile(KEYMAP)=='82ef3c535fd89a8c33c9cce18f93ee4921ebb5b885f0c38eb788154a5dd6a1ae'
    f=pd.read_csv(FEATURES)
    k=pd.read_csv(KEYMAP)
    assert k.columns.tolist()==['sub','run','page','reading'] and len(k)==2200
    assert k[['sub','run','page']].equals(f[['sub','run','page']])
    if PUBLIC is not None:
        assert hashfile(PUBLIC)==d['public_sha256']
        public=pd.read_csv(PUBLIC,usecols=['sub_id','run','page','reading']).rename(columns={'sub_id':'sub'})
        keys=['sub','run','page']
        assert k.sort_values(keys).reset_index(drop=True).equals(public[k.columns].sort_values(keys).reset_index(drop=True))
    stats=k[['sub','run','reading']].drop_duplicates().sort_values(['sub','run'])
    assert stats.groupby('sub').reading.agg(list).to_dict()==d['join']['orders_by_reader']
    assert dict(Counter(' → '.join(v) for v in d['join']['orders_by_reader'].values()))==d['join']['order_frequencies']
    f['reading']=k.reading
    readers=sorted(f['sub'].unique())
    base=f.set_index(['sub','reading','page']).label.unstack(['reading','page']).sort_index()
    assert base.shape==(44,50) and base.notna().all().all()
    allrows=pd.read_csv(ARCHIVE/'per_reader_rekey.csv',float_precision='round_trip')
    assert len(allrows)==352 and not allrows.duplicated(['encoding','reader']).any()
    ctr=read(HISTORICAL/'roamm/controls.json')['models']
    assert read(ARCHIVE/'roamm_loso_results.json')['models'][RAW]['per_subject']==ctr[RAW]['per_reader']
    boot=np.random.default_rng(42).integers(0,44,(10000,44))
    for s in STAGES:
        b=d[s]
        assert not b['convergence_warnings']
        rows=allrows[allrows.encoding==s].set_index('reader').loc[readers]
        textkey='run' if s=='old' else 'reading'
        labels=f.pivot(index='sub',columns=[textkey,'page'],values='label')
        tie=np.random.default_rng(42)
        tie.random((44,50))
        for i,held in enumerate(readers):
            training=f[f['sub']!=held].copy()
            test=f[f['sub']==held].copy()
            train_ids=np.array([r for r in readers if r!=held])
            assert len(train_ids)==43
            parts=labels.loc[train_ids]
            keys=[textkey,'page']
            test_mu=parts.mean(axis=0)
            itemidx=test[keys].set_index(keys).index
            assert parts.count().eq(43).all()
            dte=test_mu.reindex(itemidx).to_numpy()
            vectors={}
            if s in ('old','A'):
                vectors=dict.fromkeys(train_ids,test_mu)
            elif s=='B':
                vectors={r:parts.drop(r).mean() for r in train_ids}
            else:
                # The published sklearn generator uses legacy RandomState and
                # splits the permuted reader IDs into nearly equal blocks.
                chunks=np.array_split(np.random.RandomState(int(s[1:])).permutation(train_ids),5)
                for block in chunks:
                    v=parts.drop(block).mean()
                    vectors.update(dict.fromkeys(block,v))
            dtr=np.array([vectors[r][(it,pg)] for r,it,pg in training[['sub',textkey,'page']].itertuples(index=False,name=None)])
            idx=training[keys].set_index(keys).index
            means=training.groupby(keys)[GAZE].mean()
            risks={'difficulty':1-dte,
                   'gaze':1-np.array(ctr[RAW]['oof_probabilities_csv_row_order'])[test.index]}
            pools={'difficulty':1-dtr}
            y=test.label.to_numpy()
            same(roc_auc_score(y,dte),rows.loc[held,'auc_'+DIFF])
            for m in [COMBINED,DEMEAN,RESIDUAL,NESTED]:
                train_x=training[GAZE].to_numpy(copy=True)
                test_x=test[GAZE].to_numpy(copy=True)
                if m!=COMBINED:
                    train_x-=means.reindex(idx).to_numpy()
                    test_x-=means.reindex(itemidx).to_numpy()
                sc=StandardScaler().fit(train_x)
                train_x,test_x=sc.transform(train_x),sc.transform(test_x)
                if m!=DEMEAN:
                    train_x=np.column_stack((train_x,dtr))
                    test_x=np.column_stack((test_x,dte))
                pen=b['nested_C_by_reader'][held]['C'] if m==NESTED else 1.
                clf=LogisticRegression(C=pen,max_iter=5000 if m==NESTED else 1000).fit(train_x,training.label)
                probs=clf.predict_proba(test_x)[:,1]
                same(roc_auc_score(y,probs),rows.loc[held,'auc_'+m])
                if m==COMBINED:
                    risks['gaze_plus_difficulty']=1-probs
                    pools['gaze_plus_difficulty']=1-clf.predict_proba(train_x)[:,1]
            jitter=tie.random(50)*1e-9
            for p,score in risks.items():
                sel=np.argsort(-(score+jitter))[:5]
                hits=(1-y[sel]).sum()
                same([hits/5,hits/(1-y).sum()],rows.loc[held,[p+'_precision',p+'_coverage']])
                if p in pools:
                    threshold=np.quantile(pools[p],.9)
                    mask=score>threshold
                    rec=b['transfer_by_reader'][held][p]
                    same(threshold,rec['cutoff'],3e-13)
                    assert rec['flagged']==int(mask.sum()) and rec['errors']==int((1-y[mask]).sum())
        for fam,prefix in [('family','frozen'),('family_unfloored','unfloored')]:
            raw={}
            for k,x in b[fam].items():
                a=rows[prefix+'_'+k].to_numpy()
                same(a,[x['per_reader_delta'][r] for r in readers],0)
                same(a.mean(),x['delta_mean'])
                same(np.percentile(a[boot].mean(axis=1),[2.5,97.5]),x['ci95'])
                raw[k]=float(wilcoxon(a).pvalue)
                same(raw[k],x['wilcoxon_p_raw'])
            keys=sorted(raw,key=raw.get)
            adjusted=np.clip(np.maximum.accumulate([raw[k]*(8-i) for i,k in enumerate(keys)]),0,1)
            same(adjusted,[b[fam][k]['p_holm'] for k in keys])
        for pol in ['difficulty','gaze_plus_difficulty']:
            counts=rows['transfer_'+pol+'_flagged']
            tps=rows['transfer_'+pol+'_errors']
            on=counts>0
            v=b['transfer'][pol]
            assert v['n_prompted']==on.sum() and v['n_eligible']==44
            same([v['achieved_budget_mean'],v['precision_mean_prompted'],v['base_rate_same_population']],
                 [(counts/50).mean(),(tps[on]/counts[on]).mean(),rows.loc[on,'base'].mean()])
        print(s+': verified donor counts, outer model AUCs, selection counts, transferred cutoffs, both Holm families.')
    assert len(d['reported_quantities']['rows'])==103
    for n in LABELS:
        lines=(REPO/'results/tables/rows'/f'table_{n}.tex').read_text().splitlines()
        assert lines==render(n,d['C0'])
    for name,expected in [('2a',22),('2b',10),('4',(44+18)*3)]:
        csv=pd.read_csv(REPO/'results/plots/roamm_rekey'/f'figure_{name}.csv')
        assert len(csv)==expected and csv.notna().all().all()
    with fitz.open(REPO/'figures/fig2_evidence_b.pdf') as doc:
        t=doc[0].get_text()
        for r in pd.read_csv(REPO/'results/plots/roamm_rekey/figure_2b.csv').itertuples():
            value=f'{r.mean:+.3f} [{r.ci_low:.3f},{r.ci_high:.3f}]'.replace('0.','.')
            assert value in t, value
    print('Verified corrected table rows, 10 Figure 2b annotations, panel CSVs and source digests.')
if __name__=='__main__':
    main()
