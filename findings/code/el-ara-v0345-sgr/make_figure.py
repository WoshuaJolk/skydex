"""Figure of the entry, from the attached tables. usage: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py OUT.webp   (after measure.py and asassn_test.py)"""
import sys,os,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
P=pd.concat([pd.read_csv('periods.csv'),pd.read_csv('periods_asassn.csv')]); M=pd.read_csv('models.csv'); A=pd.read_csv('asassn.csv')
INK,SUB,GRID,GREY='#191919','#666666','#e6e6e6','#9a9a9a'; COL={'EL Ara':'#257de0','V0345 Sgr':'#f47230'}; MK={'plates':'o','asas3':'s','gaia':'D','asassn':'^'}; LAB={'plates':'Harvard plates','asas3':'ASAS-3','gaia':'Gaia DR4','asassn':'ASAS-SN'}
YR=lambda y: 2451544.5+(np.asarray(y,float)-2000)*365.25; YE=lambda t: 2000+(np.asarray(t,float)-2451544.5)/365.25; X=lambda t: (np.asarray(t,float)-YR(1960))/36525; F=lambda g,t: g.g0*X(t)+g.g1*X(t)**2/2+g.g2*X(t)**3/6; mod=lambda n,k: M[(M.star==n)&(M.model==k)].iloc[0]
plt.rcParams.update({'font.size':11.5,'font.family':'DejaVu Sans','text.color':INK,'axes.labelcolor':SUB,'xtick.color':SUB,'ytick.color':SUB,'axes.edgecolor':'#c8c8c8','axes.spines.top':False,'axes.spines.right':False})
fig=plt.figure(figsize=(11,10.6)); gs=fig.add_gridspec(3,2,height_ratios=(1.35,1,1),hspace=.46,wspace=.17,left=.078,right=.985,top=.955,bottom=.045)
for j,n in enumerate(COL):
    a=fig.add_subplot(gs[0,j]); a.grid(axis='y',color=GRID,lw=.8); a.set_axisbelow(True)
    for s,c in [(n,COL[n])]+([('DL Pav',GREY)] if j else []):
        for src,m in MK.items(): z=P[(P.star==s)&(P.source==src)]; a.errorbar((z['first']+z['last'])/2,z.P,yerr=z.err,xerr=(z['last']-z['first'])/2,fmt=m,ms=7.5,color=c,ecolor=c,elinewidth=1.2,mec='white',mew=1,zorder=3)
    if j: a.text(2026,225,'DL Pav, a steady Mira',ha='right',color=SUB)
    a.set_title(f'{n}: about '+('30 days longer than in 1900' if j else '45 days shorter than in 1900'),loc='left',fontsize=11.6,fontweight='bold',color=INK); a.set_ylabel('Period, days'); a.set_xlim(1886,2030); a.set_ylim(*((222,263) if j else (280,340)))
    if not j: a.legend(handles=[plt.Line2D([],[],ls='',marker=m,color=SUB,ms=7.5,label=LAB[k]) for k,m in MK.items()],frameon=False,loc='lower left',labelcolor=SUB)
for i,n in enumerate(COL):
    a=fig.add_subplot(gs[i+1,:]); a.grid(axis='y',color=GRID,lw=.8); a.set_axisbelow(True); lo,hi=2014.2,2027.2; z=A[A.star==n]; top=z.mag.min()
    for b,m,fc in (('V','^','white'),('g','o',COL[n])): q=z[z.band==b]; a.plot(YE(q.jd),q.mag,m,ms=3.8,mfc=fc,mec=COL[n],mew=.8,ls='',label=f'ASAS-SN {b}')
    t=np.linspace(YR(lo),YR(hi),200000)
    for k,st in (('steady',dict(color=INK,lw=1.7)),('constant',dict(color=GREY,lw=1.4,ls=(0,(3,2))))):
        g=mod(n,k); h=F(g,t)-g.peak_phase; q=np.interp(np.arange(np.ceil(h[0]),h[-1]),h,t); a.vlines(YE(q),top-.95,top-.3,label={'steady':'maximum expected from a steady change','constant':'from a constant period'}[k],**st)
    a.axvline(2019.8,color=SUB,lw=1,ls=':')
    a.set_xlim(lo,hi); a.set_ylim(17.1,top-1.1); a.set_ylabel('Magnitude'); a.set_xticks(range(2015,2028,2)); a.set_title(f'{n}: ASAS-SN light curve against dates expected from earlier data',loc='left',fontsize=12,fontweight='bold',color=INK,pad=25)
    a.legend(frameon=False,loc='lower left',bbox_to_anchor=(-.008,.975),ncol=4,labelcolor=SUB,fontsize=10.5,handletextpad=.4,columnspacing=1.6)
q=sys.argv[1].replace('.webp','.png'); fig.savefig(q,dpi=125); Image.open(q).convert('RGB').save(sys.argv[1],quality=82,method=6); os.remove(q)
