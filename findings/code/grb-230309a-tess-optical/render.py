"""Render a signed TESS difference blink and a GRB light curve.

The Legacy Surveys sky is a fixed high-resolution reference. Only the
TESS residual layer varies. The independent chart shows TESS alone.
There is no artist's impression or synthetic optical point in these images.
"""
from photometry import *
from scipy.ndimage import map_coordinates
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import FixedLocator,FixedFormatter,NullLocator
import argparse,warnings
assets=base.parents[1]/'assets'/base.name
position=load('centroids.csv').iloc[0]
angle=302.
# First frame is the integration containing the burst. The sequence ends
# with blank pre-event data, immediately before the animation repeats.
epochs=[(0,0,'trigger'),(1,1,'next'),(2,2,'third'),(3,4,'ten-minutes'),
        (5,9,'twenty-minutes'),(-2,-1,'before')]
credit='Legacy Surveys / D. Lang (Perimeter Institute)'
def save(path,rgb,quality=92):
    im=Image.fromarray(np.uint8(np.clip(rgb,0.,1.)*255.+.5))
    if im.size==(512,512):
        # The Sky Viewer requests this exact visible attribution.
        from matplotlib.font_manager import findfont
        draw=ImageDraw.Draw(im)
        font=ImageFont.truetype(findfont('DejaVu Sans'),14)
        label=('Sky  ·  ' if path.name=='legacy-field.webp' else 'TESS  +  ')+credit
        draw.rectangle((0,486,511,511),fill='#08131d')
        draw.text((256,499),label,anchor='mm',fill='#e0ecf4',font=font)
    for q in range(quality,62,-3):
        im.save(path,'WEBP',quality=q,method=6)
        if path.stat().st_size<148000:return
    raise ValueError('Unexpected figure size')
def colors(z,pal):
    return LinearSegmentedColormap.from_list('photometry',pal,512)(np.clip(z,0.,1.))[:,:,:3]
def coordinates(size):
    # N up, E left. The first order tangent-plane approximation contributes
    # under 0.3 arcsec at the outer edges of this five-arcminute image.
    y,x=np.indices((size,size))
    a=(x-(size-1)/2.)*angle/(size*3600.)
    b=(y-(size-1)/2.)*angle/(size*3600.)
    return position.ra-a/np.cos(np.deg2rad(position.dec)),position.dec-b
def reference(image,dest):
    with warnings.catch_warnings(),fits.open(image) as h:
        warnings.simplefilter('ignore')
        sky=h[0].data.astype(float)
        check(h[0].header['BANDS']=='grz','Legacy Survey image bands')
        w=WCS(h[0].header).celestial
    ra,de=coordinates(512)
    u,v=w.all_world2pix(ra,de,0)
    image=np.stack([map_coordinates(sky[j],[v,u],order=1)*w for j,w in [(2,.6),(1,1.),(0,1.5)]],axis=-1)
    mean=np.mean(image,axis=-1)
    level=np.arcsinh(np.maximum(mean,0.)/.0025)/np.arcsinh(.55/.0025)
    ratio=np.maximum(image,0.)/(mean[:,:,None].clip(min=.006))
    tone=(.53*ratio+.47)*level[:,:,None]*np.array([.76,.89,1.02])
    save(dest,np.clip(tone+np.array([.018,.027,.064]),0.,1.))
def difference(image,ref):
    y,x=np.indices(ref.shape)
    x=x+meta['x0']-800;y=y+meta['y0']-1660
    gy,gx=np.gradient(ref)
    X=np.column_stack([m.ravel() for m in (np.ones_like(x),x,y,ref-np.median(ref),gx,gy)])
    use=(np.hypot(x,y).ravel()>=4.)&np.isfinite(ref.ravel())
    good=use.copy();f=(image-ref).ravel();e=np.sqrt(.54+np.maximum(ref.ravel(),0.)/158.4)
    for j in range(4):
        a=np.linalg.lstsq(X[good]/e[good,None],f[good]/e[good],rcond=1.e-8)[0]
        dr=f-X@a
        good=use&(abs(dr)<3.5*e)
    return dr.reshape(ref.shape)
def stamps():
    k,f=frame_data()
    ref=np.median(f[(k>=-12)&(k<=-3)].astype(float),axis=0)
    return {name:difference(f[(k>=lo)&(k<=hi)].mean(0,dtype=float),ref) for lo,hi,name in epochs}
def residual(stamp,size):
    ra,de=coordinates(size)
    x,y=detector.all_world2pix(ra,de,0)
    x=x-meta['x0']+position.dx;y=y-meta['y0']+position.dy
    scalar=map_coordinates(stamp,[y,x],order=1)
    signal=np.clip(np.arcsinh(np.abs(scalar)/2.6)/np.arcsinh(29./2.6),0.,1.)**1.68
    warm=colors(signal,['#000000','#58243b','#d44537','#ffb453','#fff5c6'])
    cool=colors(signal,['#000000','#17395a','#2e76b0','#66e1ef','#e1f6ff'])
    return np.where((scalar>=0.)[:,:,None],warm,cool)
def blink():
    legacy=np.asarray(Image.open(assets/'legacy-field.webp').convert('RGB'),dtype=float)/255.
    for label,image in stamps().items():
        overlay=residual(image,512)
        save(assets/(label+'.webp'),legacy+(1.-legacy)*overlay,quality=89)
navy='#09131e';bone='#f0f4ef';soft='#9eafbd';cyan='#74dfda';amber='#ffc478';grid='#26394a'
def export(fig,name):
    fig.canvas.draw()
    rgb=np.asarray(fig.canvas.buffer_rgba())[:,:,:3].astype(float)/255.
    save(assets/(name+'.webp'),rgb,quality=94)
    plt.close(fig)
def chart():
    m=load('rates.csv')
    p=m[(m.method=='prf')&(m.calibration=='all')]
    models=load('model-tests.csv')
    fit=models[(models.method=='prf')&(models.calibration=='all')&(models['shape']=='power')].iloc[0]
    fig=plt.figure(figsize=(8,8),dpi=135,facecolor=navy)
    fig.text(.07,.932,'GRB 230309A',color=bone,fontsize=23,weight=600)
    fig.text(.935,.935,'TESS  /  09 MAR 2023',color=soft,ha='right',fontsize=12,family='monospace')
    images=stamps()
    for j,(n,label) in enumerate([('before','Before'),('trigger','Burst frame'),('next','Next frame')]):
        a=fig.add_axes([.07+j*.293,.608,.27,.262])
        z=residual(images[n],256)
        a.imshow(np.maximum(z,np.array([.012,.024,.044])),interpolation='nearest')
        a.set_xticks([]);a.set_yticks([])
        for s in a.spines.values():s.set_color(grid)
        a.text(.5,-.145,label,transform=a.transAxes,color=bone,ha='center',fontsize=13)
    ax=fig.add_axes([.155,.131,.765,.361],facecolor=navy)
    ax.set_xscale('log');ax.set_yscale('log')
    ax.set_xlim(.91,760.);ax.set_ylim(1.05,170.)
    ax.tick_params(colors=soft,labelsize=12,length=0,pad=8)
    for s in ax.spines.values():s.set_visible(False)
    ax.xaxis.set_major_locator(FixedLocator([1.,3.,10.,30.,100.,300.,600.]))
    ax.xaxis.set_major_formatter(FixedFormatter(['1','3','10','30','100','300','600']))
    ax.yaxis.set_major_locator(FixedLocator([2.,5.,10.,20.,50.,100.]))
    ax.yaxis.set_major_formatter(FixedFormatter(['2','5','10','20','50','100']))
    ax.xaxis.set_minor_locator(NullLocator());ax.yaxis.set_minor_locator(NullLocator())
    ax.set_axisbelow(True);ax.grid(True,c=grid,lw=.8)
    ax.set_ylabel('Optical rate  (e⁻/s)',fontsize=13,color=bone,labelpad=7)
    ax.set_xlabel('Minutes after trigger',fontsize=14,color=bone,labelpad=12)
    ax.errorbar(p.dt.iloc[1:]/60.,p.rate.iloc[1:],yerr=p.scatter.iloc[1:],
      xerr=np.vstack([p.dt.iloc[1:]-p.start.iloc[1:],p.stop.iloc[1:]-p.dt.iloc[1:]])/60.,
      c=cyan,fmt='o',mec=navy,mew=.8,ms=7.8,elinewidth=1.4,capsize=2.5,zorder=3)
    ax.errorbar([p.dt.iloc[0]/60.],[p.rate.iloc[0]],yerr=[p.scatter.iloc[0]],c=amber,fmt='D',ms=8,mec=navy,mew=.7,zorder=5)
    xx=np.geomspace(3.2,600.,250)
    ax.plot(xx,fit.amplitude*(xx/5.)**(-fit.index_or_tau),lw=1.9,color=soft,ls=(0,(4,3)))
    ax.text(.49,.84,r'Later fit  $F \propto t^{-0.72}$',transform=ax.transAxes,color=soft,fontsize=14)
    ax.annotate('Burst frame', (p.dt.iloc[0]/60.,p.rate.iloc[0]), xytext=(12,-1), textcoords='offset points', va='center', color=amber,fontsize=11)
    export(fig,'light-curve')
def localization():
    # Preserve the original HEALPix pixels on a local angular grid.
    nside=2048
    m=load('ipn.csv')
    reference=load('notices.csv');d=reference[reference.grb==g].iloc[0]
    xx=np.linspace(-35.,35.,320);yy=np.linspace(-97.,97.,840)
    x,y=np.meshgrid(xx,yy)
    def east(a,b):return 60.*(a-d.ra0)*np.cos(np.deg2rad(b))
    def north(b):return 60.*(b-d.dec0)
    dec=d.dec0+y/60.;ra=d.ra0+x/(60.*np.cos(np.deg2rad(dec)))
    z=np.sin(np.deg2rad(dec));t=ra/90.;v=t-np.floor(t)
    check(np.max(z)<-2./3.,'Expected map in south polar cap')
    rho=nside*np.sqrt(3.*(1.-abs(z)))
    radius=1+np.floor(v*rho).astype(int)+np.floor((1.-v)*rho).astype(int)
    idx=12*nside*nside-2*radius*(radius+1)+np.floor(t*radius).astype(int)
    values=m.set_index('pixel').probability.reindex(idx.ravel(),fill_value=0.).to_numpy().reshape(idx.shape)
    p=values/m.probability.max()
    fig=plt.figure(figsize=(9,7.5),dpi=120,facecolor=navy)
    fig.text(.066,.918,'Where the optical signal falls',color=bone,fontsize=21,weight=600)
    left=fig.add_axes([.09,.15,.255,.68],facecolor='#050d15')
    colors=LinearSegmentedColormap.from_list('localization',[navy,'#244b76','#3bafbe','#c5fff8'])
    left.pcolormesh(x,y,p**.35,cmap=colors,shading='nearest',vmin=0.,vmax=1.)
    ra=np.array([d.ra1,d.ra2,d.ra3,d.ra4,d.ra1])
    de=np.array([d.dec1,d.dec2,d.dec3,d.dec4,d.dec1])
    left.plot(east(ra,de),north(de),c=soft,lw=.8)
    left.scatter([east(position.ra,position.dec)],[north(position.dec)],s=150,facecolors='none',edgecolors=amber,lw=2)
    left.set_xlim(35,-35);left.set_ylim(-97,97);left.set_aspect('equal')
    left.set_title('IPN probability',color=bone,fontsize=13,pad=9)
    left.set_xlabel('East (arcmin)',color=soft,fontsize=11)
    left.set_ylabel('North (arcmin)',color=soft,fontsize=11)
    left.tick_params(labelsize=10,colors=soft);left.set_yticks([-90,-60,-30,0,30,60,90])
    for spine in left.spines.values():spine.set_color(grid)
    right=fig.add_axes([.408,.213,.538,.586])
    field=Image.open(assets/'legacy-field.webp').convert('RGB')
    image=np.asarray(field)[164:348,164:348]
    extent=angle*184./(2.*512.)
    right.imshow(image,extent=[extent,-extent,-extent,extent],origin='upper',interpolation='bilinear')
    right.set_xticks([]);right.set_yticks([])
    for spine in right.spines.values():spine.set_color(grid)
    right.add_patch(plt.Circle((0.,0.),4.,fill=False,color=amber,lw=1.8))
    right.plot([46.,26.],[-45.,-45.],color=bone,lw=2.1)
    right.text(36.,-42.,'20″',ha='center',color=bone,fontsize=12)
    right.set_title('Legacy Surveys DR10  /  before the burst',color=bone,fontsize=13,pad=10)
    fig.text(.425,.144,'4″ search circle  ·  north up, east left',color=amber,fontsize=12)
    fig.text(.425,.093,'The crowded field leaves the host uncertain.',color=soft,fontsize=12)
    fig.text(.425,.043,credit,color=soft,fontsize=11)
    export(fig,'localization')
def run(update_reference=False):
    if update_reference:
        from archive import by_name
        import io
        reference(io.BytesIO(by_name('230309A_sky_wide.fits')),assets/'legacy-field.webp')
    blink();chart();localization()
    print('Rendered signed TESS blink, light curve and localization.')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--legacy',action='store_true',help='Rebuild the static Legacy sky from public DR10 FITS')
    run(parser.parse_args().legacy)
