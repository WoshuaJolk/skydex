from claims import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from PIL import Image
navy,blue,orange='#172e47','#017b84','#bb4920'
plt.rcParams.update({'font.size':11,'axes.titlesize':13,'axes.titleweight':'bold','axes.titlepad':12,'text.color':navy,'axes.labelcolor':navy,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#a6b3bf','axes.axisbelow':True})
def build(r,scan):
    def save(name):
        for ax in fig.axes:ax.grid(alpha=.19)
        fig.savefig(root/(name+'.png'),dpi=135)
        Image.open(root/(name+'.png')).convert('RGB').save(root/(name+'.webp'),quality=91)
        plt.close(fig)
    fig,(a,b)=plt.subplots(2,1,figsize=(9,5.6),sharex=True,height_ratios=[3,1],layout='constrained')
    x,y,m,e=np.array(r['points']).T
    a.set_title('TIC 336601627.01   /   Five-sector transit',loc='left')
    a.errorbar(x,y,e,fmt='o',ms=4,color=blue,elinewidth=1,label='6 min bins')
    a.plot(x,m,color=orange,lw=2.4,label='Integrated fit')
    a.legend(ncol=2,loc='lower right',frameon=False)
    a.set(ylim=(min(y-e)-200,max(y+e)+40),ylabel='Relative flux (ppm)')
    b.axhline(0,color=orange)
    b.errorbar(x,y-m,e,fmt='.',color=navy,elinewidth=1)
    b.set(xlabel='Hours from mid-transit',ylabel='Residual\n(ppm)')
    save('transit')
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.3),layout='constrained')
    rows=[(k,r['checks'][k]) for k in ('4','31','70','71','109')] + [('109c',r['s109_clean']),('odd',r['checks']['odd']),('even',r['checks']['even'])]
    for i,(key,v) in enumerate(rows):
        col=orange if key in ('109','109c') else blue if key.isdigit() else navy
        a.errorbar(v['ppm'],i,xerr=v['err'],fmt='s' if key=='109c' else 'o',color=col,capsize=4)
    a.axvline(Q['dep'],color=navy,ls=':',label='Hunt BLS depth (444 ppm)')
    a.set(yticks=range(8),yticklabels=['S4','S31','S70','S71','S109 (all 14, TESSCut)','S109 (excl. cyc 1966)','Odd','Even'],xlabel='Depth (ppm)',title='Sector and parity checks',ylim=(8.6,-.65))
    a.legend(loc='lower right',frameon=False,fontsize=9)
    u,z=scan;j=(u>1.5*d/P)&(u<1-1.5*d/P)
    b.plot(u[j],z[j],color=blue)
    b.axvline(.5,color=orange,ls='--',label='Phase 0.5')
    b.axhline(0,color=navy,lw=.7)
    b.set(title='Hunt outside primary transit',xlabel='Orbital phase',ylabel='Box signal-to-noise',ylim=(-4,3))
    b.legend(frameon=False)
    save('checks')
    fig,(a,b)=plt.subplots(1,2,figsize=(10,5.6),layout='constrained')
    for ax in a,b:
        ax.set_aspect('equal')
        ax.set(xlabel='East offset (arcsec)',ylabel='North offset (arcsec)')
        ax.scatter(0,0,marker='*',s=180,color=orange,zorder=5)
    for s,x,y,h,k in E['centers']:
        a.errorbar(x,y,xerr=h,yerr=k,fmt='o',color=blue,alpha=.76)
        a.annotate(f'S{int(s)}',(x,y),xytext=(-25,5) if s==4 else (5,5),textcoords='offset points',fontsize=9)
    l=E['location']
    a.add_patch(Ellipse(l['dip_EN'],*np.multiply(2,l['err']),facecolor='none',edgecolor=orange,lw=2,label='Joint 1σ axes'))
    a.set(title='Difference-image positions',xlim=(13,-13),ylim=(-13,13))
    a.legend(loc='lower left',frameon=False,fontsize=9)
    x,y,g=field().T
    b.scatter(x[1:],y[1:],s=10+110*10**(-.15*(g[1:]-12)),color=blue)
    b.add_patch(plt.Circle((0,0),28,fill=False,ls='--',ec=navy))
    b.annotate(f'G {g[1]:.2f}',(x[1],y[1]),xytext=(8,-12),textcoords='offset points')
    b.set(title='Gaia DR4   /   28″ radius',xlim=(65,-65),ylim=(-65,65))
    save('field')
if __name__=='__main__':build(*solve(load()))

