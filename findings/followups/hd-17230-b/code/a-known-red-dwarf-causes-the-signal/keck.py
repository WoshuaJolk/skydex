# place and brightness of the companion in public Keck NIRC2 images (scale 9.952 mas/pixel, north offset -0.252 deg, Yelda et al. 2010; no distortion map)
import glob,csv,json,numpy as np
from astropy.io import fits
K={r['koaid']:r for r in csv.DictReader(open('koa.csv'))}
def cen(d,x,y,r=6):
    for _ in range(25):
        yy,xx=np.mgrid[int(round(y))-r:int(round(y))+r+1,int(round(x))-r:int(round(x))+r+1]; c=d[yy,xx]; w=np.clip(c-np.median(c),0,None)*np.exp(-((xx-x)**2+(yy-y)**2)/2/(r/2)**2); x,y=(w*xx).sum()/w.sum(),(w*yy).sum()/w.sum()
    return x,y
def sym(d,x,y):
    # centre of a masked star: point that makes the halo (20-70 pixels) most symmetric under a half turn
    from scipy.ndimage import shift; best=None
    yy,xx=np.mgrid[-70:71,-70:71]; R=np.hypot(xx,yy); m=(R>20)&(R<70)
    for step in(2,.5,.1):
        G=[(x+i*step,y+j*step) for i in range(-5,6) for j in range(-5,6)]; q=[]
        for a,b in G:
            i,j=int(round(a)),int(round(b)); c=shift(d[j-75:j+76,i-75:i+76],(j-b,i-a),order=1)[5:146,5:146]; q.append((((np.arcsinh(c/50)-np.arcsinh(c[::-1,::-1]/50))[m])**2).sum())
        x,y=G[int(np.argmin(q))]
    return x,y
def ap(d,x,y,r=25,a=35,b=50):
    yy,xx=np.indices(d.shape); R=np.hypot(xx-x,yy-y); s=np.median(d[(R>a)&(R<b)]); return (d[R<r]-s).sum(),d[R<3].max()
if __name__=='__main__':
    o=[]
    for f in sorted(glob.glob('im/*.fits')):
        k=f[3:]; d=fits.open(f,ignore_missing_end=True)[0].data.astype(float); d=d-np.median(d,1,keepdims=True); y14='2014' in f; g=(530,547) if y14 else (692,474); s=cen(d,*g) if y14 else sym(d,*g)
        e=d.copy(); yy,xx=np.indices(d.shape); e[np.hypot(xx-s[0],yy-s[1])<250]=0; e[:,:10]=0; e[:,1015:]=0; e[:10]=0; e[1015:]=0; e[np.hypot(xx-((630 if y14 else 985)),yy-(190 if y14 else 238))>25]=0
        from scipy.ndimage import uniform_filter; e=uniform_filter(e,5); j,i=np.unravel_index(e.argmax(),e.shape); c=cen(d,i,j); dx,dy=c[0]-s[0],c[1]-s[1]
        par=0 if y14 else float(K[k]['parang']); pa=(np.degrees(np.arctan2(-dx,dy))+par-.252)%360; sep=np.hypot(dx,dy)*.009952
        fc,pc=ap(d,*c,r=12,a=16,b=25); fs,ps=ap(d,*s,r=12,a=16,b=25); dm=-2.5*np.log10(fc/fs) if y14 else np.nan
        o.append((2011.662 if not y14 else 2014.783,sep,pa,dm)); print(k,K[k]['filter'],'star %.1f %.1f comp %.1f %.1f'%(*s,*c),'sep %.4f PA %.3f'%(sep,pa),'delta mag %.2f'%dm,'peak star %.0f'%ps)
    o=np.array(o)
    for t in(2011.662,2014.783):
        m=o[:,0]==t; q=o[m]; E=q[:,1]*np.sin(np.radians(q[:,2])); N=q[:,1]*np.cos(np.radians(q[:,2])); print(t,'E %.4f+-%.4f N %.4f+-%.4f'%(E.mean(),E.std(),N.mean(),N.std()),'sep %.4f PA %.3f'%(q[:,1].mean(),q[:,2].mean()),'dmag %.2f+-%.2f'%(q[:,3].mean(),q[:,3].std()))
    mk=5.529+np.nanmean(o[:,3]); MK=mk-5*np.log10(16.16/10); a=[-.642,-.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4]; x=MK-7.5; print('K of companion %.2f, absolute %.2f, mass (Mann et al. 2019) %.4f Msun'%(mk,MK,10**sum(c*x**i for i,c in enumerate(a))))
    print('background star at rest would sit in 2017.5 at an offset changed by E %.2f N %.2f since 2011.66'%(-.2638*5.84,.2116*5.84))
