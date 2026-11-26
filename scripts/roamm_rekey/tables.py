"""Render article-page table rows from the primary estimates and fixed display labels."""
from pathlib import Path
from rekey import ROOT, ARCHIVE, REPO, read, DIFF, COMBINED, RESIDUAL, DEMEAN, NESTED, CONTRASTS, POLICIES

SOURCE=REPO/'results/tables/rows'
LABELS={4:'contracts',8:'controls',11:'burden',12:'transfer','S-2':'controlmeans','S-7':'ratiosensitivitycontrasts','S-3':'provenance','S-4':'provenance-secondary'}
MODELS={'Material difficulty':DIFF,'Fixed gaze + difficulty LR':COMBINED,
        'Fixed residual gaze + difficulty LR':RESIDUAL,'Fixed residual gaze LR':DEMEAN,
        'Tuned residual gaze + difficulty LR':NESTED}


def original(number):
    # Only the old numerical cells enter the historical report. Row labels and
    # unaffected measurements follow the current display.
    return render(number, read(ARCHIVE/'results_rekey.json')['old'])


def row(cells):
    return ' & '.join(cells)+r' \\'


def bounds(values,d=3,signed=False):
    spec=('+' if signed else '')+'.'+str(d)+'f'
    return '['+', '.join(format(v,spec) for v in values)+']'


def p3(v):
    return '$<.001$' if v<.001 else f'{v:.3f}'


def render(number,b):
    lines=(SOURCE/f'table_{number}.tex').read_text().splitlines()
    policies=iter(POLICIES)
    contrasts=iter(CONTRASTS)
    roamm=False
    for i,line in enumerate(lines):
        if ' & ' not in line:
            roamm=False
            continue
        cells=line.removesuffix(r' \\').split(' & ')
        if number==4 and cells[0]=='ROAMM':
            if cells[1]=='item difficulty':
                cells[2:]=[f'{b["models"][DIFF]["auc_mean"]:.3f}',p3(b['difficulty_chance_p'])]
            elif cells[1].startswith('gaze +'):
                cells[2]=f'{b["models"][COMBINED]["auc_mean"]:.3f} '+bounds(b['table4_combined_ci'])
            elif cells[1].startswith('gaze+difficulty'):
                x=b['family'][COMBINED+'_minus_difficulty']
                cells[2:]=[f'{x["delta_mean"]:+.3f}',p3(x['wilcoxon_p_raw'])]
        elif number==8:
            x=b['family'][next(contrasts)]
            cells[1:]=[f'{x["delta_mean"]:+.3f}',bounds(x['ci95'],signed=True),f'{x["p_holm"]:.4f}']
        elif number=='S-2' and cells[0] in MODELS:
            x=b['models'][MODELS[cells[0]]]
            cells[1:]=[f'{x["auc_mean"]:.4f}',bounds(x['ci95'],4)]
        elif number=='S-7':
            if cells[1]=='frozen':
                contrast=next(contrasts)
            x=b['family' if cells[1]=='frozen' else 'family_unfloored'][contrast]
            cells[2:]=[f'{x["delta_mean"]:.6f}',bounds(x['ci95'],6),f'{x["wilcoxon_p_raw"]:.8g}',f'{x["p_holm"]:.8g}']
        elif number in (11,12):
            if cells[0]:
                roamm=cells[0].startswith('ROAMM')
            if roamm:
                pol=next(policies)
                if number==11:
                    x=b['selection'][pol]
                    cells[2:]=[f'{x["precision_mean"]:.3f} '+bounds(x['precision_ci']),
                               f'{x["lift_vs_base_mean"]:+.3f}',f'{x["coverage_mean"]:.3f}',
                               '---' if pol=='difficulty' else f'{x["lift_vs_content_mean"]:+.3f} '+bounds(x['lift_vs_content_ci'],signed=True)]
                else:
                    x=b['transfer'][pol]
                    cells[2:]=[f'{x[k]:.3f}' for k in ('achieved_budget_mean','precision_mean_prompted','base_rate_same_population')]+[f'{x["n_prompted"]}/{x["n_eligible"]}']
        lines[i]=row(cells)
    return lines


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results', type=Path, default=ARCHIVE/'results_rekey.json')
    args = parser.parse_args()
    primary = read(args.results)['C0']
    out = ROOT/'tables'
    out.mkdir(parents=True, exist_ok=True)
    for n in LABELS:
        lines = render(n, primary)
        (out/f'table_{n}.tex').write_text('\n'.join(lines)+'\n')
        print(f'Table {n}: {len(lines)} body lines')


if __name__=='__main__':
    main()
