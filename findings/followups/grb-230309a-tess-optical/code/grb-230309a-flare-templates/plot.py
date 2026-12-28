"""Render the aperture on Legacy Surveys DR10 data and compare flare fits."""
from replay import audit, CAPS, CONV
from astropy.io import fits
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
from pathlib import Path
import sys

raw, out = map(Path, sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
g,r,_,z = fits.getdata(raw/'alt1.raw')
rgb = np.stack((z*.55,r,g*1.36),axis=-1)
intensity = np.maximum(.00001, rgb.mean(-1,keepdims=True))
rgb = rgb * np.arcsinh(45*intensity) / intensity / 4.2
rgb = (.032+rgb/np.maximum(1,rgb.max(-1,keepdims=True))).clip(0,1)
fig = plt.figure(figsize=(7,7),dpi=120)
ax = fig.add_axes([0,0,1,1])
ax.imshow(rgb,origin='lower',extent=(-30.13,30.13,-30.13,30.13),interpolation='bicubic')
ax.add_patch(plt.Circle((0,0),6,color='#ffcd73',fill=False,lw=1.5))
ax.plot([-27,-17],[-27,-27],lw=2,color='white')
ax.text(-22,-26,'10″',color='white',size=12,ha='center')
ax.set_axis_off()
fig.savefig(out/'aperture.webp',pil_kwargs={'quality':86})
plt.close(fig)

tim, scores, model, summary = audit()
bg, text, muted, gold, blue = '#0b1623','#f6f9fc','#b6c8d9','#ffbf61','#58dcea'
plt.rcParams.update({'text.color':text,'xtick.color':muted,'ytick.color':muted,
                     'axes.facecolor':bg,'axes.edgecolor':'#4e6578','axes.labelcolor':muted,
                     'figure.facecolor':bg,'font.size':12,'axes.spines.top':False,'axes.spines.right':False})
fig,(ax,bx) = plt.subplots(1,2,figsize=(11,5.6),dpi=130)
fig.subplots_adjust(wspace=.32,bottom=.17,top=.73,left=.087,right=.965)
fig.text(.044,.898,'GRB 230309A   /   Could the optical signal be a flare?',weight='bold',size=19)
for a,title in [(ax,'The first seven exposures'),(bx,'Effect of a fainter host star')]:
    a.set_title(title,loc='left',pad=15,color=text,size=14)
    a.grid(axis='y',alpha=.15)
x = tim[:,0]
for j,color,label in [(0,blue,'Free amplitude'),(2,gold,'20 μJy limit')]:
    ax.plot(x,model[scores[:,j].argmin(),j]*CONV,color=color,label=label,lw=2.5,marker='o',ms=4)
ax.errorbar(x,tim[:,1]*CONV,np.sqrt(np.diag(tim[:,2:]))*CONV,fmt='.',color=text,label='TESS',capsize=3,zorder=4)
ax.set(xlabel='200 s frame relative to burst frame',ylabel='Excess flux density (μJy)',xticks=[-2,0,2,4,6])
ax.legend(frameon=False,fontsize=10.5)
caps = CAPS[1:]
bx.plot(caps,summary.best.iloc[1:],color=gold,lw=2,marker='o')
bx.axhline(30,color=muted,ls='--',lw=1)
bx.axhline(summary.best.iloc[0],color=blue,ls=':',lw=2)
bx.text(200,31.5,'Score 30',ha='right',color=muted,size=11)
bx.text(200,4.2,'Free amplitude',ha='right',color=blue,size=11)
bx.set(xlabel='Quiescent TESS flux limit (μJy)',ylabel='Best residual score   ·   lower is better',ylim=(0,50),xticks=[10,40,90,120,160,200])
fig.savefig(out/'fits.webp',pil_kwargs={'quality':92})
