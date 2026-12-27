"""Generate the Skydex figure directly from the attached measurements.
Run python3 plot.py from the code folder with pandas, numpy, matplotlib and Pillow.
"""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

root=Path(__file__).resolve().parent
ink,sub,grid='#14283b','#41576c','#dce5eb'
teal,orange,blue='#007978','#c45216','#315eab'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,
    'text.color':ink,'axes.labelcolor':sub,'xtick.color':sub,'ytick.color':sub,
    'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,
    'axes.edgecolor':'#a3b4c0','axes.linewidth':.9,'xtick.major.size':0,
    'ytick.major.size':0,'xtick.major.pad':7,'ytick.major.pad':7,
    'axes.axisbelow':True,'axes.labelpad':8,'axes.titlecolor':ink})

def panel(position):
    a=fig.add_axes(position)
    a.grid(axis='y',color=grid,lw=.85)
    return a

def mark(x,y,title,**kw):
    fig.text(x,y,title,va='center',**kw)

def export(filename):
    path=Path(sys.argv[1]) if len(sys.argv)>1 else root/filename
    fig.savefig(path,dpi=140,format="webp",pil_kwargs={'quality':92,'method':6})
    plt.close(fig)

fig=plt.figure(figsize=(11,8.4),facecolor='white')
cat=pd.read_csv(root/'catalog.csv')
mark(.04,.947,'Two candidate eclipses in Gaia and TESS',fontsize=22,weight='bold')
mark(.04,.894,'TESS combines many cycles. Gaia samples one fading visit and two recoveries.',fontsize=13,color=sub)
fig.add_artist(plt.Line2D([.04,.966],[.527,.527],transform=fig.transFigure,lw=1,color=grid))
for ix,top in enumerate([.824,.474]):
    r=cat.iloc[ix]
    tag=r.star.split()[-1][:5]
    p=r.period_d
    z=pd.read_csv(root/(tag+'.csv'))
    z['offset']=((z.mjd_tdb-(r.mid_eclipse_bjd_tdb-2400000.5)+p/2)%p-p/2)*1440
    mark(.04,top,r.star.replace('-','−'),fontsize=16.3,weight='bold')
    mark(.277,top,('197.00 min' if ix==0 else '118.71 min (tentative)'),fontsize=13.3,color=teal,weight='bold')
    mark(.644,top,'Gaia  ·  '+('9 March 2016' if ix==0 else 'April 2018 and October 2019'),fontsize=11.5,weight='bold')
    bottom=top-.232
    a=panel([.112,bottom,.415,.191])
    a.axvline(0,color='#98b4b7',linestyle=':',lw=1.5)
    a.axhline(0,color='#8da7b5',lw=1)
    v=z[(z.band=='T') & (z.offset.abs()<8.5)]
    bins=v.groupby(v.offset.round()).deficit.agg(['mean','sem'])
    a.errorbar(bins.index,-bins['mean'],bins['sem'],fmt='o',color=teal,
               ms=6.3,mec='white',mew=.8,capsize=2.6,lw=1.6)
    a.set(xlim=(-8.7,8.7),xticks=[-8,-4,0,4,8],ylabel='TESS change (e⁻/s)')
    a.set_ylim(*([-.66,.22] if ix else [-1.64,.54]))
    a.set_yticks([-.6,-.4,-.2,0,.2] if ix else [-1.5,-1,-.5,0,.5])
    b=panel([.665,bottom,.296,.191])
    b.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    b.set_ylabel('Gaia brightness')
    for key,clr,symbol in ([(51,orange,'o')] if ix==0 else [(68,blue,'D'),(0,orange,'o')]):
        q=z[(z.band=='G') & (z.group==key)]
        b.errorbar(q.offset*60,1-q.deficit,q.error,fmt=symbol,color=clr,
                   ms=6.4,mec='white',mew=.8,capsize=2.4,lw=1.4)
    if ix==0:
        b.set(xlim=(-200,-160),xticks=[-200,-190,-180,-170,-160],
              ylim=(.1,.706),yticks=[.2,.4,.6])
    else:
        b.set(xlim=(-1,69),xticks=[0,15,30,45,60],ylim=(.49,1.005),yticks=[.5,.65,.8,.95])
        b.text(.04,.82,'2019',color=orange,weight='bold',transform=b.transAxes)
        b.text(.76,.14,'2018',color=blue,weight='bold',transform=b.transAxes)
        a.set_xlabel('Minutes from fitted mid-eclipse',fontsize=11.6)
        b.set_xlabel('Seconds from fitted mid-eclipse',fontsize=11.6)
mark(.04,.092,'TESS points average one minute of orbital phase. Each exposure lasts 200 seconds.',fontsize=12,color=sub)
mark(.04,.045,'Gaia points show individual detector readings relative to the usual brightness.',fontsize=12,color=sub)
export('eclipses.webp')
