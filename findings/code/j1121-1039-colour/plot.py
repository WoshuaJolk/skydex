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

import json
q=check.calc()
f=json.loads((D/'input.json').read_text())['fold_cpd']
title('J1121+1039   /   Two colours peak nearly half a cycle apart','Gaia DR4 3915674026806527616     •     117.40546 minutes     •     Gaia and ZTF use separate time origins')
panel(a,'A   Gaia G  ·  84 visits','Relative flux (%)')
t,y,e=np.loadtxt(D/'primary.csv',delimiter=',',skiprows=1).T
a.scatter(t*f%1,y,s=14,c=blue,alpha=.5)
bins(a,t*f%1,y,ink,'Median',12,True)
panel(b,'B   ZTF  ·  fitted maxima differ by 0.423 cycle','Relative brightness (mag)')
import csv
data=list(csv.DictReader(open(D/'ztf.csv')))
for band,col in [('g',green),('r',red),('i',purple)]:
    rows=[v for v in data if v['band']==band]
    t,y,e=np.array([[v[k]for k in ['hjd_minus_2458500','mag','err']] for v in rows],float).T
    ids=np.array([v['oid']for v in rows])
    x=np.linspace(0,1,250)
    fit=lambda p:q[band]['peak_to_peak_mag']*.5*np.cos(2*np.pi*(p-q[band]['phase']))
    v=-y-fit(t*f)
    for oid in np.unique(ids):
        h=ids==oid
        v[h]-=np.average(v[h],weights=e[h]**-2)
    v+=fit(t*f)
    ph=t*f%1
    b.plot(x,fit(x),lw=2,color=col,label=band)
    for j in range(12):
        k=np.floor(ph*12)==j
        if k.any():b.scatter((j+.5)/12,np.median(v[k]),c=col,s=18)
b.set_ylim(-.115,.115)
b.legend(ncol=3,fontsize=9,loc='upper center')
panel(c,'C   Red minus green peak phase','Phase difference (cycles)','Observing interval')
c.axhline(-.5,ls='--',color='#899aa5',label='Half a cycle')
c.plot(range(4),[v[-1]for v in q['blocks']],color=red,marker='o')
c.set(xticks=range(4),xticklabels=['2018–19','2020','2021','2022–23'],ylim=(-.53,-.36),xlim=(-.3,3.3))
c.legend(fontsize=9,loc='upper left')
panel(d,'D   Gaia XP  ·  mean spectrum','Flux  (10⁻¹⁸ W m⁻² nm⁻¹)','Wavelength (nm)')
x,y,e,_=np.loadtxt(D/'continuum.csv',delimiter=',',skiprows=1).T
d.fill_between(x,y-e,y+e,color=blue,alpha=.18)
d.plot(x,y,c=blue)
save()
