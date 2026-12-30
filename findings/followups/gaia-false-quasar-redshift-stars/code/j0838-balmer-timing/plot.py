"""Draw the folded light curve and two Balmer profiles."""
from check import root,profile,centers,c
import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d
from PIL import Image
from io import BytesIO
from pathlib import Path
p=126.6293746
def lag(t):
    return ((t-3042.556358)*1440+p/2)%p-p/2
fig=plt.figure(figsize=(10.5,6.1),layout='constrained')
gs=fig.add_gridspec(2,2)
ax=fig.add_subplot(gs[0,:])
colors=['#12668b','#c34b22']
T,Y=np.vstack([np.loadtxt(root/f'5302_s{s}.csv',delimiter=',',skiprows=1) for s in (62,63,64,89,90)]).T
x=lag(T)
bins=np.arange(-60,61,2)
means=[np.mean(Y[abs(x-b)<1]) for b in bins]
ax.plot(bins,means,'o-',ms=4,color='#273c4a',lw=1.5)
ax.axvspan(-4.17,4.17,color='#7c8e9c',alpha=.17)
for v,col,label in zip([32.49,-16.72],colors,['6 Mar','7 Mar']):
    ax.axvspan(v-7.5,v+7.5,color=col,alpha=.14)
    ax.text(v,-.47,label,ha='center',color=col,fontweight='bold')
ax.set(xlim=(-61,61),xlabel='Minutes from predicted minimum',ylabel='TESS residual\n(sector scatter units)')
ax.set_title('J0838-5943    /    126.629 min in TESS and two SDSS exposures in March 2024',loc='left',weight='bold')
for j,line in enumerate(['Hb','Ha']):
    a=fig.add_subplot(gs[1,j])
    for mjd,col,label in zip([60375,60376],colors,['6 Mar    phase 0.257','7 Mar    phase 0.868']):
        w,y,v,ok,*_=profile(mjd,line)
        z=(w/centers[line]-1)*c
        a.plot(z,gaussian_filter1d(np.where(ok,y,0),1)/np.maximum(gaussian_filter1d(ok*1.,1),.001),color=col,lw=2,label=label)
    a.axvline(0,color='#7c8e9c',ls=':',lw=1.2)
    a.set(xlim=(-1600,1600),ylim=(-3,15),xlabel='Velocity from rest wavelength (km/s)')
    a.set_title(['H$\\beta$    /    stronger wing switches sides','H$\\alpha$    /    red excess weakens'][j],loc='left',fontsize=11)
    if j==0:a.set_ylabel('Flux density above continuum')
    a.legend(frameon=False,loc='upper right',fontsize=8)
for a in fig.axes:
    a.spines[['top','right']].set_visible(False)
    a.tick_params(labelsize=9)
out=BytesIO()
fig.savefig(out,format='png',dpi=125)
img=Image.open(out).convert('RGB')
img.save('profiles.webp',quality=90)
