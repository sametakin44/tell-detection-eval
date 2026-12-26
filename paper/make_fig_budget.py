import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
c = pd.read_csv('budget_curves_khabur.csv'); BASE_RATE = 0.057
LAB = {'model_F1': 'Model (F1)', 'model_F0': 'Model (F0)', 'base_GHSL': 'Built-up share', 'base_GHSL+TPI300': 'Built-up + TPI 300 m', 'base_TPI100': 'TPI 100 m', 'base_TPI300': 'TPI 300 m'}
COL = {'model_F1': '#257de0', 'model_F0': '#84b9f3', 'base_GHSL': '#f47230', 'base_GHSL+TPI300': '#00b894', 'base_TPI100': '#a6a6a6', 'base_TPI300': '#555555'}
LS = {'base_TPI100': '--', 'base_TPI300': '-.'}
plt.rcParams.update({'pdf.fonttype': 42, 'font.size': 8.5, 'font.family': 'DejaVu Sans'})
fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.6))
for k in LAB:
    d = c[c.score == k]; lw = 2.0 if k == 'model_F1' else 1.2
    for a, col in zip(ax, ('recall_all', 'recall_open_land', 'precision')):
        a.plot(d.budget * 100, d[col], color=COL[k], lw=lw, ls=LS.get(k, '-'), label=LAB[k])
for a in ax[:2]: a.plot([0, 50], [0, 0.5], color='#999999', ls=':', lw=0.9, label='Random')
ax[2].axhline(BASE_RATE, color='#999999', ls=':', lw=0.9); ax[2].text(30, BASE_RATE - 0.035, 'base rate (5.7%)', fontsize=7, color='#666666')
for a, t in zip(ax, ['(a) Recall, all sites', '(b) Recall, open-land sites', '(c) Precision (hit within 200 m)']):
    a.set_title(t, fontsize=8.5, loc='left'); a.set_xlim(0, 50); a.axvline(10, color='#dddddd', lw=0.8, zorder=0)
    a.set_xlabel('Land flagged (%)')
    for sp in ('top', 'right'): a.spines[sp].set_visible(False)
ax[0].set_ylim(0, 1); ax[1].set_ylim(0, 1); ax[2].set_ylim(0, 0.62); ax[0].set_ylabel('Share')
h, l = ax[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=4, frameon=False, fontsize=7.5, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.14, 1, 1)); fig.savefig('fig_budget_curves.pdf')
