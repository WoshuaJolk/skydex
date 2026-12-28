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

from matplotlib.dates import YearLocator, DateFormatter
fig=plt.figure(figsize=(11,8.4),facecolor='white')
b=pd.read_csv(root/'wd_j1834-6752_brightness.csv')
g=b[b['filter']=='G'].sort_values('mjd_barycentric').copy()
g['t']=pd.to_datetime(g.mjd_barycentric-40587,unit='D')
audit=pd.read_csv(root/'gaia_visit_audit.csv',dtype={'transit_id':str})
assert list(audit.date)==list(g.date)
g['warning']=audit.attitude_flag.to_numpy()
dips=g[g.dip]
mark(.04,.947,'Seven faint Gaia visits to WD J1834−6752',fontsize=21,weight='bold')
mark(.04,.89,'Seven of 151 visits fell below 90% of the median. Excluding the flagged day leaves six of 148.',fontsize=12.2,color=sub)
a=panel([.103,.536,.85,.295])
a.set(ylim=(.28,1.307),yticks=[.4,.6,.8,1,1.2],ylabel='Gaia brightness')
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
a.xaxis.set_major_locator(YearLocator())
a.xaxis.set_major_formatter(DateFormatter('%Y'))
a.axhline(1,color='#8da7b5',lw=1)
a.scatter(g.loc[~g.dip,'t'],g.loc[~g.dip,'level'],s=22,color='#52778c',alpha=.68,edgecolor='none')
for warn,part in dips.groupby('warning'):
    a.errorbar(part.t,part.level,part.error,fmt='o',ms=7.4,color=orange,capsize=3,
               mfc='white' if warn else orange,mec=orange if warn else 'white',mew=1.5 if warn else 1,lw=1.5)
flag=dips[dips.warning].iloc[0]
a.annotate('2 Dec 2015\nPointing warning',(flag.t,flag.level),xytext=(-46,-7),
           ha='right',va='center',textcoords='offset points',color=ink,fontsize=10.5,
           arrowprops={'arrowstyle':'-','color':orange,'lw':1.25,'shrinkB':8})
for j,v in enumerate(dips.itertuples(),1):
    a.annotate(str(j),(v.t,v.level),xytext=(0,-22 if j!=1 else 15),textcoords='offset points',ha='center',color=orange,weight='bold')
mark(.04,.423,'Brighter stars at each dip',fontsize=14.2,weight='bold')
mark(.04,.382,'Lowest relative flux among stars at least 5× brighter',fontsize=10.9,color=sub)
mark(.565,.423,'DECam on 28–29 June 2016',fontsize=14.2,weight='bold')
mark(.565,.382,'The open square has a quality flag.',fontsize=10.9,color=sub)
a=panel([.103,.146,.357,.205])
u=pd.read_csv(root/'j1834_gaia_field.csv',dtype={'source_id':str})
t=u.mean_af_time+55197
time=t-1.550519768e-8*(t+2400000.5-2443144.5003725)-6.55e-5/86400
own=u.source_id=='6433161479496767488'
fv=u.median_af_flux/u.groupby('source_id').median_af_flux.transform('median')
for j,v in enumerate(dips.itertuples(),1):
    k=u.index[own & ((time-v.mjd_barycentric).abs()*86400<2)].item()
    minimum=fv[(~own)&((t-t[k]).abs()*86400<90)].min()
    a.plot([j,j],[v.level,minimum],color='#a6bdc9',lw=1.3)
    a.plot(j,minimum,'D',color=teal,ms=5.6)
    a.plot(j,v.level,'o',color=orange,ms=6.9,mfc='white' if v.warning else orange,mew=1.6)
a.set(xlim=(.55,7.45),xticks=range(1,8),ylim=(.32,1.06),yticks=[.4,.6,.8,1],xlabel='Gaia dip number')
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
a=panel([.616,.146,.337,.205])
q=b[(b['filter']=='g') & b.mjd_barycentric.between(57567,57569)]
for i,row in enumerate(q.itertuples()):
    x=(row.mjd_barycentric-q.mjd_barycentric.iloc[0])*24
    a.errorbar(x,row.level,row.error,fmt='s',ms=7.5,mfc='white' if i==1 else blue,
               color=blue,mew=1.6,lw=1.5,capsize=3)
    a.annotate(f'{row.level:.1%}',(x,row.level),xytext=[(7,12),(-9,-3),(-8,10)][i],
               textcoords='offset points',ha='left' if not i else 'right',color=blue,weight='bold',fontsize=10.4)
a.set(xlim=(-1.6,28.5),xticks=[0,6,12,18,24],ylim=(.80,1.048),yticks=[.8,.9,1],xlabel='Hours since the first exposure')
a.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
mark(.04,.04,'The close neighbor stayed within 2% of its median during all seven dips. Open symbols mark flagged readings.',fontsize=10.6,color=sub)
export('dimming.webp')
