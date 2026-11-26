#!/usr/bin/env python3
"""Regenerate corrected figures from local recorded plot values; no inference."""
import argparse
import csv
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import sys

WORK = Path(os.environ.get('REPO_ROOT', Path(__file__).resolve().parents[1])).resolve()
SCRATCH = Path(os.environ.get('FIGURE_OUTPUT', WORK / 'recomputed/figures'))
SCRATCH.mkdir(parents=True, exist_ok=True)
os.environ['MPLCONFIGDIR'] = str(SCRATCH / 'matplotlib')
os.environ['TMPDIR'] = str(SCRATCH)
os.environ['MPLBACKEND'] = 'Agg'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.text import Text
import numpy as np

plt.rcParams.update({
    'font.family':'DejaVu Sans', 'font.size':8, 'mathtext.fontset':'dejavusans',
    'pdf.fonttype':42, 'ps.fonttype':42, 'axes.labelsize':8.5, 'axes.titlesize':9,
    'xtick.labelsize':8, 'ytick.labelsize':8, 'legend.fontsize':8, 'axes.linewidth':.6,
    'xtick.major.width':.6, 'ytick.major.width':.6, 'savefig.dpi':300, 'figure.dpi':300})
COLORS = {'content':'#E69F00','gaze':'#009E73','eeg':'#CC79A7',
          'fusion':'#0072B2','temporal':'#D55E00','neutral':'#666666'}
HISTORY = WORK / 'results/superseded/roamm_position_key/plots'
PLOT_DATA = WORK / 'results/plots/roamm_rekey'
VALUES = json.loads((HISTORY / 'figure_values.json').read_text())
PROMPT = json.loads((HISTORY / 'prompting_values.json').read_text())
PLOTS, LOG = [], []
def log(message):
    LOG.append(message)
    print(message, flush=True)


def canvas(width, height):
    return plt.figure(figsize=(width, height), facecolor="white")


def label(fig, x, y, text, size=8.3, **kwargs):
    """Coordinates in inches: no cropping or post-save size changes."""
    width, height = fig.get_size_inches()
    return fig.text(x / width, y / height, text, fontsize=size, **kwargs)


def axes(fig, x, y, width, height):
    fw, fh = fig.get_size_inches()
    return fig.add_axes([x / fw, y / fh, width / fw, height / fh])


def clean(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(pad=3, length=3)
    ax.set_axisbelow(True)


def box(fig, x, y, width, height, color="#F3F5F7"):
    fw, fh = fig.get_size_inches()
    patch = FancyBboxPatch((x / fw, y / fh), width / fw, height / fh,
                           boxstyle="round,pad=0,rounding_size=0.012",
                           transform=fig.transFigure, facecolor=color,
                           edgecolor="#BAC1C7", linewidth=0.6)
    fig.add_artist(patch)


def arrow(fig, x, y0, y1):
    fw, fh = fig.get_size_inches()
    fig.add_artist(FancyArrowPatch((x / fw, y0 / fh), (x / fw, y1 / fh),
                                  transform=fig.transFigure, arrowstyle="-|>",
                                  mutation_scale=8, linewidth=0.7, color="#555555"))


def fig1():
    z, r, o = VALUES['counts']
    zread, zitem, ztrial = z['readers'], z['items'], z['trials']
    rread, ritem, rtrial = r['readers'], r['items'], r['trials']
    oread, oitem, otrial = o['readers'], o['items'], o['trials']
    f = canvas(7.16, 5.55)
    label(f, 0.14, 5.34, "Three corpora, three complementary audits", 11, weight="bold")
    cards = [
        ("ZuCo", "Sentence · gaze + EEG", zread, zitem, ztrial,
         "Labels: reconstructed answers;\nchecked against published accuracy.", "#FFF4DC"),
        ("ROAMM", "Page · gaze + EEG", rread, ritem, rtrial,
         "Labels: released scores;\nchecked across released fields.", "#E7F4EE"),
        ("OneStop", "Paragraph · gaze", oread, oitem, otrial,
         "Labels: official question-answer\ncorrectness field.", "#EAF3FA"),
    ]
    for i, (name, unit, nr, ni, nt, provenance, color) in enumerate(cards):
        PLOTS.append({"label": name, "unit_modalities": unit, "readers": nr,
                      "items": ni, "trials": nt})
        x = 0.14 + i * 2.34
        box(f, x, 3.88, 2.20, 1.24, color)
        label(f, x + 0.10, 4.96, name, 10, weight="bold")
        label(f, x + 0.10, 4.73, unit, 8.5)
        label(f, x + 0.10, 4.52, f"{nr} readers · {ni} versions" if name == "OneStop" else f"{nr} readers · {ni} items", 8)
        label(f, x + 0.10, 4.33, f"{nt:,} trials (360 practice)" if name == "OneStop" else f"{nt:,} trials", 8)
        label(f, x + 0.10, 3.96, provenance, 8, linespacing=1.45)
        arrow(f, x + 1.1, 3.86, 3.70)
    box(f, 0.14, 2.10, 6.88, 1.55)
    label(f, 0.25, 3.45, "Evaluation contracts", 9, weight="bold")
    label(f, 0.25, 3.24,
          "Reader held out: ZuCo and ROAMM leave one reader out; OneStop groups reader folds.", 8.3)
    label(f, 0.25, 3.05,
          "Item held out: OneStop full keys; readers seen in training; no matched material baseline for this split.", 8.1)
    label(f, 0.25, 2.86,
          "Question-answer failure is the outcome; item difficulty uses training readers' answers on shared items.", 8.0)
    label(f, 0.25, 2.66, "OneStop key: batch + within-batch article + within-article paragraph + difficulty level (330 versions).", 8)
    label(f, 0.25, 2.46, "Item-grouped gaze: 0.526 [0.511, 0.542], p = 0.0006, with 360 practice trials retained.", 8)
    label(f, 0.25, 2.26, "Without practice: 0.516 [0.499, 0.533], p = 0.115; does not reject chance (Additional file 1).", 8)
    for x in (1.24, 3.58, 5.92):
        arrow(f, x, 2.08, 1.92)
    audits = [
        ("Model ladder", "Material: item difficulty / length\nPooled gaze / EEG → fusion\nTemporal gaze / neural models\nConfigurations vary by corpus."),
        ("Leakage-removal ladder", "Ratios present in EEG input\n→ ratios removed, bands retained\n→ target channels excluded\nSeparate EEG-derived workload target."),
        ("Matched-budget prompting", "Retrospective ranking within reader.\nEqual trial counts for every policy.\nCompare material, gaze and both.\nOnline-compatible\n(offline-evaluated) threshold\ntransfer: secondary."),
    ]
    for i, (heading, body) in enumerate(audits):
        x = 0.14 + i * 2.34
        box(f, x, 0.30, 2.20, 1.60)
        label(f, x + 0.10, 1.69, heading, 8.7, weight="bold")
        label(f, x + 0.10, 1.46, body, 8, linespacing=1.47, va="top")
    label(f, 0.14, 0.10,
          "No joint new-reader/new-item test or prospective prompt intervention was evaluated.", 8)
    return f


def fig2():
    absent = ['YMS', 'YRH']
    a, b, c, effects = [deepcopy(VALUES[k]) for k in ('zuco','roamm','onestop','effects')]
    PLOTS.extend(a + b + c + effects)
    bar = VALUES["threshold"]
    gain = VALUES["increment_threshold"]
    f = canvas(7.16, 7.20)
    label(f, 0.10, 6.97, "(a) Selected prediction pipelines · mean reader AUC and 95% intervals", 10, weight="bold")
    groups = [("ZuCo · sentence", a), ("ROAMM · page", b), ("OneStop · paragraph", c)]
    for col, (name, rows) in enumerate(groups):
        left = 0.08 + col * 2.37
        label(f, left + 0.02, 6.69, name, 9, weight="bold")
        ax = axes(f, left + 1.22, 4.18, 1.02, 2.32)
        for i, entry in enumerate(rows):
            y = 10 - i
            m, (lo, hi) = entry["mean"], entry["ci95"]
            ax.barh(y, m - 0.4, left=0.4, height=0.57,
                    color=COLORS[entry["kind"]], alpha=0.42, edgecolor="none")
            ax.errorbar(m, y, xerr=[[m - lo], [hi - m]], fmt="o",
                        color=COLORS[entry["kind"]], markeredgecolor="black",
                        markeredgewidth=0.4, markersize=3.2, capsize=2, linewidth=0.8)
        ax.axvline(0.5, color="#333333", ls="--", lw=0.7)
        if col in (0, 2):
            ax.axvline(bar, color="#555555", ls=":", lw=0.9)
        ax.set(xlim=(0.4, 0.8), ylim=(-0.7, 10.6), xticks=[0.4, 0.6, 0.8],
               yticks=[10 - i for i in range(len(rows))],
               yticklabels=[entry["label"] for entry in rows])
        ax.tick_params(axis="y", length=0)
        clean(ax)
        ax.spines["left"].set_visible(False)
    label(f, 4.85, 4.52, "EEG unavailable.\nSeparate length baseline unavailable.\n‡ Held-out full keys; seen readers.\nGaze features include text length.",
          8, linespacing=1.60, bbox={"facecolor": "white", "edgecolor": "none", "pad": 2})
    label(f, 0.10, 4.52, "Pooled-gaze audit: no coverage\nfor " + ", ".join(absent) + ".\nAll reader scores retained.",
          8, linespacing=1.60, bbox={"facecolor": "white", "edgecolor": "none", "pad": 2})
    label(f, 0.10, 3.83, "Dashed: chance. Dotted in ZuCo/OneStop: analysis bar " + f"{bar:.2f}. † Single-seed temporal probes.", 8)
    label(f, 0.10, 3.64, "LR: logistic regression; GB: gradient boosting. Low-dim.: pooled EEG summaries + gaze.", 8)
    label(f, 0.10, 3.44, "‡ Item gaze: .526 [.511, .542], p = .0006; without 360 practice trials: .516 [.499, .533], p = .115.", 8)
    label(f, 0.10, 3.25, "Without practice trials, chance is not rejected (Additional file 1); difficulty .644 [.628, .660] is above .60.", 8)
    label(f, 0.10, 2.96, "(b) Paired changes · mean ΔAUC and 95% intervals", 10, weight="bold")
    ax = axes(f, 3.34, 0.54, 2.42, 2.20)
    for i, entry in enumerate(effects):
        m, (lo, hi) = entry["mean"], entry["ci95"]
        ax.errorbar(m, 9 - i, xerr=[[m - lo], [hi - m]], fmt="o", capsize=2,
                    color=COLORS[entry["kind"]], markeredgecolor="black",
                    markeredgewidth=0.4, markersize=3.6, linewidth=1)
        compact = lambda v, sign=False: format(v, "+.3f" if sign else ".3f").replace("0.", ".")
        label(f, 7.05, 0.54 + (9 - i + 0.5) / 10 * 2.20,
              f"{compact(m, True)} [{compact(lo)},{compact(hi)}]", 8, va="center", ha="right")
    ax.axvline(0, color="#333333", ls="--", lw=0.7)
    ax.axvline(gain, color="#555555", ls=":", lw=0.9)
    ax.set(xlim=(-0.27, 0.13), ylim=(-0.5, 9.5),
           yticks=list(range(9, -1, -1)), yticklabels=[x["label"] for x in effects],
           xticks=[-0.2, -0.1, 0, 0.1])
    ax.tick_params(axis="y", length=0, pad=5)
    clean(ax)
    ax.spines["left"].set_visible(False)
    label(f, 5.97, 2.82, "Mean [95% CI]", 8, weight="bold")
    label(f, 3.95, 0.15, "ΔAUC", 8.5)
    label(f, 0.10, 0.13, f"Dotted: +{gain:.2f} analysis threshold.", 8)
    return f


def fig3():
    models = [("Tempered PoE", "tempered", "#0072B2"),
              ("Vanilla PoE", "vanilla", "#56B4E9"),
              ("Masked MLP", "masked_mlp", "#E69F00")]
    means = {x['label']:x['r_mean_by_rung'] for x in VALUES['workload'][:3]}
    ref = VALUES['workload'][3]['r_reference_by_rung']
    pooled = VALUES['workload'][3]['pooled_footnote_only']
    PLOTS.extend(deepcopy(VALUES['workload']))
    f = canvas(3.50, 4.30)
    label(f, 0.12, 4.08, "Workload-target derivability audit", 10, weight="bold")
    ax = axes(f, 0.52, 1.66, 2.84, 1.86)
    for j, (name, _, color) in enumerate(models):
        vals = means[name]
        x = np.arange(len(vals)) + (j - 1) * 0.22
        ax.bar(x, vals, width=0.19, color=color, edgecolor="black", linewidth=0.45, label=name)
        ax.scatter(x, vals, s=10, color=color, edgecolor="black", linewidth=0.45, zorder=4)
    for i, val in enumerate(ref):
        ax.hlines(val, i - 0.38, i + 0.38, color="#333333", ls="--", lw=1.3, zorder=5)
    ax.set(xlim=(-0.55, 2.55), ylim=(0, 1.07), yticks=[0, 0.5, 1],
           xticks=[0, 1, 2], xticklabels=["Ratios\nin input", "No ratios;\nbands retained", "Target channels\nexcluded†"])
    for tick in ax.get_xticklabels():
        tick.set_linespacing(1.5)
    ax.set_ylabel("Mean within-reader correlation r", labelpad=4)
    clean(ax)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), ncol=2,
              frameon=False, columnspacing=1.0, handlelength=1.2)
    label(f, 0.12, 1.13, f"Dashed: pooled across-reader identity, r = {ref[0]:.3f}.", 8)
    label(f, 0.12, 0.93, f"Dashed, third rung: two-feature linear fit, r = {ref[2]:.3f}.", 8)
    label(f, 0.12, 0.73, f"† r = {pooled:.3f}: across reader rows (not comparable).", 8)
    label(f, 0.12, 0.53, "Learned heads: one saved run per configuration.", 8)
    label(f, 0.12, 0.33, "Learned heads: EEG-only evaluation.", 8)
    label(f, 0.12, 0.07, "PoE: product of experts; MLP: multilayer perceptron.", 8)
    return f



def get(file, key):
    value = PROMPT
    for part in key.split('.'):
        value = value[part]
    return value

def derived(label, value, expression):
    return value

def json_row(label, file, stem, kind, mean='auc_mean', interval='ci95'):
    entry = dict(label=label, mean=get(file, stem+'.'+mean), ci95=get(file, stem+'.'+interval), kind=kind)
    PLOTS.append(entry)
    return entry

def fig4():
    file = "r5/online_burden.json"
    policies = [("difficulty", "Material", "content"), ("gaze", "Gaze", "gaze"),
                ("gaze_plus_difficulty", "Gaze + difficulty", "fusion")]
    results = {}
    for corpus in ("roamm", "zuco"):
        results[corpus] = {}
        for policy, name, kind in policies:
            stem = f"{corpus}.matched.budget_10.{policy}"
            entry = json_row(f"{corpus}: {name}", file, stem, kind,
                             mean="precision_mean", interval="precision_ci")
            vals = get(file, f"{stem}.per_reader_precision")
            assert np.isclose(np.mean(list(vals.values())), entry["mean"], rtol=0, atol=1e-12)
            entry["reader_values"] = vals
            results[corpus][policy] = entry
        base = results[corpus]["difficulty"]["mean"] - get(file, f"{corpus}.matched.budget_10.difficulty.lift_vs_base_mean")
        results[corpus]["base"] = derived(f"{corpus} mean failure base rate", base,
                                            "matched difficulty precision minus lift over base")
    f = canvas(7.16, 3.72)
    label(f, 0.10, 3.50, "Retrospective within-reader ranking · nominal 10% matched budget", 10, weight="bold")
    label(f, 0.10, 3.24, "(a) Precision with 95% intervals", 9, weight="bold")
    label(f, 3.67, 3.24, "(b) Reader points and mean diamonds", 9, weight="bold")
    aa = axes(f, 0.55, 0.77, 2.80, 2.17)
    bb = axes(f, 4.92, 0.77, 2.06, 2.17)
    for i, corpus in enumerate(("roamm", "zuco")):
        start = i * 4.3
        for j, (policy, name, kind) in enumerate(policies):
            entry = results[corpus][policy]
            m, (lo, hi) = entry["mean"], entry["ci95"]
            aa.bar(start + j, m, width=0.70, color=COLORS[kind], alpha=0.65,
                   edgecolor="black", linewidth=0.45, label=name if i == 0 else None)
            aa.errorbar(start + j, m, yerr=[[m - lo], [hi - m]], fmt="D", markersize=3.4,
                        color="black", markerfacecolor="white", capsize=2, linewidth=0.8)
            vals = np.array(list(entry["reader_values"].values()))
            # Jitter only the categorical coordinate; measured precision is unchanged.
            jitter = np.random.default_rng(i * 3 + j).uniform(-0.23, 0.23, len(vals))
            y = 5 - (i * 3 + j)
            bb.scatter(vals, y + jitter, s=10, color=COLORS[kind], alpha=0.65,
                       edgecolor="black", linewidth=0.25)
            bb.scatter([m], [y], marker="D", s=30, facecolor="white",
                       edgecolor="black", linewidth=0.9, zorder=5)
        base = results[corpus]["base"]
        aa.hlines(base, start - 0.50, start + 2.50, color="#333333", ls="--", lw=0.9)
        aa.text(start + 1, 0.67, f"Base {base:.3f}", ha="center", fontsize=8)
    aa.set(xlim=(-0.70, 7.0), ylim=(0, 0.73), xticks=[1, 5.3], xticklabels=["ROAMM", "ZuCo"],
           yticks=[0, 0.2, 0.4, 0.6], ylabel="Question-answer failure precision")
    aa.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
              frameon=False, handlelength=1.0, columnspacing=0.7, handletextpad=0.4)
    bb.set(xlim=(-0.04, 1.04), ylim=(-0.6, 5.6), xticks=[0, 0.5, 1], yticks=list(range(5, -1, -1)),
           yticklabels=[f"{c}: {name}" for c in ("ROAMM", "ZuCo") for _, name, _ in policies])
    bb.tick_params(axis="y", length=0)
    bb.set_xlabel("Per-reader precision", labelpad=4)
    for ax in (aa, bb):
        clean(ax)
    bb.spines["left"].set_visible(False)
    label(f, 0.10, 0.46, "Dashed: corpus failure base rate. Diamonds: means; small points: individual readers.", 8)
    label(f, 0.10, 0.28, "The saved results contain no OneStop matched-budget analysis.", 8)
    label(f, 0.10, 0.10, "Online-compatible (offline-evaluated) threshold transfer: separate table.", 8)
    return f


def current_fig2(data_dir):
    for panel, groups in [('2a', ['zuco', 'roamm', 'onestop']), ('2b', ['effects'])]:
        for group in groups:
            VALUES[group] = []
        with (data_dir / f'figure_{panel}.csv').open(newline='') as f:
            for row in csv.DictReader(f):
                VALUES[row['group']].append(dict(label=row['label'], kind=row['kind'], source=row['source'],
                    mean=float(row['mean']), ci95=[float(row['ci_low']), float(row['ci_high'])]))
    fig = fig2()
    note = next(t for t in fig.texts if t.get_text().startswith('Without practice trials'))
    note.set_text(note.get_text().replace('Additional file 1', 'Supplementary Information 1, Table S-13'))
    note.set_fontsize(7.7)
    return fig


def current_fig4(data_dir):
    with (data_dir / 'figure_4.csv').open(newline='') as f:
        matched = {}
        for row in csv.DictReader(f):
            m = float(row['mean'])
            by_policy = matched.setdefault(row['corpus'], {})
            policy = by_policy.setdefault(row['policy'], dict(precision_mean=m,
                precision_ci=[float(row['ci_low']), float(row['ci_high'])],
                lift_vs_base_mean=m-float(row['failure_base']), per_reader_precision={}))
            policy['per_reader_precision'][row['reader']] = float(row['reader_precision'])
    for corpus, policies in matched.items():
        PROMPT[corpus]['matched']['budget_10'] = policies
    fig = fig4()
    ax = fig.axes[0]
    ax.set_ylim(0, .86)
    ax.set_yticks([0, .2, .4, .6, .8])
    for text in ax.texts:
        if text.get_text().startswith('Base '):
            text.set_y(.805)
    return fig


def published_master(name, stem):
    import fitz
    with fitz.open(WORK / 'figures' / (name+'.pdf')) as doc:
        doc.save(SCRATCH / (stem+'.pdf'), deflate=True, no_new_id=True)
        doc[0].get_pixmap(dpi=240).save(SCRATCH / (stem+'.png'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('figure', choices=['fig1','fig2','fig3','fig4'])
    parser.add_argument('--historical', action='store_true', help='use the position-key data and earlier layout')
    parser.add_argument('--plot-data', type=Path, default=PLOT_DATA, help='directory of article-page plotting CSVs')
    args = parser.parse_args()
    names = dict(fig1='fig1_overview',fig2='fig2_evidence',fig3='fig3_ladder',fig4='fig4_prompting')
    name = names[args.figure]
    if args.historical:
        fig = globals()[args.figure]()
    elif args.figure == 'fig2':
        fig = current_fig2(args.plot_data)
    elif args.figure == 'fig4':
        fig = current_fig4(args.plot_data)
    else:
        published_master(name, 'fig1' if args.figure == 'fig1' else name)
        return 0
    folder = SCRATCH
    for ext in ['pdf','png']:
        dest = folder / (('fig1' if args.figure == 'fig1' else name)+'.'+ext)
        kwargs = {'metadata':{'CreationDate':None,'ModDate':None}} if ext=='pdf' else {}
        fig.savefig(dest,dpi=300,facecolor='white',**kwargs)
        log('OUTPUT '+str(dest)+' sha256='+hashlib.sha256(dest.read_bytes()).hexdigest())
    if args.figure == 'fig2':
        import fitz
        doc = fitz.open(folder / (name+'.pdf'))
        # The panel boundary lies in the deliberately blank gap between 3.08 and 3.12 inches.
        w,h = doc[0].rect.width,doc[0].rect.height
        for panel,clip in [('a',fitz.Rect(0,0,w,h-3.12*72)),('b',fitz.Rect(0,h-3.08*72,w,h))]:
            out = fitz.open()
            page = out.new_page(width=clip.width,height=clip.height)
            page.show_pdf_page(page.rect,doc,0,clip=clip)
            panel_path = folder/(name+'_'+panel+'.pdf')
            # Retain the distributed panel's document ID on regeneration.
            # MuPDF otherwise changes this trailer metadata on every save.
            if panel_path.exists():
                with fitz.open(panel_path) as previous:
                    kind, value = previous.xref_get_key(-1, 'ID')
                if kind == 'array':
                    out.xref_set_key(-1, 'ID', value)
            out.save(panel_path, no_new_id=True)
            page.get_pixmap(matrix=fitz.Matrix(300/72,300/72)).save(folder/(name+'_'+panel+'.png'))
    plt.close(fig)
    return 0
if __name__ == '__main__':
    sys.exit(main())
