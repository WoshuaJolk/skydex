"""Diagnostic figure using only TESS difference counts and ZTF archive imaging."""
from photometry import *
out=base
media=base.parents[1]/'assets'/base.name
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from matplotlib.ticker import FixedLocator,FixedFormatter,NullLocator
navy='#08131e';txt='#e8eeed';soft='#94aabb';aqua='#5ed6d2';amber='#f5b461';grid='#27394a'
def xy(ra,de,width,res):
    y,x=np.indices((res,res))
    v=de-(y-(res-1)/2.)*width/(res*3600.)
    u=ra-(x-(res-1)/2.)*width/(res*3600.*np.cos(np.deg2rad(de)))
    return u,v
def run():
    pos=pd.read_csv(out/'position.csv').iloc[0]
    stars=pd.read_csv(out/'stars.csv')
    adjust=stars.loc[stars.ok&(stars.k==0)&(stars.kind=='neighbors'),['dx','dy']].mean().to_numpy()
    k,f=frame_data();a=meta;c=int(np.where(k==0)[0][0])
    ra1,de1=xy(pos.ra,pos.dec,180.,220)
    u,v=wcs.all_world2pix(ra1,de1,0);u+=adjust[0]-a['x0'];v+=adjust[1]-a['y0']
    ref=np.mean(f[c-12:c-2],axis=0,dtype=float)
    fig=plt.figure(figsize=(10,8),dpi=125,facecolor=navy)
    fig.text(.048,.932,'GRB 250118B',color=txt,fontsize=23,weight=600)
    fig.text(.401,.936,'Candidate optical counterpart',color=amber,fontsize=15)
    fig.text(.953,.936,'18 JAN 2025',ha='right',color=soft,fontsize=12,family='monospace')
    cmap=LinearSegmentedColormap.from_list('signed',['#5a9fcc','#204665','#020911','#842839','#ee7746','#ffd278','#fffcdb'])
    for i,(left,right,label) in enumerate([(-2,-1,'Before'),(0,0,'Burst frame'),(1,1,'Next frame'),(2,4,'4 – 14 min'),(5,9,'14 – 31 min')]):
        ax=fig.add_axes([.047+.183*i,.655,.172,.215])
        frame=f[c+left:c+right+1].mean(0,dtype=float)-ref
        sky=map_coordinates(frame,[v,u],order=1)
        b=np.arcsinh((sky-np.median(sky))/4.)
        ax.imshow(b,origin='upper',cmap=cmap,vmin=-1.60,vmax=3.2)
        ax.set_xticks([]);ax.set_yticks([])
        for sp in ax.spines.values():sp.set_color(grid)
        ax.text(.5,-.16,label,ha='center',color=txt,transform=ax.transAxes,fontsize=12)
    fig.text(.048,.565,'TESS differences  ·  180″ fields  ·  warm colors show excess flux at a fixed scale',color=soft,fontsize=12)
    ax=fig.add_axes([.104,.134,.487,.362],facecolor=navy)
    ax.set_xscale('symlog',linthresh=1.);ax.set_yscale('symlog',linthresh=5.)
    ax.set_xlim(-2.8,820);ax.set_ylim(-6.,500.)
    q=pd.read_csv(out/'curve.csv');q=q[(q.method=='prf')&(q.subset=='all')]
    for i,r in enumerate(q.itertuples()):
        dt=(r.s+r.u)/120.;dx=(r.u-r.s)/120.
        ax.errorbar([dt],[r.rate],xerr=[dx],yerr=[r.error],ls='none',fmt='D' if i==0 else 'o',mec=navy,c=amber if i==0 else aqua,mew=.5,ms=7.3,capsize=2,zorder=4)
    model=pd.read_csv(out/'decays.csv').iloc[0]
    t=np.geomspace(1.15,600.,130)
    ax.plot(t,model.amplitude*(t/5.)**(-model.index_or_tau),'--',color=soft,lw=1.5)
    ax.text(.135,.56,'Later fit',color=soft,fontsize=11,transform=ax.transAxes)
    ax.text(.135,.461,r'$F \propto t^{-1.00}$',color=txt,fontsize=13,transform=ax.transAxes)
    ax.set_axisbelow(True);ax.grid(True,c=grid,lw=.7)
    for sp in ax.spines.values():sp.set_visible(False)
    ax.tick_params(labelsize=10.5,colors=soft,length=0,pad=6)
    for axis,vals in [(ax.xaxis,[-2,0,1,5,20,100,500]),(ax.yaxis,[-5,0,5,20,100,300])]:
        axis.set_major_locator(FixedLocator(vals));axis.set_major_formatter(FixedFormatter([str(x) for x in vals]));axis.set_minor_locator(NullLocator())
    ax.set_xlabel('Minutes from trigger',labelpad=9,color=txt,fontsize=13)
    ax.set_ylabel('Optical rate  (e⁻/s)',labelpad=4,color=txt,fontsize=12)
    b=fig.add_axes([.65,.121,.30,.375])
    r0,d0=xy(pos.ra,pos.dec,72.,360)
    image=np.loadtxt(base/'before-r.csv',delimiter=',')
    x,y=WCS(fits.Header.fromtextfile(base/'before-wcs.txt')).all_world2pix(r0,d0,0)
    plate=map_coordinates(image,[y,x],order=1)
    s=mad(plate);z=np.arcsinh(np.maximum((plate-np.median(plate))/s+.5,0.)/2.)
    b.imshow(z,cmap=LinearSegmentedColormap.from_list('ztf',['#070f19','#244364','#7497b0','#f0ede7']),vmin=0,vmax=np.percentile(z,99.7),extent=[36,-36,-36,36],origin='upper')
    b.set_xticks([]);b.set_yticks([])
    b.add_patch(plt.Circle((0.,0.),3.,fill=False,ec=amber,lw=1.6))
    b.plot([31.,21.],[-29,-29],color=txt,lw=1.8)
    b.text(26.,-25.,'10″',color=txt,fontsize=10,ha='center')
    for sp in b.spines.values():sp.set_color(grid)
    fig.text(.651,.51,'ZTF r  ·  20.6 h earlier',color=txt,fontsize=12)
    fig.text(.65,.080,'3″ search circle, N up and E left',color=amber,fontsize=10)
    fig.text(.65,.048,'ZTF / Caltech / IPAC',color=soft,fontsize=10)
    fig.canvas.draw()
    im=Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:,:,:3])
    im.save(media/'diagnostic.webp','WEBP',quality=90,method=6)

def blink():
    pos=load('position.csv').iloc[0]
    stars=load('stars.csv')
    adjust=stars.loc[stars.ok&(stars.k==0)&(stars.kind=='neighbors'),['dx','dy']].mean().to_numpy()
    k,f=frame_data()
    ra,de=xy(pos.ra,pos.dec,124.,512)
    u,v=wcs.all_world2pix(ra,de,0)
    u+=adjust[0]-meta['x0']
    v+=adjust[1]-meta['y0']
    image=np.loadtxt(base/'before-r.csv',delimiter=',')
    x,y=WCS(fits.Header.fromtextfile(base/'before-wcs.txt')).all_world2pix(ra,de,0)
    plate=map_coordinates(image,[y,x],order=1)
    s=mad(plate)
    z=np.arcsinh(np.maximum((plate-np.median(plate))/s+.5,0.)/2.)
    colors=LinearSegmentedColormap.from_list('ztf',['#040919','#1d3046','#5580a3','#c3d6df','#fffef0'])
    under=colors(np.clip(z/np.percentile(z,99.96),0,1))[:,:,:3]
    warm=LinearSegmentedColormap.from_list('excess',['#000000','#581519','#db3a22','#ff9f4e','#ffffcc'])
    cool=LinearSegmentedColormap.from_list('deficit',['#000000','#23567e','#76bcff'])
    ref=f[(k>=-12)&(k<=-3)].mean(0,dtype=float)
    for name,l,h in [('trigger',0,0),('next',1,1),('third',2,2),('fade',3,4),('later',5,9),('before',-2,-1)]:
        a=f[(k>=l)&(k<=h)].mean(0,dtype=float)-ref
        b=map_coordinates(a,[v,u],order=1)
        z=np.arcsinh((b-np.median(b))/5.)/np.arcsinh(47./5.)
        over=warm(np.clip(z,0.,1.)**1.55)[:,:,:3]+cool(np.clip(-z,0.,1.)**1.55)[:,:,:3]
        rgb=under+(1.-under)*over
        Image.fromarray(np.rint(rgb*255).astype(np.uint8)).save(media/(name+'.webp'),'WEBP',quality=87,method=6)
if __name__=='__main__':run();blink()
