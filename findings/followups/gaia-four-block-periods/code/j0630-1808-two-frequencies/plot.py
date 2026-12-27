from verify import get, coeff, peak, X, F, ROOT, np, LombScargle
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as pl
from matplotlib.ticker import MaxNLocator
pl.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8493a4','text.color':'#132c42','axes.labelcolor':'#132c42','xtick.color':'#425971','ytick.color':'#425971'})
fig,ax=pl.subplots(2,2,figsize=(12.8,7.5),gridspec_kw={'width_ratios':[1.5,1]})
fig.subplots_adjust(left=.075,right=.975,top=.815,bottom=.14,hspace=.48,wspace=.23)
fig.text(.075,.93,'Two short periods in the field of Gaia 3371260293243464576',size=19,weight='bold')
fig.text(.075,.877,'TESS   /   Sectors 71 and 72     •     200 s cadence     •     18,159 retained samples     •     aperture radius 0.78 pixel',size=11)
t,l=np.hstack([get(k) for k in [71,72]])
c=coeff(t,l);u,res=peak(t,l);v,_=peak(t,res)
for j,clr in enumerate(['#12688c','#ad4a25']):
 a,b=ax[j]
 ls=LombScargle(t,[l,res][j]);f,w=ls.autopower(minimum_frequency=3,maximum_frequency=200,samples_per_peak=10)
 a.plot(f,w*100,color=clr,lw=.8)
 a.set(title='',xlim=(3,200),ylim=(0,max(w)*125),xlabel='Frequency (cycles per day)',ylabel='LS power (%)')
 a.set_title(['A   Full light curve','C   After subtracting the strongest sinusoid'][j],loc='left',fontweight='bold',pad=9)
 a.text(.5,.83,f'{1440/[u,v][j]:.5f} min',transform=a.transAxes,color=clr,fontsize=12,weight='bold')
 a.yaxis.set_major_locator(MaxNLocator(4))
 b.set_title(['B   Main signal','D   Second signal'][j],loc='left',fontweight='bold',pad=9)
 for k,col,m in [(71,'#096c90','o'),(72,'#cd5928','s')]:
  q,y=get(k);cc=coeff(q,y);A=X(q);g=y-A@cc+A[:,1+j*2:3+j*2]@cc[1+j*2:3+j*2]
  ph=q*F[j]%1;ix=(ph*16).astype(int)
  z=[g[ix==i] for i in range(16)]
  b.errorbar((np.arange(16)+.5)/16+(.004 if k==72 else -.004),[v.mean() for v in z],yerr=[v.std()/np.sqrt(len(v)) for v in z],fmt=m,ms=4,color=col,elinewidth=.8,label='S'+str(k))
 p=np.linspace(0,1,300);b.plot(p,c[1+2*j]*np.cos(p*2*np.pi)+c[2+2*j]*np.sin(p*2*np.pi),color='#172836',lw=1.7)
 b.axhline(0,color='#9aa7ad',lw=.6,zorder=-1)
 b.set(xlim=(0,1),ylim=(-.29,.29),xlabel='Phase',ylabel='Flux (sector rms)')
 b.legend(loc='upper right',ncol=2,frameon=False,fontsize=8)
fig.text(.075,.036,'Left: TESS-only frequency search. Right: separate sector means ± standard error, folded at the Gaia/ZTF frequencies after removing the other sinusoid.',size=9)
fig.savefig(ROOT.parents[1]/'assets'/ROOT.name/'figure.webp',dpi=155,format='webp',pil_kwargs={'quality':87})
