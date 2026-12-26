"""Diagnostic figure. The maps show response-model fits, not sky images."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
from astropy.timeseries import LombScargle
from pulse import stack,read_gaia,TIC_DR3,RED_DR3

def draw(series,freqs,a,lean,spatial,spatial_samples,out):
    plt.rcParams.update({'font.size':10.5,'font.family':'DejaVu Sans','axes.spines.right':False,
        'axes.spines.top':False,'text.color':'#152941','axes.labelcolor':'#253c56',
        'axes.edgecolor':'#91a2b5','xtick.color':'#3a526c','ytick.color':'#3a526c',
        'axes.titlelocation':'left','axes.titleweight':'bold'})
    fig=plt.figure(figsize=(10.4,9.3),facecolor='white')
    fig.text(.085,.957,'TIC 453557701  /  Two close frequencies in TESS data',weight='bold',size=16)
    fig.text(.085,.924,'21,313 accepted exposures in sectors 64 and 65    ·    200 s cadence    ·    sub-Nyquist interpretation',color='#466280')
    ax=fig.add_axes([.095,.63,.83,.244])
    g=np.arange(123.42,123.8201,.0005)
    for values,clr,txt in [(None,'#0e4f89','Pixel covariance fit'),(lean,'#c46928','Four control fields, bright core masked')]:
        t,y,e=stack(series,values)
        amp=np.sqrt(np.maximum(0,4/np.sum(e**-2)*LombScargle(t,y,e).power(g,normalization='psd',method='cython')))
        ax.plot(g,amp,color=clr,lw=1.9 if values is None else 1.55,alpha=.96,label=txt)
    for j,x in enumerate(freqs):
        ax.axvline(x,color='#475261',linestyle=(0,(3,3)),lw=.9,zorder=-1)
        ax.text(x+(.003 if j else -.003),1.685,f'{x:.4f}',ha='left' if j else 'right',size=10.5,weight='bold')
    ax.legend(loc='upper left',fontsize=9.2,frameon=False,handlelength=1.7)
    ax.set(xlim=(g[0],g[-1]),ylim=(0,1.85),ylabel='Semiamplitude (e⁻/s)',xlabel='Frequency (cycles per day)')
    ax.set_xticks(np.arange(123.45,123.81,.05))
    ax.ticklabel_format(style='plain',axis='x',useOffset=False)
    ax.grid(axis='y',color='#d9e2ec',lw=.7,zorder=-2)
    fig.text(.085,.533,'Where do the two signals fit best?',weight='bold',size=13)
    mesh=np.arange(-31.,31.1,.5)
    E,N=np.meshgrid(mesh,mesh)
    offsets=np.array([E.ravel(),N.ravel()]).T
    for i,(s,row) in enumerate(zip(series,spatial)):
        ax=fig.add_axes([.101+i*.429,.143,.368,.338])
        z=s.score_map(freqs,s.xy_from_offset(offsets)).reshape(E.shape)
        im=ax.imshow(z/row[7],origin='lower',extent=[-31.25,31.25,-31.25,31.25],vmin=0,vmax=1,cmap='magma',interpolation='bilinear')
        xy=read_gaia()
        for sid,p in xy.items():
            x,y=(np.array(p)-s.s0)*[3600*np.cos(np.deg2rad(s.s0[1])),3600]
            if sid==TIC_DR3:
                ax.plot(x,y,marker='+',color='#0b2133',markersize=11,mew=2.3,zorder=5)
            elif sid==RED_DR3:
                ax.plot(x,y,marker='D',mfc='none',mec='#78feff',ms=8,mew=1.6)
            else:
                ax.plot(x,y,marker='o',mfc='none',mec='white',ms=4,mew=.8,alpha=.72)
        ax.add_patch(Circle((row[1],row[2]),row[5],edgecolor='#441f49',ls='--',lw=1.25,fill=False))
        ax.text(.00,1.058,f'S{s.sec}   ·   Camera {s.cam}, CCD {s.ccd}',transform=ax.transAxes,color='#203c59',weight='bold',size=10.6,va='top')
        ax.text(.04,.048,f'Best position {row[3]:.1f}″ from target',transform=ax.transAxes,color='white',weight='bold',size=10)
        ax.set(xlim=(31,-31),ylim=(-31,31),xticks=[20,10,0,-10,-20],yticks=[-20,-10,0,10,20],xlabel='East offset (arcsec)')
        if i==0: ax.set_ylabel('North offset (arcsec)')
    cax=fig.add_axes([.898,.16,.013,.30])
    cb=fig.colorbar(im,cax=cax,ticks=[0,.25,.5,.75,1])
    cb.ax.tick_params(labelsize=9)
    cb.set_label('Fraction of peak fit score',size=9.5)
    handles=[Line2D([],[],marker='+',ms=10,mew=2,color='#0b2133',linestyle='none',label='TIC 453557701'),
             Line2D([],[],marker='D',ms=7,mew=1.5,color='#007e88',mfc='none',linestyle='none',label='Bright red neighbor'),
             Line2D([],[],marker='o',ms=5,mew=1,color='#788ca3',mfc='none',linestyle='none',label='Other Gaia DR3 stars'),
             Line2D([],[],color='#697681',linestyle='--',label='95% statistical radius')]
    fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(.5,.03),ncol=4,frameon=False,fontsize=9.4,handlelength=1.5,columnspacing=1.55)
    fig.text(.5,.015,'The source maps assume one position for both frequencies. Higher-frequency aliases remain possible.',ha='center',size=9.3,color='#466280')
    fig.savefig(out/'doublet.webp',format='webp',dpi=145,pil_kwargs={'quality':88,'method':6})
    plt.close(fig)
