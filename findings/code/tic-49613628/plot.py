"""Plot pixel positions relative to TIC 49613628 and the independent time series."""
from check import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from io import BytesIO
from PIL import Image
a=np.loadtxt(base/'maps.csv',delimiter=',',skiprows=1)
fig,ax=plt.subplots(figsize=(11,6.25))
fig.subplots_adjust(left=.16,right=.97,top=.80,bottom=.165)
fig.text(.045,.925,'TIC 49613628    /    Which cycles come from the same star?',fontsize=19,weight='bold',color='#18364b')
fig.text(.045,.864,'Seven TESS sectors. Dots show fitted centres of varying light. Diamonds mark the median of the stronger fits.',fontsize=11)
for x,c,lab in [(0,'#006676','TIC 49613628'),(12.38,'#aa4718','TIC 49613627')]:
    ax.axvline(x,color=c,ls='--',lw=1.3)
    ax.text(x+.3,4.51,lab,color=c,fontsize=11)
for k,p in enumerate(sorted(np.unique(a[:,1]),reverse=True)):
    v=np.array([locate(a[(a[:,1]==p)&(a[:,0]==s)]) for s in sectors])
    z=v[:,2]>.8
    col='#006676' if k>0 else '#aa4718'
    ax.scatter(v[z,0],k+np.linspace(-.15,.15,7)[z],c=col,s=48,alpha=.52,edgecolor='none')
    ax.scatter(v[~z,0],k+np.linspace(-.15,.15,7)[~z],c='#787878',marker='x',s=46)
    ax.scatter(np.median(v[z,0]),k,c=col,edgecolor='white',marker='D',s=94)
ax.set_yticks(np.arange(5),[f'{p/60:.2f} h' for p in sorted(np.unique(a[:,1]),reverse=True)])
ax.set_xlim(-8,20)
ax.set_ylim(-.53,4.9)
ax.tick_params(length=0,labelsize=11,pad=7)
ax.set_xlabel('Eastward offset from TIC 49613628 (arcseconds)',labelpad=8,fontsize=12)
ax.grid(axis='y',color='#dadfe1',linewidth=.6)
ax.set_axisbelow(True)
for side in ax.spines.values():side.set_visible(False)
fig.text(.05,.033,'The grey cross marks a poor fit in sector 110. The dashed lines show the two catalogue positions along this axis.',fontsize=10)
b=BytesIO()
fig.savefig(b,format='png',dpi=120)
out=base.parents[1]/'assets'/base.name
out.mkdir(exist_ok=True,parents=True)
Image.open(b).convert('RGB').save(out/'offsets.webp',quality=88)
