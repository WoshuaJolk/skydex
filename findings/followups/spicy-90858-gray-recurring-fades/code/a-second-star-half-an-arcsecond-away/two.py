"""VPHAS+ images: is the star one point or two? Star shape from field stars; same test on the field stars"""
import glob,json,numpy as np
from multiprocessing import Pool
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
L=[l.split() for l in open('field.tbl') if l[0] not in'\\|'];hd=[c.strip() for c in [l for l in open('field.tbl') if l[0]=='|'][0].strip().strip('|').split('|')]
def fv(s):
    try:return float(s)
    except ValueError:return np.nan
S=[dict(zip(hd,[fv(v) for v in l])) for l in L];T=0
RA=np.array([s['ra'] for s in S]);DE=np.array([s['dec'] for s in S]);G=np.array([s['phot_g_mean_mag'] for s in S]);PR=np.nan_to_num([s['pmra'] for s in S]);PD=np.nan_to_num([s['pmdec'] for s in S])
i0=int(np.argmin(np.hypot(RA-281.2247226,DE+8.5381123)));R=9
def mof(xx,yy,x,y,p):
    a,b,c,be=p;dx,dy=xx-x,yy-y;return (1+a*dx*dx+b*dy*dy+c*dx*dy)**-be
def run(f):
    h=fits.open(f);H=h[1];d=H.data.astype(float);w=WCS(H.header);mjd=h[0].header.get('MJD-OBS');sky=np.median(d);sg=1.48*np.median(abs(d-sky));gain=2.
    dt=(mjd-57388)/365.25;px,py=w.all_world2pix(RA+PR*dt/3.6e6/np.cos(np.radians(DE)),DE+PD*dt/3.6e6,0);ps=w.proj_plane_pixel_scales()[0].value*3600
    J=w.pixel_scale_matrix*3600   # pixel -> east,north arcsec
    def cut(i):
        X,Y=int(round(px[i])),int(round(py[i]))
        if X<R or Y<R or X>=d.shape[1]-R or Y>=d.shape[0]-R:return None
        yy,xx=np.mgrid[Y-R:Y+R+1,X-R:X+R+1];return xx,yy,d[Y-R:Y+R+1,X-R:X+R+1]
    sep=np.hypot((px[:,None]-px),(py[:,None]-py))*ps
    def ok(i):
        o=[j for j in range(len(S)) if j!=i and sep[i,j]<4.5];return i!=i0 and all(G[j]>G[i]+3 for j in o) and 14.6<G[i]<18.9 and cut(i) is not None and cut(i)[2].max()<45000
    st=[i for i in np.argsort(G) if ok(i)][:14]
    # shared shape
    def rs(v):
        o=[]
        for k,i in enumerate(st):
            xx,yy,c=cut(i);m=mof(xx,yy,v[4+2*k]+px[i],v[5+2*k]+py[i],v[:4]);A=np.c_[m.ravel(),np.ones(m.size)];W=1/np.sqrt(sg**2+np.clip(c-sky,0,None)/gain+(.03*np.clip(c-sky,0,None))**2).ravel();q=np.linalg.lstsq(A*W[:,None],c.ravel()*W,rcond=None)[0];o.append(np.clip((c.ravel()-A@q)*W,-6,6))
        return np.concatenate(o)
    s=least_squares(rs,[.1,.1,0,2.5]+[0]*(2*len(st)),bounds=([.005,.005,-.5,1.2]+[-3]*(2*len(st)),[2,2,.5,12]+[3]*(2*len(st))));P=s.x[:4];off=s.x[4:].reshape(-1,2);O=np.median(off,0);osd=1.48*np.median(abs(off-O),0)*ps
    nb=lambda i:[j for j in range(len(S)) if j!=i and sep[i,j]<(R+4)*ps and G[j]<20.9]
    def fit(i,two):
        xx,yy,c=cut(i);W=1/np.sqrt(sg**2+np.clip(c-sky,0,None)/gain+(.02*np.clip(c-sky,0,None))**2).ravel();N=[mof(xx,yy,px[j]+O[0],py[j]+O[1],P).ravel() for j in nb(i)]
        ref=(px[i]+O[0],py[i]+O[1])
        def sol(v):
            C=[mof(xx,yy,ref[0]+v[0],ref[1]+v[1],P).ravel()]
            if two:C=[mof(xx,yy,*ref,P).ravel()]+C
            A=np.array(C+N+[np.ones(c.size)]).T;q=np.linalg.lstsq(A*W[:,None],c.ravel()*W,rcond=None)[0];return q,(c.ravel()-A@q)*W
        best=None
        for a,b in([(0,0)] if not two else [(x,y) for x in(-3,0,3) for y in(-3,0,3) if x or y]):
            z=least_squares(lambda v:sol(v)[1],[a,b],bounds=([-7,-7],[7,7]));q,r=sol(z.x)
            if best is None or 2*z.cost<best[0]:best=(2*z.cost,q,z.x)
        c2,q,x=best;e=J@x;return dict(chi2=c2,flux=q[:2].tolist() if two else q[:1].tolist(),east=e[0],north=e[1])
    norm=np.pi/ (np.sqrt(P[0]*P[1]-P[2]**2/4)*(P[3]-1));zp=np.median([G[i]+2.5*np.log10(max(1,fit(i,0)['flux'][0])) for i in st])
    a,b=fit(i0,0),fit(i0,1);ctl=[]
    for i in st:
        u,v=fit(i,0),fit(i,1);ctl.append((round(G[i],1),round(u['chi2']-v['chi2'],1),round(v['flux'][1]/max(v['flux'][0],1),3),round(np.hypot(v['east'],v['north']),2),round(np.hypot(u['east'],u['north']),3)))
    n=(2*R+1)**2;return dict(f=f[4:-5],filt=h[0].header.get('FILTER'),mjd=mjd,fwhm=round(2*np.sqrt((2**(1/P[3])-1)/np.sqrt(P[0]*P[1]))*ps,2),n=n,stars=len(st),regsd=osd.round(3).tolist(),one=a,two=b,ctl=ctl)
if __name__=='__main__':
    with Pool(8) as p:O=p.map(run,sorted(glob.glob('vst/*.fits')))
    for o in O:
        a,b=o['one'],o['two'];print(o['f'],o['filt'],'MJD %.1f'%o['mjd'],'seeing',o['fwhm'],'stars',o['stars'],'position scatter',o['regsd'])
        print('   one star: chi2 %.0f/%d, centre %.3f E %.3f N | two: chi2 %.0f, second/first %.2f at %.2f E %.2f N'%(a['chi2'],o['n'],a['east'],a['north'],b['chi2'],b['flux'][1]/b['flux'][0],b['east'],b['north']),'fluxes',np.round(b['flux'],0),'one',np.round(a['flux'],0))
        print('   controls (G, chi2 drop, ratio, distance, offset of one-star centre)',o['ctl'])
    json.dump(O,open('two.json','w'))
