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


def ccd(ax,d,c):
 i,t,y,e=table('ccd');i=i.astype(int);w=e**-2
 avg=lambda v:np.bincount(i,weights=w*v)[i]/np.bincount(i,weights=w)[i]
 u=t-avg(t);y=y-avg(y)
 tx,yy,ee=table('primary');p=2*np.pi*meta['frequency_cpd']
 A=lambda q:np.stack([np.ones(len(q)),np.cos(p*q),np.sin(p*q)],1)
 k=np.linalg.lstsq(A(tx)/ee[:,None],yy/ee,rcond=None)[0]
 slope=(-k[1]*np.sin(p*avg(t))+k[2]*np.cos(p*avg(t)))/np.hypot(*k[1:])
 for m,co,name in [(slope>.45,teal,'Rising'),(slope<-.45,red,'Falling')]:
  v=[]
  for a in np.arange(-20,20,4.5):
   l=m&(u*86400>=a)&(u*86400<a+4.5)
   if l.sum()>3:v.append([np.average(u[l],weights=w[l])*86400,np.average(y[l],weights=w[l])*100,100/np.sqrt(w[l].sum())])
  ax.errorbar(*np.array(v).T,color=co,fmt='o-',ms=4,lw=1.3,label=name)
 ax.set(xlabel='Time from transit centre  (s)',ylabel='Within-visit flux change  (%)')
 ax.margins(y=.28);ax.legend(loc='upper center',ncol=2,fontsize=8.4)
def tess(ax,d,c):
 z=[r for r in rows('tess') if r['sector']=='101' and r['time']=='header' and int(r['pixel'])<25]
 a=np.zeros((5,5))
 for r in z:a[int(r['y']),int(r['x'])]=float(r['local_snr'])
 v=min(z,key=lambda x:float(x['distance']));x,y=int(v['x']),int(v['y'])
 ax.grid(False);ax.imshow(a,cmap='Blues',origin='lower',vmin=0,vmax=max(3.5,a.max()))
 for i in range(5):
  for j in range(5):ax.text(j,i,f'{a[i,j]:.2f}',ha='center',va='center',color='white' if a[i,j]>2.1 else navy,fontsize=8)
 ax.add_patch(plt.Rectangle((x-.46,y-.46),.92,.92,ec='#ed852f',lw=2,fc='none'))
 ax.set(xticks=[],yticks=[],xlabel='Nearest pixel outlined  ·  no confirmation')
 c['tess_s101']=dict(local_snr=a.tolist(),target_xy=[x,y],target_snr=a[y,x],crowdsap=None)

ccd(b,None,{});tess(c,None,{})
title(b,'B   Gaia detectors   /   699 readings')
title(c,'C   TESS S101   /   local SNR')

fig.text(.047,.027,meta['note'],fontsize=10.5)
buf=io.BytesIO()
fig.savefig(buf,dpi=122,format='png')
buf.seek(0)
Image.open(buf).convert('RGB').save(p/'preview.webp','WEBP',quality=83)
