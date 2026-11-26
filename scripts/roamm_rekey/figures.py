"""Export the article-page plot values and redraw the affected figures."""
import argparse
from pathlib import Path
import subprocess
import sys
from rekey import REPO, ARCHIVE, ROOT, HISTORICAL, DIFF, COMBINED, RESIDUAL, read
import pandas as pd

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--results', type=Path, default=ARCHIVE/'results_rekey.json')
out = ROOT/'figures'
out.mkdir(parents=True, exist_ok=True)
d = read(parser.parse_args().results)
b=d['C0']
values=read(HISTORICAL/'plots/figure_values.json')
difficulty=values['roamm'][0]
assert difficulty['source'].endswith('models.difficulty')
difficulty.update(mean=b['models'][DIFF]['auc_mean'],ci95=b['models'][DIFF]['ci95'],source='C0/models/difficulty')
keyed={0:('family/'+COMBINED+'_minus_difficulty',b['family'][COMBINED+'_minus_difficulty']),
       1:('gaze_minus_difficulty',b['gaze_minus_difficulty']),
       7:('family/'+RESIDUAL+'_minus_difficulty',b['family'][RESIDUAL+'_minus_difficulty'])}
for idx,(source,block) in keyed.items():
    v=values['effects'][idx]
    assert v['label'].startswith('ROAMM:')
    v.update(mean=block['delta_mean'],ci95=block['ci95'],source='C0/'+source)
for panel,groups in [('2a',('zuco','roamm','onestop')),('2b',('effects',))]:
    rows=[]
    for group in groups:
        for entry in values[group]:
            lo,hi=entry['ci95']
            rows.append(dict(group=group,label=entry['label'],mean=entry['mean'],ci_low=lo,ci_high=hi,
                             kind=entry['kind'],source=entry['source']))
    pd.DataFrame(rows).to_csv(out/f'figure_{panel}.csv',index=False,float_format='%.17g')

prompt=read(HISTORICAL/'plots/prompting_values.json')
prompt['roamm']['matched']['budget_10']=b['selection']
rows=[]
for corpus in ('roamm','zuco'):
    for policy,v in prompt[corpus]['matched']['budget_10'].items():
        for reader,t in v['per_reader_precision'].items():
            rows.append(dict(corpus=corpus,policy=policy,reader=reader,reader_precision=t,
                mean=v['precision_mean'],ci_low=v['precision_ci'][0],ci_high=v['precision_ci'][1],
                failure_base=v['precision_mean']-v['lift_vs_base_mean']))
pd.DataFrame(rows).to_csv(out/'figure_4.csv',index=False,float_format='%.17g')
import os
for figure in ('fig2','fig4'):
    subprocess.run([sys.executable, str(REPO/'scripts/generate_figures.py'), figure, '--plot-data', str(out)],
                   env=dict(os.environ, FIGURE_OUTPUT=str(out)), check=True)
