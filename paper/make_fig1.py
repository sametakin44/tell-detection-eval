import json, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = json.load(open('results_eval08.json'))
regions = [('khabur','Khabur'),('harran','Harran'),('konya','Konya'),('ic_anadolu_dogu','E. central Anatolia'),
           ('guneydogu','SE Anatolia'),('bati_anadolu','W. Anatolia'),('kuzey_irak','N. Iraq')]
series = [('A_within','Within region','#00b894','o'),('C_logo','Leave-one-region-out','#f47230','s'),('B_khabur_only','Khabur-only','#2563C9','D')]
plt.rcParams.update({'pdf.fonttype': 42, 'font.size': 9, 'font.family': 'DejaVu Sans'})
fig, ax = plt.subplots(figsize=(6.3, 3.6))
off = {'A_within': 0.22, 'C_logo': 0.0, 'B_khabur_only': -0.22}
for i, (k, lab) in enumerate(regions):
    y = len(regions) - 1 - i
    ax.axhline(y, color='#E6E6E6', lw=0.8, zorder=0)
    for key, name, col, mk in series:
        v = R[key].get(k, {}).get('F1')
        if not v: continue
        lo, hi = v['auc_ci']
        ax.errorbar(v['auc'], y + off[key], xerr=[[v['auc'] - lo], [hi - v['auc']]], fmt=mk, color=col, ms=5.5,
                    elinewidth=1.2, capsize=0, mec='white', mew=0.6, label=name if i == 0 or (k == 'harran' and key == 'B_khabur_only') else None, zorder=3)
        if key == 'B_khabur_only' and v['auc'] < 0.5:
            ax.text(lo - 0.012, y + off[key], f"{v['auc']:.2f}", va='center', ha='right', fontsize=8, color='#222222')
ax.axvline(0.5, color='#999999', ls=(0, (4, 3)), lw=1, zorder=1)
ax.text(0.503, len(regions) - 0.45, 'chance', fontsize=8, color='#555555', va='bottom')
ax.set_yticks(range(len(regions))); ax.set_yticklabels([l for _, l in regions][::-1])
ax.set_xlim(0.25, 0.95); ax.set_ylim(-0.6, len(regions) - 0.1); ax.set_xlabel('AUC (95% block-bootstrap CI)')
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.tick_params(axis='y', length=0)
h, l = ax.get_legend_handles_labels(); order = [l.index(n) for _, n, _, _ in series]
ax.legend([h[j] for j in order], [l[j] for j in order], loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=3, frameon=False, fontsize=8.5, handletextpad=0.3)
fig.tight_layout(); fig.savefig('fig1_auc_transfer.pdf')
