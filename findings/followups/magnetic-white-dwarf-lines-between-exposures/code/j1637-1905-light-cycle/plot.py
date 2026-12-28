"""Plot in the same phase system, with each observation used once."""
from verify import ROOT, bands, spec, joint
import io
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
f, phase, amp=joint([bands[b] for b in ('G','zg','zr')],1440/213.39314)
def fold(t):
    return (t*f-phase[1]+.25)%1-.25
plt.rcParams.update({'font.size':11,'axes.spines.right':False,'axes.spines.top':False,
                     'axes.edgecolor':'#b1bdc5','text.color':'#15374d','axes.labelcolor':'#15374d',
                     'xtick.color':'#405867','ytick.color':'#405867'})
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5))
fig.subplots_adjust(left=.087,right=.97,top=.74,bottom=.224,wspace=.3)
fig.text(.035,.905,'J1637+1905    /    A 213.39-minute cycle in visible light',weight='bold',size=18)
fig.text(.035,.83,'Five earlier spectra fall near opposite phases if the light cycle stayed steady.',size=12)
edges=np.linspace(-.25,.75,17)
ph=np.linspace(-.25,.75,350)
for idx,(lab,band,col) in enumerate([('Gaia G','G','#30508c'),('ZTF g','zg','#008474'),('ZTF r','zr','#af5427')]):
    d=bands[band]
    a.plot(ph,amp[idx]*500*np.cos(2*np.pi*(ph+phase[1]-phase[idx])),lw=1.6,c=col,label=lab)
    for lo,hi in zip(edges,edges[1:]):
        q=fold(d['t'])
        pick=(q>=lo)&(q<hi)
        y=d['bright'][pick]*1000
        if len(y)<2:continue
        w=d['err'][pick]**-2
        m=np.average(y,weights=w)
        err=np.sqrt(np.sum(w**2*(y-m)**2))/np.sum(w)
        a.errorbar(np.average(q[pick],weights=w),m,yerr=err,marker='o',color=col,ms=4,lw=1.1,capsize=2)
a.set(ylabel='Relative brightness (mmag)',ylim=(-60,69))
a.legend(frameon=False,ncol=3,loc='upper center',fontsize=10,handlelength=1.4)
for night,sl,col in [('First night',slice(0,3),'#783891'),('Second night',slice(3,5),'#c46519')]:
    d=spec[sl]
    b.errorbar(fold(d['t']),d['change']*100,xerr=.055,yerr=d['change_error']*100,fmt='o',color=col,capsize=3,label=night)
b.set(ylabel='Change in line pattern (%)',ylim=(-23,31))
b.legend(loc='upper center',ncol=2,frameon=False,fontsize=10)
for ax in (a,b):
    ax.axhline(0,color='#cfd9df',zorder=-2)
    for v in (0,.5):ax.axvline(v,color='#7a929c',ls='--',zorder=-2,lw=1.2)
    ax.set(xticks=[-.25,0,.25,.5,.75],xlim=(-.26,.76),xlabel='Phase from ZTF g maximum')
fig.text(.036,.054,'Left: weighted phase bins and sinusoidal fits.   Right: SDSS measurements from Wasserbaech. Horizontal bars show typical phase uncertainty.',fontsize=9.3)
buf=io.BytesIO()
fig.savefig(buf,format='png',dpi=155)
out=ROOT.parents[1]/'assets'/ROOT.name/'j1637.webp'
out.parent.mkdir(exist_ok=True,parents=True)
Image.open(buf).convert('RGB').save(out,quality=90)
print(out.name,out.stat().st_size)

