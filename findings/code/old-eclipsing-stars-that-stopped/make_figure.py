"""Draws the figure from stars.csv, v344_cen_plates.csv and v344_cen_gaia.csv. usage: python make_figure.py [figure.webp]"""
import sys,numpy as np,pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
BLUE,ORANGE,INK,SOFT,GRID='#257de0','#f47230','#191919','#666666','#e4e4e4'
plt.rcParams.update({'font.size':13,'font.family':'DejaVu Sans','text.color':INK,'axes.labelcolor':INK,'axes.edgecolor':'#bbbbbb','xtick.color':SOFT,'ytick.color':SOFT,'axes.spines.top':False,'axes.spines.right':False,'axes.titlesize':14,'axes.titleweight':'bold','axes.titlelocation':'left'})
fig,(a,b)=plt.subplots(2,1,figsize=(11,10.2),dpi=120,gridspec_kw=dict(height_ratios=[1,1.05],hspace=.36,left=.105,right=.985,top=.955,bottom=.07))
P=1.891929; pl=pd.read_csv('v344_cen_plates.csv'); pl=pl[pl.hjd<2434379]; g=pd.read_csv('v344_cen_gaia.csv'); y=(g.g-g.g.median()).values
fold=lambda t,T:((t-T)/P+.25)%1-.25
z=np.linspace(0,P,400); A=lambda t:np.column_stack([np.ones(len(t))]+[f(2*np.pi*j*t/P) for j in (1,2,3) for f in (np.cos,np.sin)]); t0=g.bjd.min(); c=np.linalg.lstsq(A(g.bjd.values-t0),y,rcond=None)[0]; Tg=t0+z[np.argmax(A(z)@c)]      # deepest point of a smooth curve
x=fold(pl.hjd.values,2424000.156); a.scatter(x,pl.off,s=9,color=ORANGE,alpha=.22,lw=0)
e=np.arange(-.25,.7501,.05)-.025; e=e[e<.76]; m=[(np.median(pl.off[i]),1.25*pl.off[i].std()/i.sum()**.5,(u+v)/2) for u,v in zip(e[:-1],e[1:]) if (i:=(x>=u)&(x<v)).sum()>9]; m=np.array(m)
a.errorbar(m[:,2],m[:,0],m[:,1],color=ORANGE,marker='o',ms=9,mec='white',mew=1.2,ls='',elinewidth=2,label='Harvard plates 1890-1952, middle value and error in 20 steps'); a.scatter(fold(g.bjd.values,Tg),y,s=46,color=BLUE,edgecolor='white',lw=.8,zorder=4,label='Gaia DR4 2014-2020, every visit')
a.set_ylim(1.25,-.62); a.set_xlim(-.25,.75); a.set_xlabel('Part of the 1.8919-day orbit since main eclipse'); a.set_ylabel('Magnitudes fainter than normal'); a.set_title('V344 Centauri: the old eclipse and what is left of it'); a.grid(axis='y',color=GRID,lw=.8); a.set_axisbelow(True); a.legend(frameon=False,loc='upper right',ncols=2,fontsize=12,columnspacing=1.2,handletextpad=.4)
s=pd.read_csv('stars.csv'); s=s[s.verdict=='stopped'].sort_values('depth_listed_mag'); N={'QX Cas':'QX Cas','SS Lac':'SS Lac','SV Gem':'SV Gem','PU Cen':'PU Cen','V0344 Cen':'V344 Cen','V0491 Sco':'V491 Sco','V0699 Cyg':'V699 Cyg'}
for i,r in enumerate(s.itertuples()):
    b.plot([r.second_deepest_visit_mag,r.depth_listed_mag],[i,i],color='#cccccc',lw=3,zorder=1,solid_capstyle='round'); b.scatter(r.depth_listed_mag,i,s=110,color=ORANGE,edgecolor='white',lw=1.2,zorder=3,label='listed depth of the main eclipse' if i==0 else None); b.scatter(r.second_deepest_visit_mag,i,s=110,color=BLUE,edgecolor='white',lw=1.2,zorder=3,label='second-faintest of all Gaia visits, 2014-2020' if i==0 else None)
    b.text(1.68,i,'%.0f days'%r.outer_orbit_d if r.outer_orbit_d==r.outer_orbit_d else 'none listed',va='center',ha='center',color=INK if r.outer_orbit_d==r.outer_orbit_d else SOFT)
b.text(1.68,len(s)-.28,'Outer orbit\nin Gaia DR4',ha='center',va='bottom',color=SOFT,fontsize=12); b.set_yticks(range(len(s)),[N[n] for n in s.name]); b.tick_params(axis='y',labelcolor=INK,length=0); b.set_xlim(-.03,1.8); b.set_xticks(np.arange(0,1.6,.25)); b.set_ylim(-.6,len(s)+.55); b.set_xlabel('Depth (magnitudes)'); b.set_title('The seven of 1,753 that lost more than three quarters of the listed depth'); b.grid(axis='x',color=GRID,lw=.8); b.set_axisbelow(True); b.legend(frameon=False,loc='upper left',bbox_to_anchor=(0,1.0),ncols=2,fontsize=12,columnspacing=1.2,handletextpad=.4)
o=sys.argv[1] if len(sys.argv)>1 else 'figure.webp'; fig.savefig(o,pil_kwargs={'quality':84,'method':6}); print(o)
