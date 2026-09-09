"""Regenerate the figure and audit tables from the saved inference JSON files.

Chart contract: one point per recoding scheme/predictor; centered PCA of the
same 190 AA-pair features. Full view preserves all points; two explicitly
labelled zooms resolve the main cloud and the three 3Di predictors. Descriptive
geometry, not accuracy. Static Matplotlib PNG/SVG for the CSUBST Wiki.
Palette: neutral recodings and one blue root for 3Di; distinct labelled markers.
"""
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from csubst import recoding

root = Path(__file__).resolve().parent
fixed = json.loads((root / 'fixed.json').read_text())
features = dict(fixed['features'])
backends = ['prostt5', 'prostt5-cnn', 'esm3di-35m']
predictions = {b: json.loads((root / (b + '.json')).read_text()) for b in backends}
input_hash = hashlib.sha256((root / 'PGK.alignment.fa').read_bytes()).hexdigest()
assert fixed['input_sha256'] == input_hash
for b, d in predictions.items():
    assert d['input_sha256'] == input_hash
    features[b] = d['features']
names = list(features)
matrix = np.array(list(features.values()))
assert matrix.shape == (14, 190) and np.isfinite(matrix).all()
coords, explained = recoding._project_pca_2d(matrix)
# Fix the arbitrary PCA signs by orienting each component's largest score positive.
for axis in range(2):
    if coords[np.argmax(np.abs(coords[:, axis])), axis] < 0:
        coords[:, axis] *= -1
with (root / 'features.csv').open('w') as f:
    writer = csv.writer(f, lineterminator='\n')
    pairs = [a + b for i, a in enumerate(recoding._CANONICAL_AA) for b in recoding._CANONICAL_AA[i+1:]]
    writer.writerow(['scheme'] + pairs)
    writer.writerows([name] + features[name] for name in names)
with (root / 'coordinates.csv').open('w') as f:
    writer = csv.writer(f, lineterminator='\n')
    writer.writerow(['scheme', 'PC1', 'PC2'])
    writer.writerows([name, *xy] for name, xy in zip(names, coords))
print(dict(zip(names, coords.tolist())))
print('Explained variance:', explained)

labels = {'no': 'no (20 AA)', 'prostt5': '3Di · ProstT5',
          'prostt5-cnn': '3Di · ProstT5-CNN', 'esm3di-35m': '3Di · ESM3Di-35M'}
markers = {'prostt5': 'o', 'prostt5-cnn': 's', 'esm3di-35m': '^'}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'svg.fonttype': 'none'})
fig, axes = plt.subplots(1, 3, figsize=(15, 6.6), gridspec_kw={'width_ratios': [1, 1.2, 1.15]})
fig.subplots_adjust(left=.06, right=.985, top=.78, bottom=.28, wspace=.40)
fig.suptitle('PCA of amino-acid recoding schemes and 3Di predictors', x=.06, y=.97,
             ha='left', fontsize=17, fontweight='bold')
aa = predictions[backends[0]]['aa_alignment']
fig.text(.06, .895, f'PGK · {len(aa)} aligned sequences · {len(next(iter(aa.values())))} codon positions · '
         '190 amino-acid-pair features · one shared PCA', fontsize=11)
panels = [names, [n for n in names if n != 'srchisq6'], backends]
titles = ['A  All schemes', 'B  Main group (zoom)', 'C  3Di predictors (zoom)']
for ax, included, title in zip(axes, panels, titles):
    indices = [names.index(n) for n in included]
    xy = coords[indices]
    span = np.ptp(xy, axis=0)
    span = np.maximum(span, .01)
    ax.set_xlim(xy[:, 0].min() - .18*span[0], xy[:, 0].max() + .45*span[0])
    ax.set_ylim(xy[:, 1].min() - .22*span[1], xy[:, 1].max() + .22*span[1])
    ax.set_title(title, loc='left', fontsize=11, pad=15, fontweight='bold')
    ax.set_xlabel(f'PC1 ({explained[0]:.1%})')
    ax.set_ylabel(f'PC2 ({explained[1]:.1%})')
    ax.grid(alpha=.15, linewidth=.7)
    # Expand limits, never crop points, while preserving equal PCA units.
    bounds = ax.get_position()
    physical = np.array([bounds.width * 15, bounds.height * 6.6])
    limits = np.array([ax.get_xlim(), ax.get_ylim()])
    scale = max(np.diff(limits, axis=1).ravel() / physical)
    mid = limits.mean(axis=1)
    half = physical * scale / 2
    ax.set_xlim(mid[0] - half[0], mid[0] + half[0])
    ax.set_ylim(mid[1] - half[1], mid[1] + half[1])
    ax.set_aspect('equal', adjustable='box')
    for n in included:
        x, y = coords[names.index(n)]
        is_3di = n in backends
        ax.scatter(x, y, s=48 if is_3di else 25, marker=markers.get(n, 'o'),
                   color='#2870A8' if is_3di else '#454545',
                   edgecolor='white', linewidth=.45, zorder=3)
        # The overview labels only the outlier; adjacent panels label every point.
        if ax is axes[0] and n != 'srchisq6':
            continue
        if ax is axes[1] and is_3di:
            continue
        offsets = {'kgb6': (-28, 20), 'dayhoff6': (7, 8), 'sr6': (8, -13),
                   'kgbauto6': (8, 5), 'dayhoff12': (-36, -15), 'dayhoff15': (-35, -20),
                   'dayhoff18': (-23, -28), 'no': (12, -18)}
        offset = offsets.get(n, (6, 6)) if ax is axes[1] else (6, 6)
        ax.annotate(labels.get(n, n), (x, y), xytext=offset, textcoords='offset points',
                    fontsize=9, color='#202020',
                    arrowprops={'arrowstyle': '-', 'color': '#999999', 'lw': .6}
                    if n in offsets and ax is axes[1] else None)
    if ax is axes[0]:
        cluster = coords[[names.index(n) for n in panels[1]]].mean(axis=0)
        ax.annotate('Main group → panel B', cluster, xytext=(0, -45),
                    textcoords='offset points', ha='center', fontsize=9,
                    arrowprops={'arrowstyle': '-', 'color': '#888888'})
    if ax is axes[1]:
        cluster = coords[[names.index(n) for n in backends]].mean(axis=0)
        ax.annotate('3Di → panel C', cluster, xytext=(30, 28),
                    textcoords='offset points', fontsize=9,
                    arrowprops={'arrowstyle': '-', 'color': '#888888'})
fig.text(.06, .065, 'Fixed recodings: AA co-membership (0/1). 3Di: similarity of dataset-specific AA→3Di distributions.\n'
         'srchisq6 and kgbauto6 are inferred from PGK. Zoom panels retain the same PCA coordinates; axis ranges differ.\n'
         'Distances describe these features on this dataset; they do not measure prediction accuracy.',
         fontsize=10, linespacing=1.5, color='#444444')
for suffix in ['png', 'svg']:
    fig.savefig(root / ('recoding-pca-pgk.' + suffix), dpi=200, facecolor='white')
svg_path = root / 'recoding-pca-pgk.svg'
svg_path.write_text('\n'.join(line.rstrip() for line in svg_path.read_text().splitlines()) + '\n')
summary = {'figure_version': '1.0.0', 'source_commit': 'dd37bee67b39199a1920600cf00c0ecb8566f477',
           'input_sha256': input_hash, 'n_sequences': len(aa),
           'aligned_codon_positions': len(next(iter(aa.values()))),
           'explained_variance_ratio': explained.tolist(), 'schemes': names}
(root / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
