"""Draws the figure from the tables beside it. usage: python make_figure.py out.webp (needs numpy, matplotlib, pillow)"""
import io,sys,numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
import check as K
INK,SOFT,GRID,BLUE,ORANGE,PALE='#191919','#666666','#e6e6e6','#257de0','#f47230','#a9a9a9'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.edgecolor':'#bbbbbb','axes.labelcolor':INK,'xtick.color':SOFT,'ytick.color':SOFT,'text.color':INK,'axes.linewidth':.8})
fig=plt.figure(figsize=(11.6,6.3),dpi=125); G=fig.add_gridspec(2,2,width_ratios=(1.42,1),left=.065,right=.98,top=.79,bottom=.1,wspace=.24,hspace=.5); A=fig.add_subplot(G[:,0]); P=[fig.add_subplot(G[i,1]) for i in(0,1)]
R=K.rd('results.csv'); f=K.fl; strong={'KIC 10724533','KIC 6615041','KIC 3936357','KIC 2708156','TIC 284800646','TIC 353990339','TIC 357034252'}
one={'TIC 229651225','TIC 377251803','TIC 219900027','TIC 233742729'}   # check.py: seen by period and size, not by date and shape
s=[r for r in R if r['verdict']=='seen' and r['star'] not in one]; h=[r for r in R if r['star'] in one]; e=[r for r in R if r['verdict']=='excluded']; x=lambda L: [f(r['smallest_motion_dark_mas']) for r in L]
g=np.array([.05,20]); A.plot(g,g,color=SOFT,lw=1.4,dashes=(6,4),zorder=1); A.plot(x(s),[f(r['size_mas']) for r in s],'o',ms=7.5,mfc=BLUE,mec='white',mew=1.1,zorder=3,label=f'motion seen as claimed: its size ({len(s)})'); A.plot(x(h),[f(r['size_mas']) for r in h],'o',ms=6.5,mfc='white',mec=BLUE,mew=1.6,zorder=3,label=f'right period and size only ({len(h)})')
w=[r for r in e if r['star'] not in strong]; q=[r for r in e if r['star'] in strong]
A.plot(x(q),[f(r['largest_allowed_mas']) for r in q],'v',ms=9.5,mfc=ORANGE,mec='white',mew=1.1,zorder=5,label=f'not seen: largest size the visits allow, clearest cases ({len(q)})'); A.plot(x(w),[f(r['largest_allowed_mas']) for r in w],'v',ms=7.5,mfc='white',mec=ORANGE,mew=1.6,zorder=4,label=f'the same, less clear cases ({len(w)})')
A.set_xscale('log'); A.set_yscale('log'); A.set_xlim(.06,12); A.set_ylim(.03,16)
for a in(A.xaxis,A.yaxis): a.set_ticks((.1,1,10)); a.set_ticklabels(('0.1','1','10')); a.set_minor_formatter(plt.NullFormatter())
A.set_xlabel('smallest motion the published orbit demands, third star dark (mas)'); A.set_ylabel('motion on the sky, Gaia DR4 (mas)',labelpad=2); r=[r for r in q if r['star']=='KIC 10724533'][0]; A.annotate('KIC 10724533',(f(r['smallest_motion_dark_mas']),f(r['largest_allowed_mas'])),(1.25,.05),fontsize=10.5,va='center',arrowprops=dict(arrowstyle='-',color=SOFT,lw=.9,shrinkA=2,shrinkB=5)); A.text(4.6,5.6,'as demanded',rotation=43,ha='center',va='center',fontsize=10,color=SOFT)
for ax,n,c,t in((P[0],'KIC 10727655',BLUE,'claimed and seen'),(P[1],'KIC 10724533',ORANGE,'claimed, not seen')):
    c0=[c for c in K.C if c['star']==n][0]; S=K.Star(n); z,m=K.published(S,c0,f(c0['parallax_mas'])); k=S.ok; ax.plot((-1.5,1.5),(-1.5,1.5),color=SOFT,lw=1.4,dashes=(6,4),zorder=1); ax.errorbar(z[k],m[k],S.e[k],fmt='none',ecolor=c,alpha=.45,elinewidth=1,zorder=2); ax.plot(z[k],m[k],'o',ms=5.5,mfc=c,mec='white',mew=.8,zorder=3); print(n,'visits',k.sum(),'shift expected',z[k].min(),z[k].max(),'measured',m[k].min(),m[k].max(),'scatter',K.rms(S,m),'around the published orbit',K.rms(S,m-z))
    l=1.3; ax.set_xlim(-l,l); ax.set_ylim(-l,l); ax.set_xticks((-1,0,1)); ax.set_yticks((-1,0,1)); ax.set_ylabel('shift, measured (mas)',labelpad=0); ax.set_title(f'{n}: {t}',loc='left',fontsize=11.5,fontweight='bold')
P[1].set_xlabel('shift of each visit, from the published orbit (mas)')
A.set_title('Eclipse clocks against the sky',loc='left',fontsize=13,fontweight='bold',pad=68); A.legend(loc='lower left',bbox_to_anchor=(-.02,.995),frameon=False,fontsize=9.8,handletextpad=.2,labelspacing=.25,borderaxespad=0)
for ax in(A,*P): ax.grid(color=GRID,lw=.8,zorder=0); ax.set_axisbelow(True); [ax.spines[i].set_visible(False) for i in('top','right')]
b=io.BytesIO(); fig.savefig(b,facecolor='white'); Image.open(b).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else 'figure.webp',quality=88,method=6)
