"""Draws figure.webp from stars.csv and example_stars.csv.  uv run --with numpy,pandas,matplotlib,pillow python make_figure.py OUT.webp"""
import sys,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from check import S,E_GROUPS,KN,weighted
from measure import *
INK='#191919'; MUTE='#666666'; COL=dict(G='#257de0',r='#f47230',g='#00b894'); plt.rcParams.update({'font.size':11.5,'axes.edgecolor':'#bbbbbb','text.color':INK,'axes.labelcolor':INK,'xtick.color':MUTE,'ytick.color':MUTE,'font.family':'DejaVu Sans'})
yr=lambda t:2010+np.asarray(t)/365.25; E=pd.read_csv('example_stars.csv'); fig=plt.figure(figsize=(10.4,10.6)); gs=fig.add_gridspec(3,1,height_ratios=[1,1,1.12],hspace=.42,left=.085,right=.985,top=.925,bottom=.095)
for n,(s,title,lim) in enumerate(((4505412210968985856,'Listed at 823 days: ZTF follows the wave until 2020, then not',(.155,-.155)),(188532983939886976,'Listed at 200 days: ZTF sees slower changes instead',(.09,-.135)))):
    a=fig.add_subplot(gs[n]); x=E[E.source_id==s]; g=x[x.survey=='Gaia']; f=gaia_wave(g.t,g.mag,S[S.source_id==s].period_d.iloc[0]); c=np.median(g.mag); tt=np.linspace(1650,5800,3000)
    a.axvspan(yr(f['end']),2026.2,color='#f3f3f1',lw=0,zorder=0)
    for (b,o),y in x[x.survey=='ZTF'].groupby(['band','ztf_object']):
        k=(y.t<=f['end']).to_numpy(); t,m=y.t.to_numpy(),y.mag.to_numpy()
        if k.sum()<15: continue
        # own zero of every ZTF object: median difference to Gaia visits within 15 days, else to the wave
        z=[np.median(m[k&(np.abs(t-u)<15)])-v for u,v in zip(g.t,g.mag-c) if (k&(np.abs(t-u)<15)).sum()>=2]; a.plot(yr(t),m-(np.median(z) if len(z)>3 else np.median(m[k]-value(f,t[k]))),'.',ms=3.2,color=COL[b],alpha=.55,mec='none',zorder=2)
    a.plot(yr(tt),value(f,tt),color=MUTE,lw=1.6,zorder=3); a.plot(yr(g.t),g.mag-c,'o',ms=5.2,color=COL['G'],mec='white',mew=.7,zorder=4)
    a.set_xlim(2014.4,2026.2); a.set_ylim(*lim); a.set_ylabel('Fainter   [mag]   brighter'); a.set_title(title,loc='left',fontsize=12.5,fontweight='bold'); a.grid(axis='y',color='#e8e8e6',lw=.8); a.set_axisbelow(True); [a.spines[q].set_visible(False) for q in ('top','right')]
    if n==0:
        a.text(yr(f['end'])+.07,lim[0]*.93,'after the last Gaia visit in DR4',color=MUTE,fontsize=10.5,va='bottom'); h=[Line2D([],[],marker='o',ls='',color=COL['G'],ms=6),Line2D([],[],color=MUTE,lw=1.6),Line2D([],[],marker='o',ls='',color=COL['g'],ms=5),Line2D([],[],marker='o',ls='',color=COL['r'],ms=5)]; fig.legend(h,['Gaia visits','wave at the listed period, fitted to Gaia','ZTF green light','ZTF red light'],loc='upper left',bbox_to_anchor=(.075,.995),ncol=4,frameon=False,handletextpad=.5,columnspacing=1.6)
a=fig.add_subplot(gs[2]); m=S[S['sample']=='main']; X=0; tk=[]; a.axhline(0,color='#999999',lw=1); a.axhline(1,color='#999999',lw=1)
for name,p in E_GROUPS[1:]:
    for i,w in enumerate('abc'):
        for k,mk,c,dx,ms in (('added','D','#a9a9a5',.2,6.5),('steady','s','#a9a9a5',.2,6.5),('star','o',INK,-.08,9)):
            u,e,_=weighted(m,k,w,p); a.errorbar(X+i+dx,u,e,fmt=mk,color=c,ms=ms,mfc='white' if k=='steady' else c,elinewidth=1.8 if k=='star' else 1.2,capsize=0,zorder=3)
            if k=='star': a.text(X+i-.2,u,f'{u:.2f}'.replace('-0.00','0.00'),ha='right',va='center',fontsize=11,bbox=dict(fc='white',ec='none',pad=1),zorder=2)
        tk.append((X+i,['both\nwatching','next\ntwo years','later, to\nOct 2025'][i]))
    a.text(X+1,1.42,{'190-330 d':'Listed at 190 to 330 days','400-600 d':'400 to 600 days','600-1430 d':'600 to 1,430 days'}[name],ha='center',fontsize=11.5,fontweight='bold'); X+=3.7
a.set_xticks([t for t,_ in tk],[l for _,l in tk]); a.set_ylim(-.28,1.38); a.set_xlim(-.75,X-.95); a.set_yticks([0,.5,1]); a.set_ylabel('Share of the wave in ZTF'); [a.spines[q].set_visible(False) for q in ('top','right')]
a.legend([Line2D([],[],marker='o',ls='',color=INK,ms=9),Line2D([],[],marker='D',ls='',color='#a9a9a5',ms=6.5),Line2D([],[],marker='s',ls='',color='#a9a9a5',mfc='white',ms=6.5)],['listed stars','same wave added to steady stars','steady stars'],loc='upper center',bbox_to_anchor=(.5,-.2),ncol=3,frameon=False)
fig.savefig('fig.png',dpi=140)
from PIL import Image; im=Image.open('fig.png').convert('RGB'); im.save(sys.argv[1] if len(sys.argv)>1 else 'figure.webp',quality=80,method=6); print(im.size)
