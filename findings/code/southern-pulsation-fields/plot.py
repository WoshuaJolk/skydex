"""Display the aperture checks. Run check.py first."""
import numpy as np
from check import periods
import matplotlib.pyplot as plt
from io import BytesIO
from PIL import Image
data=np.loadtxt('recoveries.csv',delimiter=',',skiprows=1)
fig,axes=plt.subplots(3,1,figsize=(9.6,7.2),gridspec_kw={'height_ratios':[4,3,2]},layout='constrained')
for ax,tic in zip(axes,[15371183,147520920,238567713]):
    sub=data[data[:,0]==tic]
    xs=np.unique(sub[:,1])
    ys=sorted(periods[tic])
    for j,p in enumerate(ys):
        for k,s in enumerate(xs):
            a=sub[(sub[:,1]==s)&(sub[:,2]==p)][0]
            n=np.sum(np.isfinite(a[3:5]))
            col=['#eff1f4','#f2d4a1','#176876'][n]
            ax.add_patch(plt.Rectangle((k-.475,j-.43),.95,.86,facecolor=col))
            if n==1:
                ax.text(k,j,'small' if np.isfinite(a[3]) else 'large',ha='center',va='center',color='#71431e',fontsize=10)
            if n==2:
                ax.text(k,j,'both',ha='center',va='center',color='white',fontsize=10)
    ax.set_yticks(range(len(ys)),[f'{a:.2f} min' for a in ys])
    ax.set_xticks(range(len(xs)),[f'S{int(s)}' for s in xs])
    ax.set(xlim=(-.5,len(xs)-.5),ylim=(len(ys)-.5,-.5))
    ax.set_title('TIC '+str(tic),loc='left',weight='bold',fontsize=12,pad=5)
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
fig.suptitle('Which periods return in each TESS sector?',x=.01,ha='left',fontsize=16,weight='bold')
out=BytesIO()
fig.savefig(out,format='png',dpi=125)
Image.open(out).convert('RGB').save('fields.webp',quality=90)
