"""Write one old/new table, the interval classifications and their JSON definitions."""
from pathlib import Path
from rekey import (ROOT, ARCHIVE, DIFF, COMBINED, DEMEAN, RESIDUAL, NESTED, RAW, POLICIES,
                   CONTRASTS, STAGES, read, save)
from tables import MODELS, original

import argparse
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--results', type=Path, default=ARCHIVE/'results_rekey.json')
d=read(parser.parse_args().results)
new=STAGES[1:]
seeds=new[2:]
names=['Tuned high-dimensional fusion LR − gaze LR','Tuned high-dimensional fusion GB − gaze GB',
       'Tuned compact fusion LR − gaze LR','Fixed compact fusion LR − gaze LR',
       'Fixed gaze + difficulty − difficulty','Fixed residual gaze + difficulty − difficulty',
       'Tuned residual gaze + difficulty − difficulty','Fixed residual gaze − chance']
pn={'difficulty':'Material','gaze':'Gaze','gaze_plus_difficulty':'Gaze + difficulty'}
lines=[]
metrics=[]
def text(s=''):
    lines.append(s)
def cls(ci,threshold):
    return 'cleared' if ci[0]>threshold else 'below' if ci[1]<threshold else 'unresolved'
def sign(ci):
    return 'positive' if ci[0]>0 else 'negative' if ci[1]<0 else 'includes zero'
def getrow(k):
    return [v.strip() for v in k.removesuffix(r' \\').split(' & ')]
def heading(s):
    text('| **'+s+'** | | | | | |')
def fmt(x,spec):
    return format(x,spec)
def metric(label,getter,printed,pattern='{0}',specs=('.4f',)):
    arr={s:list(getter(d[s])) for s in STAGES}
    def fill(v):
        return pattern.format(*(fmt(x,f) for x,f in zip(v,specs)))
    def rng(i):
        vals=[arr[s][i] for s in seeds]
        lo,hi=min(vals),max(vals)
        a,b=fmt(lo,specs[i]),fmt(hi,specs[i])
        return a if a==b else a+'…'+b
    ranges=pattern.format(*(rng(i) for i in range(len(specs))))
    if all(arr[s]==arr['C0'] for s in seeds): ranges='= C0'
    text('| '+' | '.join([label,printed,fill(arr['A']),fill(arr['B']),fill(arr['C0']),ranges])+' |')
    metrics.append(dict(quantity=label,old_as_printed=printed,field_order=pattern,values=arr,
                        C_seed_ranges=[[min(arr[s][i] for s in seeds),max(arr[s][i] for s in seeds)]
                                       for i in range(len(specs))]))
ci_pattern='{0} [{1}, {2}]'
ci_spec=('.4f',)*3
fam_pattern=ci_pattern+' / {3} / {4}'
fam_spec=('.5f',)*3+('.5g','.5g')
def famrow(b,which,k):
    x=b[which][k]
    return (x['delta_mean'],*x['ci95'],x['wilcoxon_p_raw'],x['p_holm'])
def mrow(b,k,ci=None):
    v=b['models'][k]
    return (v['auc_mean'],*(v['ci95'] if ci is None else b[ci]))
def orig_ci(x,ci,digits=3):
    return f'{x:.{digits}f} ['+', '.join(f'{v:.{digits}f}' for v in ci)+']'

text('# ROAMM page analyses with the article and page key')
text()
text('The original run-and-page analysis reproduced before article linkage. All 900 numerical comparisons matched the archives exactly. The replay refitted all five item-dependent pipelines and used the archived scores for exempt models. All 2,200 page records then matched one-to-one. The old column records the estimates printed for the earlier analysis. An asterisk marks additional detail from that analysis’s frozen records.')
text()
text('A training row’s difficulty uses all training readers in A, the other training readers in B, and readers outside its own fold in C. **C0 is primary.** The final column gives the minimum and maximum across C seeds 0–4 for each displayed field. “= C0” denotes identical values for all five seeds. Brackets give 95% reader-bootstrap intervals. Test rows always use all 43 training readers. Residual gaze subtracts the training readers’ item mean before standardization. AUC denotes area under the receiver operating characteristic curve within each reader. LR denotes logistic regression and GB denotes gradient boosting.')
text()
text('| Reported quantity | Old run and page | Article and page, A | B | C0 | C0–C4 range |')
text('|---|---|---|---|---|---|')
heading('Main Table 4, Figure 2 and page-ranking prose')
metric('Difficulty AUC / raw chance p (Table 4)',lambda x:(x['models'][DIFF]['auc_mean'],x['difficulty_chance_p']),
       '0.531 / 0.078','{0} / {1}',('.5f','.5g'))
metric('Gaze AUC / raw chance p, saved comparator',lambda x:(x['models'][RAW]['auc_mean'],d['old_key_checks'][RAW+'/R2 chance p']['reference']),
       '0.579 / <.001','{0} / {1}',('.5f','.5g'))
metric('Fixed combined AUC, Table 4 interval (bootstrap seed 0)',lambda b:mrow(b,COMBINED,'table4_combined_ci'),
       '0.570 [0.541, 0.601]',ci_pattern,ci_spec)
metric('Fixed combined minus difficulty / raw paired p (Table 4)',lambda b:(b['family'][COMBINED+'_minus_difficulty']['delta_mean'],b['family'][COMBINED+'_minus_difficulty']['wilcoxon_p_raw']),
       '+0.039 / 0.002','{0} / {1}',('+.5f','.5g'))
metric('Gaze alone minus difficulty / raw paired p (Fig. 2b, pp. 37, 42)',lambda b:(b['gaze_minus_difficulty']['delta_mean'],*b['gaze_minus_difficulty']['ci95'],b['gaze_minus_difficulty']['wilcoxon_p_raw']),
       '+0.048 [0.004, 0.094] / 0.056',ci_pattern+' / {3}',('+.5f',)*3+('.5g',))
heading('Supplementary Table S-2 absolute AUCs with seed-42 intervals (difficulty also appears in Fig. 2a)')
for line in original('S-2'):
    cells=getrow(line)
    if cells[0] in MODELS:
        model=MODELS[cells[0]]
        metric(cells[0],lambda b:mrow(b,model),' '.join(cells[1:]),ci_pattern,ci_spec)
heading('Main Table 8 and Fig. 2b. Paired ΔAUC [interval] / raw p / Holm p')
for k,label,line in zip(CONTRASTS,names,original(8)):
    cells=getrow(line)
    old=cells[1]+' '+cells[2]+' / '+format(d['old']['family'][k]['wilcoxon_p_raw'],'.5g')+'* / '+cells[3]
    metric(label,lambda b:famrow(b,'family',k),old,fam_pattern,fam_spec)
heading('Supplementary Table S-7. Paired ΔAUC [interval] / raw p / Holm p, by ratio definition')
for line in original('S-7'):
    cells=getrow(line)
    idx=[getrow(x)[0] for x in original(8)].index(cells[0])
    k=list(CONTRASTS)[idx]
    family='family' if cells[1]=='frozen' else 'family_unfloored'
    old=cells[2]+' '+cells[3]+' / '+cells[4]+' / '+cells[5]
    metric(names[idx]+' ('+cells[1]+')',lambda b:famrow(b,family,k),old,fam_pattern,
           ('.6f',)*3+('.8g','.8g'))
def consistent(b):
    return sum((sign(x['ci95']),x['p_holm']<.05)==(sign(b['family_unfloored'][k]['ci95']),
             b['family_unfloored'][k]['p_holm']<.05) for k,x in b['family'].items())
metric('Same interval-sign class and Holm decision across ratio definitions',lambda b:(consistent(b),),
       '8/8','{0}/8',('d',))
heading('Main Table 11, Fig. 4a and selection prose. Five flags per reader')
for p in POLICIES:
    for key,name in [('precision','precision'),('coverage','coverage'),('lift_vs_base','precision minus reader prevalence'),
                     ('lift_vs_content','precision minus material')]:
        if p=='difficulty' and key=='lift_vs_content':continue
        x=d['old']['selection'][p]
        old=orig_ci(x[key+'_mean'],x[key+'_ci'])
        if key=='coverage':old=old.replace('] ',']')+'*'
        if key.startswith('lift') and x[key+'_mean']>0:old='+'+old
        metric(pn[p]+' '+name,lambda b:(b['selection'][p][key+'_mean'],*b['selection'][p][key+'_ci']),
               old,ci_pattern,ci_spec)
metric('Supplement §7, largest independent vs shared-stream interval endpoint difference across both corpora',
       lambda b:(b['interval_check_max_all_corpora'],),'0.011')
metric('Supplement §7, decision-relevant classifications differing on independent resampling',
       lambda b:(len(b['interval_check_class_changes']),),'0','{0}',('d',))
heading('Main Table 12 and pp. 52–55. Training-risk 90th percentile transferred to the test reader')
for p in POLICIES:
    x=d['old']['transfer'][p]
    def t(b,k):return b['transfer'][p][k]
    metric(pn[p]+' achieved fraction / prompted readers',lambda b:(t(b,'achieved_budget_mean'),t(b,'n_prompted'),t(b,'n_eligible')),
           f'{x["achieved_budget_mean"]:.3f} / {x["n_prompted"]}/{x["n_eligible"]}','{0} / {1}/{2}',('.4f','d','d'))
    metric(pn[p]+' precision among prompted readers',lambda b:(t(b,'precision_mean_prompted'),*t(b,'precision_ci')),
           orig_ci(x['precision_mean_prompted'],x['precision_ci'])+'*',ci_pattern,ci_spec)
    metric(pn[p]+' same-population prevalence',lambda b:(t(b,'base_rate_same_population'),),f'{x["base_rate_same_population"]:.3f}')
    if p=='difficulty':
        metric('Material precision minus same-population prevalence',lambda b:(t(b,'lift_vs_base_same_pop_mean'),*t(b,'lift_vs_base_same_pop_ci')),
               '0.033 [−0.050, 0.118]',ci_pattern,ci_spec)
metric('Achieved budget range across both corpora (%)',lambda b:tuple(v*100 for v in b['transfer_budget_range_all_corpora']),
       '6.6–9.9','{0} to {1}',('.2f','.2f'))
heading('Fig. 4b. Each reader’s material / combined precision; five flags per policy')
for reader in d['old']['models'][DIFF]['per_reader']:
    def pair(b):
        return tuple(b['selection'][p]['per_reader_precision'][reader] for p in ('difficulty','gaze_plus_difficulty'))
    old=' / '.join(f'{v:.1f}' for v in pair(d['old']))
    metric(reader,pair,old,'{0} / {1}',('.1f','.1f'))
text()
text('The seed-42 control interval in Table S-2 and the seed-0 absolute combined interval in Table 4 use different historical draws. The separate gaze-minus-difficulty interval replays the R4 random stream. The four fusion rows use saved reader AUCs in both versions of the Holm family. Raw and adjusted p-values appear for the planned tests. The transfer and five-flag analyses use bootstrap intervals. Asterisks on coverage and transfer precision mark archived intervals accompanying printed point estimates. The Figure 4b entries transcribe the plotted locations from the archived reader vectors.')
text()
text('## Interval classifications')
text()
verdicts={}
def members(stages):
    if stages==new:
        return 'A, B and all five C seeds'
    if not stages:
        return 'none'
    return ', '.join(stages)
def thresholds(stages,field,target):
    parts=[]
    for category in ['cleared','unresolved','below']:
        group=[s for s in new if stages[s][field]==category]
        if group:
            parts.append('**'+category+'** under '+members(group))
    return 'For the '+target+' margin, the classification is '+', '.join(parts)+'.'
def survive(passed):
    return 'survives' if len(passed)==len(new) else 'survives in part' if passed else 'does not survive'

for k,n in [(COMBINED,'Fixed gaze'),(RESIDUAL,'Fixed demeaned gaze'),(NESTED,'Nested demeaned gaze')]:
    key=k+'_minus_difficulty'
    stages={}
    for s in new:
        x=d[s]['family'][key]
        stages[s]=dict(passes=bool(x['p_holm']<.05 and sign(x['ci95'])!='includes zero'),
                       margin=cls(x['ci95'],.03),sign=sign(x['ci95']))
    passed=[s for s in new if stages[s]['passes']]
    verdict=survive(passed)
    verdicts[k]=dict(verdict=verdict,encodings=stages)
    x=d['C0']['family'][key]
    zero=[s for s in new if stages[s]['sign']=='includes zero']
    detail=('The interval includes zero under '+members(zero)+'. ') if zero else ''
    if passed and passed!=new:
        detail+='The paired-interval and Holm criteria both hold under '+members(passed)+'. '
    text(f'- **{n} increment — {verdict}.** Primary ΔAUC {x["delta_mean"]:+.4f} [{x["ci95"][0]:+.4f}, {x["ci95"][1]:+.4f}], raw p = {x["wilcoxon_p_raw"]:.4f}, Holm p = {x["p_holm"]:.4f}. '+detail+thresholds(stages,'margin','0.03 AUC'))
for p in ('gaze','gaze_plus_difficulty'):
    stages={}
    for s in new:
        x=d[s]['selection'][p]
        ci=x['lift_vs_content_ci']
        stages[s]={'mean':x['lift_vs_content_mean'],'interval_sign':sign(ci),'margin':cls(ci,.1)}
    positive=[s for s in new if stages[s]['interval_sign']=='positive']
    verdict=survive(positive)
    verdicts['selection_'+p]=dict(positive_advantage=verdict,encodings=stages)
    x=d['C0']['selection'][p]
    ci=x['lift_vs_content_ci']
    parts=[]
    for category,statement in [('negative','excludes zero on the negative side'),
            ('positive','excludes zero on the positive side'),('includes zero','includes zero')]:
        group=[s for s in new if stages[s]['interval_sign']==category]
        if group:
            parts.append('The paired interval '+statement+' under '+members(group)+'.')
    text(f'- **Five flags, {pn[p].lower()} minus material.** The positive precision advantage **{verdict}**. The primary difference is {x["lift_vs_content_mean"]:+.4f} [{ci[0]:+.4f}, {ci[1]:+.4f}]. '+' '.join(parts)+' '+thresholds(stages,'margin','0.10 precision'))
text('  The upper bound for the combined policy at C seed 1 is exactly 0.10.')
text()
text('**Change to the paper’s claim.** Earlier readers’ answers on the same article page predict errors well enough that adding gaze shows no reliable improvement in page ranking, and material alone finds more errors than gaze alone at five flags per reader.')
text()
text('## Linkage and interpretation')
text()
text('Each local record matched exactly one public record on reader, run and page. Each article contributed 440 rows. Each of the 44 readers completed all ten pages of each of the five articles, in 36 distinct article orders. Twenty-eight orders occurred once and eight occurred twice. Each of the 50 items has 43 donor readers in every outer test fold under both keys. Old-key donors answered at the same run position and could have read different texts. New-key donors answered on the same article page. Training features use 43 donors in A, 42 in B and 34 or 35 in C. The nested inner training partition uses 34 or 35 readers, giving 33 or 34 other-reader donors in B and 27 or 28 in C. Article orders and their frequencies are in results_rekey.json under join.')
text()
text('Corrected material difficulty reaches AUC 0.7252 [0.7068, 0.7434], raw chance p = 1.14 × 10⁻¹³. Fixed demeaned gaze alone still ranks answers above chance, AUC 0.5573 [0.5276, 0.5879], Holm p = 0.00791. Its increment when difficulty is present has an interval spanning zero. Gaze alone minus difficulty reverses sign to −0.1460 [−0.1803, −0.1112]. The three C0 five-flag precisions are 0.6545 for material, 0.5182 for gaze and 0.6955 for their combination. These retrospective comparisons measure which answers would be flagged.')
text()
d['D047_verdicts']=verdicts
d['reported_quantities']={'stage_order':STAGES,'rows':metrics,
    'range_definition':'Componentwise min and max across C0..C4, never a confidence interval.'}
save(d)
(ROOT/'OLD_VS_NEW.md').write_text('\n'.join(lines)+'\n')
print(f'Wrote {len(metrics)} numerical comparison rows and interval classifications.')
