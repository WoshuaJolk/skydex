import sys
sys.dont_write_bytecode=True
from claims import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from PIL import Image
teal,orange,navy='#007974','#bf471a','#17304b'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':navy,'axes.titlecolor':navy,'axes.titleweight':'bold','axes.grid':True,'grid.alpha':.18,'axes.axisbelow':True})
def save(fig,name):
    fig.savefig(root/(name+'.png'),dpi=135)
    Image.open(root/(name+'.png')).convert('RGB').save(root/(name+'.webp'),quality=90)
    plt.close(fig)
r,(phase,S)=solve(load())
x,y,m,e=np.array(r['points']).T
fig,(a,b)=plt.subplots(2,1,figsize=(10,5.8),sharex=True,height_ratios=[2.6,1],layout='constrained')
a.set_title('TIC 309149950.01   /   Joint transit fit',loc='left')
a.errorbar(x,y,e,fmt='.',color=teal,label='6 min bins',lw=1)
a.plot(x,m,color=orange,lw=2.5,label='All events')
a.set_ylabel('Relative flux (ppm)')
a.legend(loc='lower left',frameon=False)
b.axhline(0,color=orange)
b.errorbar(x,y-m,e,fmt='.',color=teal,lw=1)
b.set(xlabel='Hours from mid-transit',ylabel='Residual (ppm)',xlim=(-4.55,4.55))
save(fig,'transit')
fig,(a,b)=plt.subplots(2,1,figsize=(10,6.2),layout='constrained')
a.set_title('TIC 309149950.01   /   Fixed-ephemeris depths',loc='left')
c=r['checks']
for xx,ss,color,label in [(0,E['hunt'],teal,'Hunt'),(9,E['unseen'],navy,'TESSCut')]:
    for j,s in enumerate(ss):
        v=c[str(s)]
        if v:a.errorbar(xx+j,v['ppm'],v['err'],fmt='o',color=color,label=label if j==0 else None,capsize=3)
a.errorbar(17.25,1700,313,fmt='D',color=orange,label='S95 without anomaly',capsize=3)
a.text(13,1250,'Gap',ha='center',fontsize=9)
a.set_xticks(range(18),E['hunt']+E['unseen'])
a.set(xlabel='TESS sector',ylabel='Depth (ppm)',ylim=(300,3000))
a.legend(ncol=3,frameon=False,loc='upper left')
g=(phase>1.5*d/P)&(phase<1-1.5*d/P)
b.plot(phase[g],S[g],lw=1,color=teal)
b.axvline(.5,color=navy,ls='--',lw=1)
b.scatter(.5,-113/86,color=navy,zorder=5,label='Exact half phase')
b.scatter(.424,2.5,color=orange,zorder=5,label='Peak before trials')
b.legend(ncol=2,loc='upper right',frameon=False)
b.set(xlim=(0,1),ylim=(-6,4.6),xlabel='Orbital phase',ylabel='Hunt box S/N')
save(fig,'checks')
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,5.4),layout='constrained')
fig.suptitle('TIC 309149950.01   /   Difference-image localization',fontweight='bold',color=navy)
for ax,lim in [(a,32),(b,8)]:
    ax.set(aspect='equal',xlim=(lim,-lim),ylim=(-lim,lim),xlabel='East (arcsec)',ylabel='North (arcsec)')
    ax.scatter(0,0,marker='*',s=170,color=navy,zorder=5,label='Target')
x,y,_=field()[1:].T
j=np.hypot(x,y)<=30
a.scatter(x[j],y[j],color='#8a99ac',s=30,label='Other Gaia sources')
_,x,y,_,_=np.array(neighbors()).T
a.scatter(x,y,facecolors='white',edgecolors=orange,lw=2,s=75,label='Capable neighbors')
a.add_patch(plt.Circle((0,0),30,fill=False,ls=':',color=navy))
for key,label,color in [('location','All events',orange),('sensitivity','Without S95 anomaly',teal)]:
    q=E[key]
    b.add_patch(Ellipse(q['dip_EN'],*np.multiply(q['err'],2),ec=color,fc=color,alpha=.2))
    b.scatter(*q['dip_EN'],color=color,marker='x',s=80,lw=2,label=label)
a.set_title('30″ field')
b.set_title('Centroids and 1σ axes')
for ax in (a,b):ax.legend(loc='upper center',bbox_to_anchor=(.5,-.16),fontsize=10,frameon=False,ncol=2)
save(fig,'field')
