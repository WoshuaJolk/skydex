"""Draws the figure: python make_figure.py out.webp (needs numpy, matplotlib, pillow)"""
import sys,io,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
from check_waves import *
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.5}); INK,GR='#191919','#666666'; CO={'G':'#257de0','gr':'#f47230'}; D=read('epochs.csv'); fig,ax=plt.subplots(2,3,figsize=(10,6.2),sharex=True)
for a,(s,p) in zip(ax.flat,P.items()):
    B=D[s]; f=refine(B,86400/p)[0]; z=wave(*fit(pick(B,'gr'),[f])[1:])[2]; A=wave(*fit(B,[f])[1:]); u=np.linspace(-.5,1.5,400); a.plot(u,A[0]/10*np.cos(2*np.pi*(u-turn(A[2]-z))),color='#b5b5b5',lw=2,zorder=1)
    for b,mk,dx in (('G','o',-.012),('gr','s',.012)):
        t,m,w=(np.concatenate([v[k] for v in pick(B,b).values()]) for k in range(3)); h=(f*t-z)%1; n=8 if b=='G' else 10
        for k in range(n):
            q=(h*n).astype(int)==k; y=-100*(w[q]*m[q]).sum()/w[q].sum(); e=100/np.sqrt(w[q].sum())
            for c in (-1,0,1):
                x=(k+.5)/n+c+dx
                if -.5<x<1.5: a.errorbar(x,y,e,fmt=mk,ms=5.5,color=CO[b],mec='white',mew=.8,elinewidth=1.3,zorder=3)
    a.set_title(f'{s}   {86400/f:.2f} s'+(', not counted' if s==NOT_COUNTED else ''),fontsize=10.5,color=INK,loc='left'); a.set_xlim(-.5,1.5); a.axhline(0,color='#e4e4e4',lw=.8,zorder=0); [a.spines[k].set_visible(False) for k in ('top','right')]; [a.spines[k].set_color('#b5b5b5') for k in ('left','bottom')]; a.tick_params(colors=GR); a.set_xticks([-.5,0,.5,1,1.5])
[a.set_xlabel('cycles after the maximum in ZTF',color=GR) for a in ax[1]]; [a.set_ylabel('brightness change (0.01 mag)',color=GR) for a in ax[:,0]]
H=[plt.Line2D([],[],marker='o',ls='',color=CO['G'],ms=6,label='Gaia, 2014 to 2020'),plt.Line2D([],[],marker='s',ls='',color=CO['gr'],ms=6,label='ZTF green and red, 2018 to 2025'),plt.Line2D([],[],color='#b5b5b5',lw=2,label='one wave fitted to both')]
fig.legend(handles=H,loc='upper center',ncol=3,frameon=False,labelcolor=INK,fontsize=10); fig.tight_layout(rect=(0,0,1,.95)); b=io.BytesIO(); fig.savefig(b,dpi=150,facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1],quality=88)
