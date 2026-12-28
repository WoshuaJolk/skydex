"""Draws the figure from the tables in this folder: python make_figure.py figure.webp (needs numpy, matplotlib, pillow)"""
import csv, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
H=os.path.dirname(os.path.abspath(__file__)); T=lambda n: list(csv.DictReader(open(os.path.join(H,n)))); f=lambda R,k: np.array([float(r[k]) for r in R])
INK,MUTE,GRID,FERMI,SWIFT,BOTH='#191919','#666666','#e4e4e4','#257de0','#f47230','#00b894'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.edgecolor':'#b5b5b5','axes.labelcolor':MUTE,'xtick.color':MUTE,'ytick.color':MUTE,'text.color':INK})
fig=plt.figure(figsize=(12,7.2),facecolor='white'); L=fig.add_gridspec(2,1,left=.06,right=.475,top=.885,bottom=.085,hspace=.42); R=fig.add_gridspec(3,1,left=.555,right=.985,top=.885,bottom=.085,hspace=.62)
D=T('curves.csv'); t=f(D,'seconds'); a=f(D,'fermi_251115A'); peak=a.max()
def curves(ax,other,label,title):
    b=f(D,other); e=f(D,other+'_error'); A=np.c_[b,np.ones(50)]; s,o=np.linalg.lstsq(A,a,rcond=None)[0]
    ax.fill_between(t,(b*s+o-e*s)/peak,(b*s+o+e*s)/peak,step='mid',color=SWIFT,alpha=.22,lw=0); ax.step(t,(b*s+o)/peak,where='mid',color=SWIFT,lw=2,label=label); ax.step(t,a/peak,where='mid',color=FERMI,lw=2,label='GRB 251115A, seen by Fermi')
    ax.set_title(title,loc='left',fontsize=12.5,fontweight='bold',pad=8); ax.legend(frameon=False,fontsize=10.5,loc='upper right'); ax.set_ylim(-.12,1.32); ax.set_xlim(-1.5,11.3); ax.set_ylabel('brightness (peak = 1)')
ax=fig.add_subplot(L[0]); curves(ax,'swift_251214B','GRB 251214B, seen by Swift','The pair: r = 0.97')
ax2=fig.add_subplot(L[1]); curves(ax2,'swift_111103A','GRB 111103A, seen by Swift','Best of 1,656 other Swift bursts: r = 0.90'); ax2.set_xlabel('seconds')
grb={r['burst'] for r in T('fermi_bursts.csv') if r['class']=='GRB'}-{'bn251115139','bn251214377'}
S=f([r for r in T('swift_scores.csv') if r['grb']!='251214B'],'r256'); F=f([r for r in T('fermi_scores.csv') if r['burst'] in grb],'r256'); Q=T('same_burst.csv'); q=f(Q,'r256')[np.sqrt(f(Q,'signal_swift')*f(Q,'signal_fermi'))>=.9662]
bins=np.arange(.2,1.0001,.02); axes=[]
for i,(v,c,title) in enumerate(((S,SWIFT,'GRB 251115A against 1,656 other Swift bursts'),(F,FERMI,'GRB 251214B against 4,173 other Fermi bursts'),(q,BOTH,'103 bright bursts, each seen by both spacecraft'))):
    x=fig.add_subplot(R[i]); axes.append(x); x.hist(v,bins,color=c,rwidth=.86); x.axvline(.966,color=INK,lw=1.5,ls=(0,(4,2))); x.set_xlim(.2,1.005); x.set_xticks(np.arange(.3,1.01,.1)); x.set_title(title,loc='left',fontsize=12.5,fontweight='bold',pad=8); x.set_ylabel('bursts'); y=x.get_ylim()[1]
    if i<2: x.annotate('best: 0.90',(v.max(),0),(v.max()-.012,y*.36),ha='center',fontsize=10.5,color=INK,arrowprops=dict(arrowstyle='-',color=MUTE,lw=1)); x.text(.957,y*.86,'the pair: 0.97',ha='right',fontsize=10.5)
    else: x.text(.955,y*.80,'the pair: 0.97',ha='right',fontsize=10.5)
axes[-1].set_xlabel('r in steps of 0.256 s (1 = same shape)')
for x in [ax,ax2]+axes:
    x.spines[['top','right']].set_visible(False); x.grid(axis='y',color=GRID,lw=.8); x.set_axisbelow(True); x.tick_params(length=0)
fig.text(.06,.955,'No unrelated burst matches as well as the claimed lensed pair',fontsize=15,fontweight='bold')
out=sys.argv[1] if len(sys.argv)>1 else 'figure.webp'; fig.savefig(out.rsplit('.',1)[0]+'.png',dpi=115)
from PIL import Image
Image.open(out.rsplit('.',1)[0]+'.png').convert('RGB').save(out,quality=86,method=6); os.remove(out.rsplit('.',1)[0]+'.png')
