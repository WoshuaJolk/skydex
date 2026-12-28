"""Replot the four panels. Python, NumPy, Matplotlib, Pillow."""
from pathlib import Path
import numpy as np,json,csv,io
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
p=Path(__file__).resolve().parent
meta=json.loads((p/'plot.json').read_text(encoding='utf8'))
f=meta['frequency_cpd']
def table(k):return np.loadtxt(p/(k+'.csv'),delimiter=',',skiprows=1).T
def rows(k):return list(csv.DictReader(open(p/(k+'.csv'))))
navy='#142d42';blue='#08699c';red='#b64323';teal='#007867'
plt.rcParams.update({'font.size':11.5,'axes.labelcolor':navy,'text.color':navy,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8294a2','axes.grid':True,'grid.color':'#dfe8ec','axes.axisbelow':True,'xtick.color':'#445d6a','ytick.color':'#445d6a','legend.frameon':False})
fig,((a,b),(c,d))=plt.subplots(2,2,figsize=(12.6,8))
fig.subplots_adjust(left=.098,right=.975,top=.859,bottom=.136,hspace=.59,wspace=.288)
fig.text(.04,.938,meta['target']+'   /   '+meta['label'],fontsize=17,weight='bold')
def title(ax,s):ax.set_title(s,weight='bold',fontsize=13,loc='left',pad=8)
def matrix(t):
 z=2*np.pi*t
 return np.column_stack([np.ones(len(z)),np.cos(z),np.sin(z),np.cos(2*z),np.sin(2*z)])
def phase(ax,t,y,e,x0,colour,split=False,order=2,tag=None):
 q=((t-x0)*f)%1;X=matrix(q)[:,:2*order+1]
 w=np.linalg.lstsq(X/e[:,None],y/e,rcond=None)[0]
 z=np.linspace(0,2,700)
 ax.plot(z,matrix(z)[:,:len(w)]@w,color=colour,lw=2,label=tag)
 for off in [0,1]:
  if split:
   k=len(t)//2
   for sl,co,ll in [(slice(None,k),blue,'First '+str(k)),(slice(k,None),red,'Last '+str(len(t)-k))]:
    ax.errorbar(q[sl]+off,y[sl],yerr=e[sl],alpha=.74,c=co,fmt='o',ms=3.7,elinewidth=.65,label=ll if not off else None)
  else:
   for j in range(18):
    m=(q>=j/18)&(q<(j+1)/18);wt=e[m]**-2
    if not m.any():continue
    ax.errorbar(np.average(q[m],weights=wt)+off,np.average(y[m],weights=wt),1/np.sqrt(wt.sum()),c=colour,fmt='o',ms=4)
 ax.margins(y=.26);ax.set(xticks=[0,.5,1,1.5,2],xlim=(0,2),xlabel='Phase (two cycles)')
 if split or tag:ax.legend(ncol=2,loc='upper center',fontsize=10,columnspacing=1,handletextpad=.45)
t,y,e=table('primary');phase(a,t,y,e,t[0],navy,True);a.set_ylabel('Brightness ('+meta['unit']+')')
title(a,'A   Gaia G   /   '+str(len(t))+' visits in '+f'{np.ptp(t):,.1f} days')
x,v,err,model=table('continuum')
title(d,'D   Gaia XP   /   low-resolution spectrum')
d.fill_between(x,v-err,v+err,color='#a3d7e9',alpha=.72)
d.plot(x,v,c=blue,lw=1.25,label='Mean ±1σ')
d.plot(x,model,c=red,lw=1.6,label='Smooth fit')
d.set(xlim=(360,940),xlabel='Wavelength (nm)',ylabel=r'$F_\lambda$ ($10^{-18}$ W m$^{-2}$ nm$^{-1}$)')
d.legend(loc='upper right',fontsize=9.8)


for ax,band,co in [(b,'g',teal),(c,'r',red)]:
    u,v,s=np.array([[row[k]for k in ('time_days','brightness','uncertainty')] for row in rows('measurements') if row['band']==band],float).T
    phase(ax,u,v,s,0,co)
    ax.set_ylabel('Brightness (mmag)')
    title(ax,('B   ZTF green' if band=='g' else 'C   ZTF red')+f'   /   {len(v):,} measurements')

fig.text(.047,.027,meta['note'],fontsize=10.5)
buf=io.BytesIO()
fig.savefig(buf,dpi=122,format='png')
buf.seek(0)
Image.open(buf).convert('RGB').save(p/'preview.webp','WEBP',quality=83)
