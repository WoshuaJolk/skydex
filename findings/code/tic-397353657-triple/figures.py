import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,pandas as pd
from PIL import Image
from io import BytesIO
from pathlib import Path
blue,red,ink='#006c89','#c45221','#192b43'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#abb6c3','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.titleweight':'bold','axes.titlelocation':'left','axes.titlepad':10})
def start(title,cols=1):
 global fig,ax
 fig,ax=plt.subplots(2,cols,figsize=(10,6.7),layout='constrained')
 fig.suptitle(title,fontsize=17,fontweight='bold')
 for a in ax.flat:a.grid(axis='y',color='#e5ebef');a.set_axisbelow(True)
def save(name):
 b=BytesIO();fig.savefig(b,format='png',dpi=145)
 im=Image.open(b).convert('RGB')
 for q in (92,84,75,65):
  im.save(name+'.webp',quality=q)
  if Path(name+'.webp').stat().st_size<150000:break
 plt.close(fig)
start('TIC 397353657   /   The eclipse clock')
a,b=ax
t=pd.read_csv('events.csv');r=pd.read_csv('forecast.csv')
a.errorbar(t.btjd,t.oc,t.err,fmt='.',color=ink,alpha=.6,label='TESS')
for i,c in enumerate([blue,red]):
 k='mode'+str(i)
 a.scatter(t.btjd,t[k],s=18,color=c,label='Mode '+str(i),marker='x' if i else '+',zorder=4)
 b.plot(r.linear,(r[k]-r.linear)*1440,color=c,lw=2.5,label='Mode '+str(i))
a.set(title='Observed and fitted minima, including Sector 1751',ylabel='O − C (min)',xlabel='BTJD',xlim=(2350,4200),ylim=(-28,12))
a.annotate('Sector 1751',xy=(4061,-23),xytext=(3610,-19),arrowprops=dict(arrowstyle='->',color=ink))
b.axhline(0,color=ink,ls='--',label='Linear');b.set(title='Primary eclipses in 2027–2029 relative to a linear fit',xlabel='BTJD   (BJD TDB − 2,457,000)',ylabel='Time difference (min)',ylim=(-35,50))
for a in ax:a.legend(ncol=3,frameon=False,loc='lower left' if a is ax[0] else 'upper left')
save('clock')
start('TIC 397353657   /   Sector 1751 and the velocity test')
a,b=ax
l=pd.read_csv('late.csv');x=(l.TIME-4061.291567172494)*1440
for col,c in zip(['SAP_FLUX','PDCSAP_FLUX'],[blue,red]):
 u=l[col];a.plot(x,100*(u/u.median()-1),'.-',ms=4,lw=1,color=c,label=col.split('_')[0])
a.set(title='Sector 1751   ·   130 unflagged samples',xlabel='Minutes from BTJD 4061.291567',ylabel='Relative flux (%)')
a.legend(frameon=False,loc='lower left')
r=pd.read_csv('velocities.csv').sort_values('btjd')
b.errorbar(r.btjd,r.radial_velocity,r.radial_velocity_error,fmt='.',color=ink,label='Gaia RVS',capsize=2)
for i,c in enumerate([blue,red]):b.scatter(r.btjd,r['C'+str(i)],color=c,s=32,marker='x',label='C, mode '+str(i))
b.set(title='Velocity of the bright star at each visit   ·   fitted offset only',xlabel='BTJD',ylabel='Velocity (km/s)',ylim=(-10,24))
b.legend(frameon=False,ncol=3,loc='upper left')
save('evidence')
start('TIC 397353657   /   Sampling by node',2)
for i,c in enumerate([blue,red]):
 t=pd.read_csv('draws%d.csv'%i)
 a,b=ax[:,i]
 a.scatter(t.M_A,t.beta_G,s=6,color=c,alpha=.35)
 a.set(title='Mode %d   ·   mass and light'%i,xlabel='Mass A (solar masses)',ylabel='G light fraction of C',ylim=(min(.51,t.beta_G.min()-.03),1.03),xlim=(.1,max(1,t.M_A.max()+.04)))
 b.hist(t.P_out,bins=24,color=c,alpha=.9)
 b.set(title='Retained sample   ·   mode %d'%i,xlabel='Outer period (days)',ylabel='Draws')
save('chain')

