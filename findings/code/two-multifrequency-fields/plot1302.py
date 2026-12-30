"""Run alongside verify1302.py to regenerate the three-panel comparison."""
from verify1302 import *
from astropy.timeseries import LombScargle
from matplotlib import pyplot as plt
from io import BytesIO
from PIL import Image
import sys
blue,red,ink='#03778c','#bc4928','#172d46'
plt.rcParams.update({'font.size':11,'axes.spines.right':False,'axes.spines.top':False,'axes.edgecolor':'#a9bac6','axes.labelcolor':ink,'text.color':ink,'xtick.color':ink,'ytick.color':ink})
fig=plt.figure(figsize=(11.4,6.2))
fig.text(.078,.918,'Two cycles in TESS light from TIC 310631509',fontsize=19,weight='bold')
gs=fig.add_gridspec(2,2,left=.08,right=.958,bottom=.13,top=.792,hspace=.63,wspace=.37)
ax=fig.add_subplot(gs[0,:])
for i,part in enumerate(['early','late']):
    s,t,y,w=np.loadtxt(D/('tess_'+part+'.csv'),skiprows=1,delimiter=',',unpack=True)
    keep=s!=25
    for k in np.unique(s):
        y[s==k]/=np.std(y[s==k])
        w[s==k]/=np.mean(w[s==k])
    ls=LombScargle(t[keep],y[keep],1/np.sqrt(w[keep]))
    f=np.linspace(62,71,3001)
    p=ls.power(f,method='fast',assume_regular_frequency=True)
    ax.plot(f,p,color=[blue,red][i],label=['2022','2024'][i],lw=1.25)
for f in trial:
    ax.axvline(f,c=ink,ls=':',lw=.8)
    ax.text(f+.10,.023,'%.2f min'%(1440/f),weight='bold')
ax.set(xlim=(62,71),ylim=(0,.028),xlabel='Frequency (cycles per day)',ylabel='Periodogram power')
ax.legend(loc='upper center',frameon=False,ncol=2)
ax=fig.add_subplot(gs[1,0])
ax.set_title('Change in peak timing, 2022 to 2024',loc='left',fontsize=12,weight='bold')
for k in range(2):
    for j,b in enumerate(['TESS','ZTF']):
        means=[]
        for year in ['2022','2024']:
            sub=[r for r in rows('delays') if r['year']==year and r['mode']==str(k+1) and
                 (r['band'].startswith('TESS') if b=='TESS' else r['band'] in ('g','r'))]
            dt,e=cols(sub,'delay err')
            means.append((np.average(dt,weights=e**-2),np.sum(e**-2)**-.5))
        a,c=means
        ax.errorbar(c[0]-a[0],1-k+.12-.24*j,xerr=np.hypot(c[1],a[1]),fmt=['o','s'][j],capsize=3,color=[blue,red][j],label=b if k==0 else None)
ax.set(xlim=(0,330),ylim=(-.42,1.4),yticks=[0,1],yticklabels=['22.54 min','20.87 min'],xlabel='Shift relative to fixed periods (s)')
ax.legend(loc='center left',frameon=False)
ax=fig.add_subplot(gs[1,1])
ax.set_title('Far-ultraviolet light',loc='left',fontsize=12,weight='bold')
for j,r in enumerate([x for x in rows('visits') if x['fuv']]):
    ax.errorbar(float(r['fuv']),3-j,xerr=float(r['fuv_err']),fmt='o',capsize=3,c=ink)
for j,v in enumerate([20.133,18.904]):
    ax.scatter(v,1-j,color=[red,blue][j],marker='D',s=32)
ax.set(ylim=(-.48,3.45),xlim=(18.52,20.42),yticks=[0,1,2,3],yticklabels=['Star + hot WD','Single star','GALEX 2007','GALEX 2006'],xlabel='AB magnitude (brighter to the left)')
buf=BytesIO()
fig.savefig(buf,dpi=150,format='png')
Image.open(buf).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else 'timing.webp',quality=88)

