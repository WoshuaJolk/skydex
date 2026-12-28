# Draws the figure in the entry from passes.csv. Needs matplotlib.
import os,sys,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=os.path.dirname(os.path.abspath(__file__))+'/'; t=pd.read_csv(D+'passes.csv').fillna(''); q=t[t.probe=='newhorizons'].copy(); q['yr']=q.kyr*1000
INK,MUTED,GRID,BLUE='#191919','#666666','#e6e6e6','#257de0'; L=3.26156
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13}); fig,ax=plt.subplots(figsize=(9,6.6),dpi=140,facecolor='white')
ax.set_xscale('log'); ax.set_xlim(6500,1.9e6); ax.set_ylim(0,4.6)
ax.axhline(4.25,color=MUTED,lw=1,ls=(0,(4,4))); ax.text(7000,4.31,'Nearest star to the Sun today: 4.25 light-years',color=MUTED,fontsize=11.5,va='bottom')
n=q.star.str.startswith('Gaia')
for r in q.itertuples():
    c='#a9a9a9' if r.star.startswith('Gaia') else BLUE
    ax.plot([r.yr]*2,[r.pc_5pct*L,r.pc_95pct*L],color=c,lw=2.5,alpha=.55,zorder=2,solid_capstyle='round'); ax.plot(r.yr,r.light_years,'o',ms=10,color=c,mec='white',mew=2,zorder=3)
Y={"Barnard's star":('Barnard’s star',0,12,'center'),'Proxima Cen':('Proxima Centauri',0,12,'center'),'Ross 248':('Ross 248',-10,0,'right'),'GJ 445':('Gliese 445\n1.75 ly in 47,000 years',0,-36,'center'),'UCAC4 642-113039':('UCAC4 642-113039',0,12,'center'),'Kruger 60 (pair)':('Kruger 60',-9,-13,'right'),'Ross 154':('Ross 154',11,2,'left'),'HD 190412 (quadruple)':('HD 190412\n1.8 ly in 472,000 years',0,-36,'center'),'TOI-1452 (pair)':('TOI-1452',0,14,'center')}
for r in q.itertuples():
    if r.star in Y:
        s,dx,dy,ha=Y[r.star]; b=r.star in('GJ 445','HD 190412 (quadruple)'); ax.annotate(s,(r.yr,r.light_years),xytext=(dx,dy),textcoords='offset points',ha=ha,va='center',color=INK,fontsize=12.5 if b else 11.5,fontweight='bold' if b else 'normal',bbox=dict(fc='white',ec='none',pad=1.2,alpha=.9),zorder=4)
ax.set_xticks([1e4,3e4,1e5,3e5,1e6]); ax.set_xticklabels(['10,000','30,000','100,000','300,000','1 million']); ax.minorticks_off(); ax.set_yticks(range(5))
ax.set_xlabel('Years from now',color=MUTED); ax.set_ylabel('Closest distance (light-years)',color=MUTED); ax.tick_params(colors=MUTED,length=0); ax.grid(axis='y',color=GRID,lw=1); ax.set_axisbelow(True)
for s in('top','right','left'): ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color('#bdbdbd'); ax.set_title('The stars New Horizons will pass',loc='left',color=INK,fontsize=18,fontweight='bold',pad=26); ax.text(0,1.025,'Closest approaches in the next million years. Grey: faint stars known by a Gaia number only.',transform=ax.transAxes,color=MUTED,fontsize=11.5)
fig.tight_layout(); fig.savefig(sys.argv[1] if len(sys.argv)>1 else D+'new-horizons.webp',pil_kwargs=dict(quality=86) if (sys.argv+[''])[1].endswith('webp') or len(sys.argv)==1 else {})
