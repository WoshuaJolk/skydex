"""Recreate the figure from the input data."""
from check import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
f,zero,p,y=lightcurve()
z,_=phases(f,zero)
ink='#16324a'
teal='#006c73'
red='#b44421'
plt.rcParams.update({'font.size':12,'text.color':ink,'axes.labelcolor':ink,
                     'axes.spines.top':False,'axes.spines.right':False})
fig,(a,b)=plt.subplots(2,1,figsize=(8.7,7.9))
fig.subplots_adjust(left=.13,right=.96,bottom=.10,top=.92,hspace=.57)
a.set_title('One night samples only one side of the orbit',loc='left',weight='bold',pad=12)
a.scatter(p,y,s=6,c=teal,alpha=.34,edgecolors='none')
for i,(phase,d) in enumerate(zip(z,duration)):
    half=f*d/172800
    a.axvspan(phase-half,phase+half,color=red,alpha=.22,lw=0)
    a.text(phase,.14,str(i+1),color=red,ha='center',weight='bold')
a.text(.47,-.116,'ZTF r   /   1,427 points',color=teal)
a.text(.47,-.068,'LAMOST exposures 1–3',color=red,bbox=dict(facecolor='white',alpha=.94,edgecolor='none',pad=2))
a.set(xlim=(0,1),ylim=(.163,-.144),ylabel='Relative magnitude',xlabel='Phase of the 8.22-hour cycle')
g=np.linspace(-680,140,1000)
b.set_title('How fast could the pair move through the Galaxy?',loc='left',weight='bold',pad=12)
s=col('parallax_error')
b.fill_between(g,speed(1/(par+s),g),speed(1/(par-s),g),color='#d7e9e9')
b.plot(g,speed(dist,g),color=teal,lw=2.6)
b.scatter(optimum,speed(dist,optimum),color=red,zorder=5)
b.annotate('Minimum at 4.31 kpc\n312.5 km/s',xy=(optimum,312.5),xytext=(-195,438),
           arrowprops={'arrowstyle':'->','color':red},color=red,ha='center',weight='bold')
b.text(-652,268,'Band from parallax ±1σ',color=teal,fontsize=10.5)
b.set(xlim=(-680,140),ylim=(245,620),ylabel='Galactocentric speed (km/s)',xlabel='Assumed systemic radial velocity (km/s)')
for ax in [a,b]:
    ax.grid(axis='y',lw=.5,color='#dce3e5')
    ax.set_axisbelow(True)
fig.savefig(HERE.parents[1]/'assets'/HERE.name/'motion.webp',dpi=163,pil_kwargs={'quality':88})

