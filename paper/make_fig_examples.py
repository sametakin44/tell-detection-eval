import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Circle
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':7})
# Reads the chips written by notebook 16 (copy its chips/ folder next to this script).
TAGS={'A0':'A_open_land_recovered_0','B2':'B_under_village_recovered_2','C1':'C_missed_1','C3':'C_missed_3','D0':'D_high_score_no_record_0','D1':'D_high_score_no_record_1'}
H=600
EX=[('A0','(a) Recorded mound, open land: found'),('B2','(b) Recorded mound under a village: found'),
    ('C1','(c) Recorded mound with surface traces: missed'),('C3','(d) Recorded flat site: missed'),
    ('D0','(e) High score, no record: modern village'),('D1','(f) High score, no record: dissected terrain')]
fig,axes=plt.subplots(3,4,figsize=(7.2,5.6))
for k,(tag,title) in enumerate(EX):
    r,c=divmod(k,2)
    for j,kind in enumerate(('s2','hs')):
        ax=axes[r,2*c+j]; im=plt.imread(f'chips/{TAGS[tag]}_{kind}.png')
        ax.imshow(im,extent=(-H,H,-H,H),cmap='gray' if im.ndim==2 else None,interpolation='nearest' if kind=='hs' else 'bilinear')
        ax.add_patch(Circle((0,0),200,fill=False,ec='#ffd400',lw=1.0,ls='--'))
        if j==0:
            ax.plot([H-560,H-60],[-H+70]*2,color='white',lw=2.2); ax.text(H-310,-H+110,'500 m',color='white',ha='center',fontsize=6)
            ax.set_title(title,fontsize=7,loc='left',x=0.0)
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_xlim(-H,H); ax.set_ylim(-H,H)
axes[0,0].text(-H, H+260, '', fontsize=7)

fig.tight_layout(w_pad=0.4,h_pad=1.6)
fig.savefig('fig_examples.pdf'); fig.savefig('fig_examples.png', dpi=300)
