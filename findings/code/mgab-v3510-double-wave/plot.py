"""Rebuild the profile comparison from reduced per-visit measurements."""
from check import get,fit,root
import numpy as np
import matplotlib.pyplot as plt
from io import BytesIO
from PIL import Image
P=101.71378746
fig,axs=plt.subplots(3,1,figsize=(9,7.2),sharex=True,layout='constrained')
for a,tag,col,label in zip(axs,['zr','s71','s72'],['#952e25','#006177','#006177'],['ZTF r   /   1,170 visits','TESS 71','TESS 72']):
    t,y=get(tag)
    if tag=='zr':y=y-np.median(y)
    ph=((t-3000)*1440/P)%1
    xx=(np.arange(32)+.5)/32
    bins=[y[(ph*32).astype(int)==k] for k in range(32)]
    m=np.array([np.mean(b) for b in bins])
    for ctr in [.18,.68]:
        a.axvspan(ctr-.07,ctr+.07,color='#d6a83c',alpha=.14)
    a.plot(xx,-m,'o-',color=col,lw=1.8,ms=4)
    a.axvline(.5,ls=':',color='#777777',lw=1)
    a.spines[['top','right']].set_visible(False)
    a.set_ylabel('Median minus r (mag)' if tag=='zr' else 'Flux (scatter units)')
    a.set_title(label,loc='left',fontsize=11,color=col,fontweight='bold')
    a.set_xlim(0,1)
axs[2].set_xlabel('Phase at 101.713787 min    /    zero at BJD TDB 2460000')
fig.suptitle('MGAB-V3510     |     Two unequal fades per cycle',fontsize=16,weight='bold',x=.09,ha='left')
out=BytesIO()
fig.savefig(out,format='png',dpi=132)
Image.open(out).convert('RGB').save('mgab.webp',quality=89)
