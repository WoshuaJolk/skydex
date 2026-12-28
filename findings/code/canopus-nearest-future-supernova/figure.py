# draws the picture on the page: distance of the leading stars from the Sun until each one explodes (needs final.csv from simulate.py)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np, pandas as pd
from simulate import C; from path import distances,DT
LY=3.26156; f=pd.read_csv('final.csv').set_index('name'); s=pd.read_csv('stars.csv').set_index('HIP')
INK,GREY,LINE='#191919','#666666','#b4b4b4'; plt.rcParams.update({'font.family':['Helvetica Neue','Arial','DejaVu Sans'],'font.size':15})
fig,ax=plt.subplots(figsize=(10,6.4),dpi=130); fig.patch.set_facecolor('white')
SHOW={'Canopus':('#257de0',(44,-6),'left'),'Spica':('#f47230',(10,-26),'left'),'Beta-1 Scorpii':(LINE,(12,8),'left'),'Antares':(LINE,(14,-6),'left'),'Betelgeuse':(LINE,(14,2),'left')}
for c in C:
    if c[1] not in SHOW: continue
    col,off,ha=SHOW[c[1]]; r=f.loc[c[1]]; p=s.loc[c[0]]; n=int(r.rem/DT)+2
    y=distances(*[np.array([v]) for v in (p.ra,p.dec,c[2],p.A,p.Bm,c[8])],steps=n)[:,0]*LY; t=np.arange(len(y))*DT
    y=y+(r.d50*LY-np.interp(r.rem,t,y))*t/r.rem; k=t<r.rem; x=np.r_[t[k],r.rem]; y=np.r_[y[k],r.d50*LY]   # end on the median of all draws
    big=col!=LINE; ax.plot(x,y,color=col,lw=2.6 if big else 2,zorder=3); e=dict(color=col,lw=1.4,alpha=.55,zorder=2)
    ax.plot([r.t16,r.t84],[r.d50*LY]*2,**e); ax.plot([r.rem]*2,[r.d16*LY,r.d84*LY],**e)
    ax.scatter([r.rem],[r.d50*LY],marker='*',s=430 if big else 260,color=col,edgecolor='white',lw=1.5,zorder=5)
    ax.annotate(c[1],(r.rem,r.d50*LY),xytext=off,textcoords='offset points',ha=ha,color=INK if big else GREY,weight='bold' if big else 'normal',fontsize=17 if big else 14,zorder=6)
ax.axhspan(0,65,color='#f1f1f1',zorder=0); ax.text(10.9,32,'lethal range, by the usual estimates',ha='right',va='center',color=GREY,fontsize=13)
ax.axhline(326,color='#8a8a8a',lw=1.3,ls=(0,(4,3)),zorder=1); ax.text(10.9,332,'weaker effects possible up to about here',ha='right',va='bottom',color=GREY,fontsize=13)
ax.set_xlim(0,11); ax.set_ylim(0,850); ax.set_xlabel('Millions of years from now',color=GREY); ax.set_ylabel('Distance from the Sun (light-years)',color=GREY)
for k in ('top','right','left'): ax.spines[k].set_visible(False)
ax.spines['bottom'].set_color('#cccccc'); ax.tick_params(colors=GREY,length=0); ax.grid(axis='y',color='#ececec',lw=1); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig('paths.png'); from PIL import Image; Image.open('paths.png').convert('RGB').save('paths.webp',quality=88)
