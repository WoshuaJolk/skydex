"""Display measured right ascension displacements and the velocity-based model."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

d=Path(__file__).resolve().parent
out=d.parents[1]/'assets'/d.name/'stretch.png'
out.parent.mkdir(parents=True,exist_ok=True)
q=json.loads((d/'results.json').read_text())['scale']
p=pd.read_csv(d/'predictions.csv')
l=pd.read_csv(d/'links.csv')
a=pd.read_csv(d/'calibration.csv').groupby('AGCNr')[['ra','RAdeg_HI']].mean()
t=p[~p.previous & ~p.ID_FASHI.isin(l.dr1)]
ink='#172f49'
blue='#006e77'
brown='#b04420'
sub='#52677d'
bg='#fbfaf7'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':ink,'axes.labelcolor':ink,
        'ytick.color':sub,'xtick.color':sub,'axes.spines.top':False,'axes.spines.left':False,
        'axes.spines.right':False,'axes.spines.bottom':False})
fig=plt.figure(figsize=(9.4,7.4),facecolor=bg)
fig.text(.05,.925,'The position offset grows along each strip',size=19,weight='bold')
fig.text(.054,.866,'A 0.659% stretch inferred from redshifts predicts the drift in right ascension',size=12.7)
ax=fig.add_axes([.12,.236,.823,.536],facecolor='none')
x=np.linspace(0,30,101)
ax.plot(x,60*q*x,color=ink,ls='--',lw=1.5,zorder=1)
ax.set(xlim=(-.65,30.65),ylim=(-1.35,12.25),xticks=np.arange(0,31,5),yticks=np.arange(0,13,2))
ax.grid(lw=.75,color='#dce4e7')
ax.tick_params(length=0,labelsize=11,pad=6)
ax.set_axisbelow(True)
ax.set_xlabel('DR1 right ascension from strip start (degrees)',size=12,labelpad=8)
ax.set_ylabel('Change in RA coordinate (arcminutes)',size=12,labelpad=9)
ax.scatter(a.ra-330,60*(a.RAdeg_HI-a.ra),marker='o',s=68,facecolors='none',
           edgecolors=sub,linewidths=1.55,label='Prior ALFALFA',zorder=2)
for radio,color,label,marker in [(True,blue,'New H I links','o'),(False,brown,'New NED links','D')]:
    r=l[(l.source!='NED')==radio]
    start=np.where(r.strip=='north',330.,0.)
    ax.scatter(r.ra_old-start,60*(r.ref_ra-r.ra_old),color=color,marker=marker,s=79,
               edgecolors=bg,linewidths=1,label=label,zorder=3)
ax.scatter(t.ra-t.anchor,np.full(len(t),-.91),color='#8292a3',marker='|',s=100,
           linewidths=1.2,label='No match')
ax.legend(loc='lower left',bbox_to_anchor=(-.073,1.015),ncol=4,fontsize=11,frameon=False,
          columnspacing=1.35,handletextpad=.3,borderaxespad=0)
fig.text(.049,.085,'Strip starts    330° at Dec +34.9°     •     0° at Dec −5°     •     RA differences before projection',size=11.1,color=sub)
fig.text(.049,.043,'The search required candidates within 1′ of the predicted sky position. Ticks show 22 unmatched rows.',size=10.8,color=sub)
fig.savefig(out,dpi=125)
