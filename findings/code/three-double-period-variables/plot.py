from check import HERE, matrix, solve, load, params, catalog, np
D=load()
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,axes=plt.subplots(3,3,figsize=(12,8.8))
fig.subplots_adjust(left=.095,right=.976,bottom=.125,top=.836,hspace=.68,wspace=.23)
fig.text(.045,.95,'The second period across independent observations',fontsize=20,fontweight='bold',color='#122f43')
fig.text(.045,.91,'Folded at the Gaia frequency after removing the dominant wave and its harmonics. Brightness increases upward.',fontsize=11,color='#455a69')
for i,labels in enumerate([['4567_G','4567_S52','4567_S79'],['4607_G','4607_zg','4607_zr'],['8588_G','8588_zg','8588_zr']]):
 for j,k in enumerate(labels):
  ax=axes[i,j]
  t,y,e=D[k]; t-=t.mean(); y-=np.median(y)
  fs,b=params(k)
  if k.startswith("4567"):fs+=[19.518668552785233]
  X=matrix(t,fs+[b]);c=solve(X,y,e,slice(None))
  res=y-X[:,:-2]@c[:-2];phase=(t*b)%1
  tess='_S' in k
  factor=1 if tess else -1000
  color=['#205987','#087663','#ac471e'][j]
  x=np.linspace(0,1,250)
  line=factor*(matrix(x,[1])[:,1:]@c[-2:])
  ax.plot(x,line,lw=1.9,color=color)
  vx=[];vy=[];ve=[]
  for u in range(16):
   m=np.floor(phase*16)==u
   if m.sum()<2:continue
   w=1/e[m]**2;w/=w.sum()
   v=np.average(res[m],weights=w)
   vx.append(np.average(phase[m],weights=w));vy.append(factor*v)
   ve.append(abs(factor)*np.sqrt(np.sum(w*w*(res[m]-v)**2)/(1-w@w)))
  ax.errorbar(vx,vy,ve,fmt='o',ms=4,color=color,elinewidth=1,capsize=2)
  top=1.10*max(max(abs(np.array(vy))+ve),max(abs(line)))
  ax.set(xlim=(0,1),ylim=(-top,top),xticks=[0,.25,.5,.75,1])
  ax.spines[['top','right']].set_visible(False);ax.axhline(0,lw=.65,color='#8e9eab',zorder=0)
  band=k.split('_')[1];name='Gaia G' if band=='G' else ('TESS '+band if tess else 'ZTF '+band[-1])
  ax.set_title(name+'   /   N = '+str(len(t)),loc='left',fontsize=11,fontweight='bold',color=color)
  ax.set_ylabel('Aperture flux' if tess else 'Brightness (mmag)',fontsize=9)
  ax.tick_params(labelsize=8)
  if i==2:ax.set_xlabel('Phase',fontsize=9)
  if j==0:
   sid=next(s for s in catalog.gaia_dr4_id if s.startswith(k[:4]))
   ax.text(-.14,1.31,f'Gaia {sid}    /    {1440/b:.5f} min',transform=ax.transAxes,fontsize=11,fontweight='bold',color='#122f43')
fig.text(.045,.034,'Points show weighted means in 16 phase bins with estimated standard errors. Each panel has its own phase origin and vertical scale.',fontsize=10,color='#455a69')
fig.savefig('figure.webp',dpi=133,pil_kwargs={'quality':82})
