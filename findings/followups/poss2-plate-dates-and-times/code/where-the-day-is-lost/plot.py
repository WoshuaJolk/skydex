"""Draw the six night comparisons from profiles.csv. Output goes to the working directory."""
from datetime import date
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parent
with (ROOT/'profiles.csv').open(newline='') as raw:
    curves={(r['plate'],r['asteroid'],r['trial']):[float(r[f'p{j}']) for j in range(250)]
            for r in csv.DictReader(raw)}
with (ROOT/'corrections.csv').open(newline='') as raw:
    rows={r['plate']:r for r in csv.DictReader(raw)}
def label(s):
    return date.fromisoformat(s[:10]).strftime('%d %b %Y').lstrip('0')

fig,axs=plt.subplots(3,2,figsize=(11.5,8.7),sharex=True,sharey=True)
fig.subplots_adjust(left=.165,right=.963,wspace=.115,top=.775,bottom=.157,hspace=.35)
ink,dim,teal,gray='#122e42','#465d68','#006854','#b35624'
plt.rcParams.update({'font.family':'DejaVu Sans'})
fig.text(.035,.937,'Six asteroid trails favor the proposed nights',fontsize=22,weight='bold',color=ink)
fig.text(.035,.891,'Each curve measures the contrast along the predicted path on the same Palomar plate.',fontsize=12,color=dim)
for x,color,txt in [(.166,teal,'Proposed night'),(.408,gray,'Catalogued night'),(.68,dim,'Predicted exposure interval')]:
    if x==.68:fig.add_artist(plt.Rectangle((x,.829),.032,.021,transform=fig.transFigure,fc='#e1ecf2'))
    else:fig.add_artist(plt.Line2D([x,x+.031],[.839,.839],transform=fig.transFigure,color=color,lw=3))
    fig.text(x+.04,.833,txt,color=color,fontsize=11,weight='bold')
for i,(plate,asteroid) in enumerate([(p,a) for p,a,q in curves if q=='proposed']):
    rr,cc=divmod(i,2)
    ax=axs[rr,cc]
    sx=tx=np.linspace(-.36,1.36,250)
    sy=curves[plate,asteroid,'proposed']
    ty=curves[plate,asteroid,'log date']
    ax.axvspan(0,1,fc='#e1ecf2',zorder=-2)
    ax.axhline(0,lw=.75,color='#9babad')
    ax.plot(tx,ty,lw=1.55,c=gray)
    ax.plot(sx,sy,lw=2.15,c=teal)
    ax.set_ylim(-8,16)
    ax.set_xlim(-.36,1.36)
    ax.spines[:].set_visible(False)
    ax.set_yticks([-5,0,5,10])
    ax.set_xticks([0,.5,1],['Start','Midpoint','End'])
    ax.tick_params(axis='both',length=0,labelsize=9,colors=dim)
    ax.set_title('Asteroid '+asteroid,fontsize=11,color=ink,loc='left',weight='bold',pad=5)
    if cc==0:
        h=ax.get_position().y0+.108
        fig.text(.035,h,plate,fontsize=12,weight='bold',color=ink)
        fig.text(.035,h-.035,label(rows[plate]['proposed_start_ut']),fontsize=10,color=teal)
        fig.text(.035,h-.062,label(rows[plate]['parent_start_ut']),fontsize=10,color=gray)
fig.text(.035,.077,'Contrast is measured against nearby sky and clipped before averaging. Shading uses the recorded exposure length.',fontsize=10,color=dim)
fig.text(.035,.048,'These are selected matches. Data from STScI DSS, the Palomar Oschin Schmidt Telescope, JPL Horizons and VizieR VI/114.',fontsize=10,color=dim)
fig.savefig('night-tests.webp',dpi=152,format='webp',pil_kwargs={'lossless':True})
