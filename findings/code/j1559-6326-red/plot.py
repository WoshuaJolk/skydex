"""Run with Python from any directory. The resulting preview is saved next to this script."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
import io,check
D=Path(__file__).resolve().parent
ink='#142c44';blue='#17669e';green='#007f71';red='#bd4928';purple='#714a93'
plt.rcParams.update({'font.size':10.5,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#9db2be','axes.labelcolor':ink,'text.color':ink,'xtick.color':ink,'ytick.color':ink,'legend.frameon':False})
fig,ax=plt.subplots(2,2,figsize=(12,7.7))
fig.subplots_adjust(left=.085,right=.97,top=.82,bottom=.10,wspace=.24,hspace=.53)
a,b,c,d=ax.flat
def title(head,lead):
    fig.text(.04,.937,head,fontsize=19,weight='bold')
    fig.text(.04,.89,lead,fontsize=11,color='#435e6a')
def panel(ax,name,yl,xl='Phase'):
    ax.set_title(name,loc='left',fontsize=12.5,pad=10,weight='bold')
    ax.set(xlabel=xl,ylabel=yl)
    ax.grid(axis='y',color='#e1e7ed')
    ax.set_axisbelow(True)
    if xl=='Phase':ax.set(xlim=(0,1),xticks=np.arange(5)/4)
def bins(ax,ph,y,col,label,n=16,median=False):
    rows=[]
    for i in range(n):
        v=y[np.floor(ph*n)==i]
        if len(v): rows.append(((i+.5)/n,np.median(v) if median else np.mean(v),np.std(v)/np.sqrt(len(v))))
    x,z,e=np.array(rows).T
    ax.errorbar(x,z,None if median else e,fmt='o-',lw=1.6,ms=4,capsize=2,c=col,label=label)
def save():
    buf=io.BytesIO()
    fig.savefig(buf,dpi=145,format='png')
    im=Image.open(buf).convert('RGB')
    for quality in (92,87,82,77,72):
        im.save(D/'preview.webp',quality=quality,method=6)
        if (D/'preview.webp').stat().st_size<150*1024:break

q=check.calc()
g,f,z=check.source()
title('J1559−6326   /   A stronger 88-minute signal in red light','Gaia DR4 5826156706494075520     •     TIC 1113064032     •     Phase 0.5 marks the maximum of the Gaia fundamental')
panel(a,'A   Gaia  ·  median brightness in 12 bins','Brightness above faint state (mag)')
ph=(g['g_obs_time']*f-z+.5)%1
for band,col in [('bp',blue),('g',green),('rp',red)]:
    y=g[band+'_mag']
    k=(g[band+'_flux_over_error']>5)&np.isfinite(y)
    bins(a,ph[k],np.median(y[k&(abs(ph-.5)>.28)])-y[k],col,band.upper(),12,True)
a.legend(fontsize=9)
panel(b,'B   TESS  ·  two independent sector searches','Weighted flux change (e⁻/s)')
for sec,col in [(65,green),(66,red)]:
    t,y,_=np.loadtxt(D/f's{sec}.csv',delimiter=',',skiprows=1).T
    bins(b,(t*f-z+.5)%1,y,col,f'S{sec}',24)
b.legend(fontsize=9)
panel(c,'C   TESS  ·  fixed-phase contrast by sector','Bright minus faint (e⁻/s)','TESS sector')
c.axhline(0,color='#899aa5',ls='--')
for j,sec in enumerate(check.secs):
    r=q['tess'][sec]
    lo,hi=r['interval']
    c.plot([j,j],[lo,hi],c=blue,lw=2)
    c.scatter(j,r['contrast'],color=blue,s=40)
c.set(xticks=range(6),xticklabels=check.secs,xlim=(-.45,5.45))
d.axis('off')
d.set_title('D   TESS  ·  bright minus faint pixels',loc='left',fontsize=12.5,pad=10,weight='bold')
images=[np.loadtxt(D/f'map{s}.csv',delimiter=',')for s in (65,66)]
for i,(v,x,y) in enumerate(zip(images,[4.37,4.06],[4.04,4.16])):
    sub=d.inset_axes([.02+.45*i,.10,.395,.89])
    im=sub.imshow(v,origin='lower',cmap='magma',vmin=min(t.min()for t in images),vmax=max(t.max()for t in images))
    sub.scatter(x,y,edgecolors='cyan',s=180,facecolors='none',lw=1.6)
    sub.set(xticks=[],yticks=[],xlabel=f'S{65+i}')
fig.colorbar(im,cax=d.inset_axes([.91,.14,.025,.8]),format='%.1f')
save()
