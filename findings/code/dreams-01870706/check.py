from pathlib import Path
import io,sys
from PIL import Image
import numpy as np,csv
from scipy.optimize import brentq,minimize_scalar
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from astropy.coordinates import SkyCoord
p=Path(__file__).resolve().parent
ref=233.67296241135412
fig,axes=plt.subplots(2,2,figsize=(10.8,6.6),sharex=True)
fig.subplots_adjust(hspace=.37,wspace=.27,left=.097,right=.97,top=.82,bottom=.15)
fig.text(.045,.934,'DREAMS 01870706   /   one 369.75 s signal, two extraction positions',size=17,weight='bold',color='#122c41')
fig.text(.045,.877,'D02.S23.0104     |     0.46 arcsec separation     |     common period, time origin and vertical scale within each band',size=11)
fits={}
flux={(row['sid'],row['band']):float(row['Fbase']) for row in csv.DictReader((p/'baseline.csv').open())}
for i,b in enumerate('rz'):
 for j,k in enumerate(['1217','11257']):
    t,m,y,e,*_=np.loadtxt(p/f'{k}_{b}.csv',skiprows=1,delimiter=',').T
    def A(ph):return np.column_stack([np.ones(len(ph)),np.cos(ph*2*np.pi),np.sin(ph*2*np.pi)])
    def fit(f):
        x=A(t*f)/e[:,None]
        co=np.linalg.lstsq(x,y/e,rcond=None)[0]
        return np.sum((y/e-x@co)**2),co
    best=minimize_scalar(lambda off:fit(ref+off)[0],bounds=(-.002,.002),method='bounded',options={'xatol':1e-12})
    f=ref+best.x
    low,high=[brentq(lambda a:fit(a)[0]-best.fun-1,f,f+h) for h in [-.002,.002]]
    _,co=fit(ref)
    amp=np.linalg.norm(co[1:]);peak=np.arctan2(co[2],co[1])/(2*np.pi)%1
    mean=flux[k,b]+co[0]
    print('apparent peak-to-peak mag',round(2.5*np.log10((mean+amp)/(mean-amp)),5))
    fits[k,b]=(amp,peak)
    print(k,b,len(t),'local period (s)',round(86400/f,7),'formal conditional half width (ms)',round(43200000*(1/low-1/high),3),'semi',round(amp,2),'phase',round(peak,5))
    ax=axes[i,j];ph=(t*ref)%1;z=np.linspace(0,1,501)
    ax.axhline(0,color='#b6c6ce',lw=.7)
    ax.scatter(ph,y-co[0],s=9,color=['#b3381b','#136a94'][i],alpha=.43 if i==0 else .2,lw=0)
    ax.plot(z,A(z)@co-co[0],color='#142838',lw=2)
    ax.set_title(f'{k}     /     {b} band     /     semi-amplitude {amp:.0f} counts',loc='left',fontsize=12)
    ax.spines[['top','right']].set_visible(False)
    ax.set(xlim=(0,1),ylabel='Change (counts)')
    if i==1:ax.set_xlabel('Phase')
 lim=max(abs(v) for ax in axes[i] for v in ax.get_ylim())
 for ax in axes[i]:ax.set_ylim(-lim,lim)
 a,x=fits['1217',b];c,u=fits['11257',b]
 print('ratio',round(c/a,4),'phase offset',round(u-x,5))
fig.text(.055,.03,'Folded at 233.6729624 cycles/day. The two extractions reuse the same images. Curves are weighted sinusoidal fits.',size=10)
buf=io.BytesIO()
fig.savefig(buf,format='png',dpi=142)
Image.open(buf).convert('RGB').save(Path(sys.argv[1]) if len(sys.argv)>1 else p/'preview.webp',quality=88,method=5)
centres=SkyCoord([268.60094012,268.60091553],[-29.28007442,-29.28008738],unit='deg')
for row in csv.DictReader((p/'1217_match_audit.tsv').open(),delimiter='\t'):
    pos=SkyCoord(float(row['ra']),float(row['dec']),unit='deg')
    print(row['catalog'],row['source_id'],'global and tile separation (arcsec)',centres.separation(pos).arcsec.round(4))
