from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parent
read=lambda n:pd.read_csv(R/(n+'.csv'))
e,g,r=map(read,['events','forecast','velocities'])
blue,red,ink='#006986','#bb491f','#132f48'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#acc1cb','text.color':ink,'axes.labelcolor':ink,'axes.titleweight':'bold','axes.titlepad':12,'axes.axisbelow':True,'legend.frameon':False})
def panels(title):
    fig,axs=plt.subplots(1,2,figsize=(10.5,4.4),layout='constrained')
    fig.suptitle('TIC 362104293    /    '+title,fontsize=15,fontweight='bold')
    for a in axs:a.grid(axis='y',color='#e4eaee')
    return axs
def save(name):
    plt.savefig(R/(name+'.webp'),dpi=126,pil_kwargs={'quality':91})
    plt.close()
a,b=panels('The eclipse clocks diverge')
for k,col,label in [(0,blue,'Primary'),(1,red,'Secondary')]:
    x=e[e.secondary==k]
    a.errorbar(x.t_mid_btjd,x.linear_oc_min,yerr=x.t_err_d*1440,fmt='o',color=col,ms=4,label=label)
    a.scatter(x.t_mid_btjd,x.linear_oc_min-x.long_res_min,marker='_',color=ink,s=65,zorder=5)
    y=g[g.secondary==k]
    b.plot(y.long,y.long_oc_min,color=col,lw=2,label=label+' · long')
a.scatter([],[],marker='_',color=ink,label='Long fit')
a.set(title='50 measured minima',xlabel='BTJD',ylabel='Offset from linear clock (min)',ylim=(-17,22))
a.legend(ncol=3,fontsize=9,loc='upper center')
b.axhline(0,color=ink,lw=1,label='Linear ephemeris')
b.set(title='2027–2029 predictions',xlabel='BTJD',ylabel='Offset from linear clock (min)',ylim=(-66,18))
b.legend(ncol=3,fontsize=9,loc='upper center')
save('clock')
a,b=panels('Changing depths and an independent velocity test')
for k,col,label in [(0,blue,'Primary'),(1,red,'Secondary')]:
    x=e[e.secondary==k]
    a.errorbar(x.t_mid_btjd,x.depth*100,yerr=x.depth_err*100,fmt='o',color=col,ms=4,label=label)
    a.plot(x.t_mid_btjd,x.long_depth*100,color=ink,lw=1.3)
a.set(title='Depth and fitted geometry proxy',xlabel='BTJD',ylabel='Eclipse depth (%)',ylim=(2.35,4.45))
a.legend(ncol=2)
b.plot([-36,23],[-36,23],color=red,lw=1.5,label='Equal velocities')
b.errorbar(r.A,r.radial_velocity,yerr=r.radial_velocity_error,fmt='o',ms=4,color=blue,label='31 withheld visits')
b.set(title='Star A with one velocity offset',xlabel='Predicted velocity (km/s)',ylabel='Gaia RVS velocity (km/s)')
b.legend(loc='upper left')
save('evidence')
a,b=panels('Two starts in the prograde solution')
for i,col,label in [(0,blue,'Lower period start'),(1,red,'Higher period start')]:
    x=read('draws'+str(i))
    a.hist(x.P_out,bins=np.arange(4200,7100,80),histtype='step',color=col,lw=1.8,label=label)
    b.scatter(x.P_out,x.beta_G*100,s=7,color=col,alpha=.35,edgecolors='none')
a.set(title='Retained sample by ensemble',xlabel='Outer period (days)',ylabel='Draws per 80 days')
a.legend(loc='upper left',fontsize=9)
b.set(title='Light fraction trades off with period',xlabel='Outer period (days)',ylabel='Third light in Gaia G (%)')
save('chain')
