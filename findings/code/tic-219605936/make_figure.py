"""Draws the figure of the entry from the tables in this folder (search.csv comes from 'check_cycles.py search', spectrum.csv from fit_spectrum.py).
  uv run --with numpy,matplotlib,pillow python make_figure.py out.webp"""
import sys,os,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from check_cycles import D,F1,F2,FO,fit,T0,L
SHUFFLED=29.7   # highest strength in 25 shuffled copies (check_cycles.py search 25)
INK,INK2,GRID,BLUE,ORANGE,AQUA='#191919','#666666','#e4e4e4','#257de0','#f47230','#00b894'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.edgecolor':'#b5b5b5','axes.labelcolor':INK2,'text.color':INK,'xtick.color':INK2,'ytick.color':INK2,'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':12,'axes.titleweight':'bold','axes.titlelocation':'left'})
fig=plt.figure(figsize=(11,13.2),layout='constrained'); G=fig.add_gridspec(4,2,height_ratios=[1,1,1.45,1.45]); s=np.genfromtxt(H+'/search.csv',delimiter=',',names=True); x=s['cycles_per_day_from']+.5
a=fig.add_subplot(G[0,:]); a.plot(x,s['strength_before'],color=BLUE,lw=1.3); a.set_title('Search of ZTF and TESS together, 60 to 1000 cycles a day'); a.set_ylim(0,205); a.annotate('290.0 s',(F1,s['strength_before'].max()),xytext=(8,-4),textcoords='offset points'); a.tick_params(labelbottom=False)
b=fig.add_subplot(G[1,:],sharex=a); b.plot(x,s['strength_after_first_cycle_removed'],color=BLUE,lw=1.3); b.set_title('The same after the 290.0 s cycle is taken out'); b.axhline(SHUFFLED,color=INK2,lw=1.5,ls=(0,(6,4)),zorder=1); b.text(998,SHUFFLED+1,'highest in 25 shuffled copies: %.1f'%SHUFFLED,ha='right',va='bottom',color=INK2,fontsize=10); b.set_ylim(0,50); b.annotate('326.5 s',(F2,s['strength_after_first_cycle_removed'].max()),xytext=(8,-4),textcoords='offset points'); b.set_xlabel('cycles a day'); b.set_xlim(55,1005)
for q in (a,b): q.set_ylabel('strength'); q.grid(axis='y',color=GRID,lw=.8); q.set_axisbelow(True)
def fold(q,t,y,w,f,n,o,c):
    p=(f*(t-T0))%1; k=(p*n).astype(int); m=np.array([np.average(y[k==i],weights=w[k==i]) for i in range(n)]); e=np.array([w[k==i].sum()**-.5 for i in range(n)]); z=(np.arange(2*n)+.5)/n
    q.errorbar(z,1e3*np.r_[m,m]+o,1e3*np.r_[e,e],fmt='o',ms=6,color=c,mec='white',mew=1,elinewidth=1.3,zorder=3)
SETS=[('ZTF green',['ZTF g'],AQUA,16),('ZTF red',['ZTF r'],ORANGE,0),('TESS, 600 to 1000 nm',['TESS 81','TESS 82'],BLUE,-11)]
for j,(f,o,n) in enumerate(((F1,F2,'290.0 s cycle'),(F2,F1,'326.5 s cycle'))):
    q=fig.add_subplot(G[2,j]); q.set_title(n)
    for name,ks,c,off in SETS:
        T,Y,W=[],[],[]
        for k in ks: d=D[k]; r,res=fit(d,[f,o]); g=fit(d,[o])[1]; T.append(d[0]); Y.append(g); W.append(1/np.full(len(g),res.std())**2)
        T,Y,W=map(np.concatenate,(T,Y,W)); r,_=fit((T,Y,W**-.5),[f]); v=np.linspace(0,2,300); q.axhline(off,color=GRID,lw=.8,zorder=0); q.plot(v,1e3*r[0][0]*np.cos(2*np.pi*(v-r[0][2]))+off,color=c,lw=2,alpha=.55,zorder=2); fold(q,T,Y,W,f,8,off,c); q.text(2.0,off+(8.2 if off>5 else 5.2 if off==0 else 3.2),name,ha='right',fontsize=10,color=INK)
    q.set_xlim(0,2); q.set_ylim(-16,27); q.set_xlabel('cycle'); q.set_xticks([0,.5,1,1.5,2]); q.set_yticks([]); q.spines['left'].set_visible(False); q.plot([.03,.03],[-15,-10],color=INK2,lw=2); q.text(.06,-14.6,'0.5%',color=INK2,fontsize=10)
q=fig.add_subplot(G[3,0]); d=np.genfromtxt(H+'/spectrum.csv',delimiter=',',names=True,skip_header=1); l=d['wavelength_nm']; m=(l>=380)&(l<=1000)
q.plot(l[m],d['flux'][m],color=INK,lw=2); q.plot(l[m],d['white_dwarf'][m],color=BLUE,lw=2); q.plot(l[m],d['red_dwarf'][m],color=ORANGE,lw=2); q.set_ylim(0,None); q.set_xlim(380,1000); q.grid(axis='y',color=GRID,lw=.8); q.set_axisbelow(True)
q.set_title('Gaia mean spectrum'); q.set_xlabel('wavelength (nm)'); q.set_ylabel('light (1e-15 erg/s/cm2/Å)'); at=lambda n,w: d[n][abs(l-w).argmin()]   # value of a curve at a wavelength
q.annotate('the star',(600,at('flux',600)),xytext=(6,14),textcoords='offset points'); q.text(735,.3,'white dwarf'); q.text(500,.55,'red dwarf')
q=fig.add_subplot(G[3,1]); d=L('tess_slow.csv'); t=d[d.dtype.names[1]]; y=d[d.dtype.names[2]]/1e3; g=d['sector']!=54; w=np.zeros(len(t))
for k in np.unique(d['sector']): w[d['sector']==k]=y[d['sector']==k].std()**-2.
fold(q,t[g],y[g],w[g],FO,16,0,BLUE); r,_=fit((t[g],y[g],w[g]**-.5),[FO]); v=np.linspace(0,2,300); q.axhline(0,color=GRID,lw=.8,zorder=0); q.plot(v,1e3*r[0][0]*np.cos(2*np.pi*(v-r[0][2])),color=BLUE,lw=2,alpha=.55); q.set_xlim(0,2); q.set_xticks([0,.5,1,1.5,2]); q.set_title('4.844 h wave, five TESS sectors, 2019 to 2024'); q.set_xlabel('cycle'); q.set_ylabel('change in light (0.1%)')
B=io.BytesIO(); fig.savefig(B,format='png',dpi=110,facecolor='white'); im=Image.open(B).convert('RGB'); im.save(sys.argv[1],'WEBP',quality=88,method=6); print(im.size,os.path.getsize(sys.argv[1]),'bytes')
