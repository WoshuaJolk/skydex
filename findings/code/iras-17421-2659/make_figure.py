"""Draws the figure from the tables in this folder.   uv run --with numpy,pandas,scipy,matplotlib,pillow python make_figure.py OUT.webp"""
import sys,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.optimize import least_squares; from check_numbers import light_curve,year
INK,SOFT,GRID='#1a1a1a','#666666','#e6e6e6'; BLUE,ORANGE,AQUA,YELLOW,PINK='#257de0','#f47230','#00b894','#f2a600','#ee7fac'
plt.rcParams.update({'font.size':12,'axes.edgecolor':'#b0b0b0','axes.labelcolor':SOFT,'xtick.color':SOFT,'ytick.color':SOFT,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.color':GRID,'grid.linewidth':.8,'axes.axisbelow':True,'text.color':INK})
f=plt.figure(figsize=(11,12)); gs=f.add_gridspec(3,2,height_ratios=[1,1.15,1.15],hspace=.42,wspace=.24,left=.075,right=.975,top=.955,bottom=.055); a=f.add_subplot(gs[0,:]); b=f.add_subplot(gs[1,:],sharex=a); c=f.add_subplot(gs[2,0]); d=f.add_subplot(gs[2,1])
g=pd.read_csv('gaia_visits.csv'); g['y']=year(g.mjd); z=pd.read_csv('ztf_r.csv'); z['y']=year(z.mjd); s=g[g.object=='star']; q=z[z.object=='star']; n=z[z.object=='neighbour_3.2']
a.plot(n.y,n.mag,'.',c='#c4c4c4',ms=4); a.plot(q.y,q.mag,'.',c=ORANGE,ms=5,alpha=.35,mew=0); m=q.groupby(np.floor(q.y)).agg(y=('y','median'),mag=('mag','median')); a.plot(m.y,m.mag,'o-',c=ORANGE,ms=8,lw=2,mec='w',mew=1.5); a.plot(s.y,s.G,'o',c=BLUE,ms=6,mec='w',mew=.8)
a.set_ylim(19.75,18.0); a.set_ylabel('magnitude'); a.set_title('Visible light: about steady to mid-2017, fading since',loc='left',fontsize=13,color=INK); a.text(2014.7,18.27,'the star, G (Gaia)',color=INK); a.text(2019.8,19.53,'the star, r (ZTF; large dots: yearly medians)',color=INK); a.text(2021.2,18.14,'neighbour 3.2 arcsec away, r (ZTF)',color=SOFT)
for x,(t,col,off) in {'J':('J, 1.25 micron',AQUA,0),'H':('H, 1.65 micron',YELLOW,0),'Ks':('Ks, 2.15 micron',PINK,0)}.items():
    y,X,al,C,zp,_=light_curve(x); k=np.floor(y).astype(int); r=X-X[k==2015].median(); G=r.groupby(k).median(); yy=y.groupby(k).median()
    b.plot(y,r.star,'.',c=col,ms=6,alpha=.45,mew=0); b.plot(yy,G.star,'o-',c=col,ms=8,lw=2,mec='w',mew=1.5)
    b.text(2009.95,G.star.iloc[0],x+' ',ha='right',va='center'); b.annotate({'J':'J (1.25 micron)','H':'H (1.65 micron)','Ks':'Ks (2.15 micron)'}[x],(yy.iloc[-1]+.2,G.star.iloc[-1]),va='center')
    if x=='J': lo,hi=np.nanpercentile(r[C].groupby(k).median().values,[2,98]); 
b.axhspan(lo,hi,color='#ededed',lw=0,zorder=0); b.text(2020.1,.018,'range of 95% of the comparison stars in J',color=SOFT,va='center'); b.set_ylim(1.0,-.22); b.set_xlim(2009.4,2026.2); b.set_ylabel('magnitudes below the level of 2015'); b.set_title('Near infrared: brighter until about 2015, then fainter (VVV and VVVX)',loc='left',fontsize=13,color=INK); a.tick_params(labelbottom=True)
S=pd.read_csv('spherex.csv'); A=S[S.reduction=='A']; ep=np.digitize(A.mjd,[61000,61200])
for i,(lab,col) in enumerate((('August to September 2025',BLUE),('March 2026',ORANGE),('August to September 2026',AQUA))): u=A[ep==i]; c.plot(u.micron,u.jansky,'o',c=col,ms=5,mec='w',mew=.6,label=lab)
c.set_ylim(0,1.9); c.set_xlabel('wavelength (micron)'); c.set_ylabel('jansky'); c.set_title('Spectrum (SPHEREx)',loc='left',fontsize=13,color=INK); c.legend(frameon=False,fontsize=10.5,loc='upper left',handletextpad=.2); c.annotate('band at 3.1 micron',(3.08,.2),(3.35,.12),color=INK,va='center',arrowprops=dict(arrowstyle='-',color=SOFT))
# zoom: light relative to a straight line, with band shapes scaled to fit
def rel(q): q=q[(q.micron>2.6)&(q.micron<3.7)].sort_values('micron'); l,y=q.micron.values,q.jansky.values; k=((l>2.68)&(l<2.88))|((l>3.32)&(l<3.62)); return l,y/np.exp(np.polyval(np.polyfit(l[k],np.log(y[k]),1),l))
B=pd.read_csv('band_shapes.csv'); g=B.micron.values; w=.088; L=np.linspace(2.62,3.68,200); smooth=lambda y,at: np.array([np.average(y,weights=np.exp(-.5*((g-x)/(w/2.355))**2)) for x in at])
l0,y0=rel(S[S.reduction=='A']); l1,y1=rel(S[S.reduction=='B']); x=np.r_[l0,l1]; y=np.r_[y0,y1]
for nme,lab,st in (('R Scl','carbon star R Sculptoris','-'),('crystalline ice, mixed shapes','crystalline water ice',(0,(4,2)))):
    t=B[nme].values/B[nme].max(); mod=lambda p,at: np.exp(p[1]+p[2]*(at-3.2))*smooth(np.exp(-p[0]*t),at); p=least_squares(lambda p: y-mod(p,x),[1,0,0],loss='soft_l1',f_scale=.05).x; d.plot(L,mod(p,L),ls=st,c=INK if st=='-' else SOFT,lw=2,label=lab)
lg,yg=rel(S[S.reduction=='B giant 2']); d.plot(lg,yg,'o',c='#c4c4c4',ms=5,mew=0,label='ordinary giant, same images'); d.plot(l0,y0,'o',c=BLUE,ms=8,mec='w',mew=1,label='the star, reduction A'); d.plot(l1,y1,'o',c=ORANGE,ms=8,mec='w',mew=1,label='the star, reduction B')
d.set_ylim(0,1.72); d.set_yticks([0,.25,.5,.75,1]); d.set_xlabel('wavelength (micron)'); d.set_ylabel('light relative to a smooth line'); d.set_title('The band, compared with two band shapes',loc='left',fontsize=13,color=INK); d.legend(frameon=False,fontsize=10,loc='upper left',handlelength=1.6,borderaxespad=.1,ncol=1,labelspacing=.25)
f.savefig('figure.png',dpi=130)
from PIL import Image; Image.open('figure.png').convert('RGB').save(sys.argv[1],quality=86,method=6); import os; os.remove('figure.png'); print(sys.argv[1],os.path.getsize(sys.argv[1])//1000,'KB')
