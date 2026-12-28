"""Download of the ATLAS image cut-outs and forced brightness of each star. Knows nothing about orbital phase.

For reading: these are the working scripts, joined in one file. They need the downloaded images, spectra and
light curves, which are too large to keep here. check.py runs on the tables beside it.
"""

# ----- dl.py
# download small ATLAS cut-outs (public PDS archive) around each star; no brightness is measured here
import json,sys,io,os,time,numpy as np,requests,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor
import threading
KEY=['MJD-OBS','EXPTIME','FILTER','SEEING','SKYMAG','MAG5SIG','MAGZPT','CLOUD','CLOUDRMS','GAIN','RDNOISE','AIRMASS','SKYADU','SATURATE','OBSID','OBJECT']
os.makedirs('work/at',exist_ok=True);tl=threading.local()
def one(a):
    d,ra,de=a;u=d['cutout_url'].split('?')[0]
    if not hasattr(tl,'s'):tl.s=requests.Session()
    for k in range(4):
        try:
            r=tl.s.get(u,params=dict(ra=ra,dec=de,size='0.06deg',format='fits'),timeout=60)
            if r.ok and r.content[:6]==b'SIMPLE':
                h=fits.open(io.BytesIO(r.content));H=h[0].header;im=h[0].data.astype(np.float32)
                hd={k:H.get(k) for k in KEY};hd.update({k:H.get(k) for k in H if k[:2] in('CD','PC','CR','PV','CT','LO','RA','DE') and isinstance(H.get(k),(int,float,str))});hd['id']=d['product_id'].split(':')[-1];hd['mjd_start']=d['mjd_start'];hd['fil']=d['filter'];hd['site']=d['source'];hd['hdr']=None
                return np.clip(np.round(im),0,65535).astype(np.uint16),hd,(H.tostring() if False else None)
            if r.status_code in(404,400):return None
        except Exception:pass
        time.sleep(1.5*(k+1))
    return None
S=json.load(open('work/stars.json'));P={s:(a,b) for s,a,b in S}
for s in map(int,sys.argv[1:]):
    ra,de=P[s];L=[]
    for q in ('atlas_mauna_loa','atlas_haleakela','atlas_rio_hurtado','atlas_sutherland'):
        L+=json.load(open(f'work/catch_{s}_{q}.json')).get('data') or []
    p=f'work/at/{s}'
    if os.path.exists(p+'.json'):continue
    t=time.time();I=[];M=[]
    with ThreadPoolExecutor(10) as E:
        for x in E.map(one,[(d,ra,de) for d in L]):
            if x is None:continue
            I.append(x[0]);M.append(x[1])
    off=np.r_[0,np.cumsum([i.size for i in I])];np.savez_compressed(p+'.npz',pix=np.concatenate([i.ravel() for i in I]),off=off,shape=np.array([i.shape for i in I]));json.dump(M,open(p+'.json','w'))
    print(s,len(L),'listed',len(I),'got',round(time.time()-t),'s',flush=True)

# ----- phot.py
# forced brightness of each star in every ATLAS cut-out; knows nothing about orbital phase
import sys,json,os,numpy as np,pandas as pd,warnings,time;warnings.filterwarnings('ignore')
os.environ['OMP_NUM_THREADS']='1'
from astropy.wcs import WCS;from astropy.io import fits
from astropy.time import Time;from astropy.coordinates import SkyCoord,EarthLocation;import astropy.units as u
from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor
SITE=dict(atlas_mauna_loa=(-155.5763,19.5362,3397),atlas_haleakela=(-156.257,20.7075,3055),atlas_rio_hurtado=(-70.765,-30.4708,1570),atlas_sutherland=(20.8107,-32.3789,1766))
B=3.2
def psf(dx,dy,p):   # elliptical Moffat, unit sum; p = log width x, log width y, shear, shift x, shift y, slope
    B=p[5];a=np.exp(p[0]);b=np.exp(p[1]);x=dx/a+p[2]*dy;y=dy/b;return (B-1)/(np.pi*a*b)*(1+x*x+y*y)**-B
def wcs(h):
    H=fits.Header()
    for k,v in h.items():
        if k[:2] in('PC',) or k in('CDELT1','CDELT2','CDANAM','CDSKEW','RA','DEC','id','fil','site','hdr','CTRLID') or k[:2] in('DE','RA','LO'):continue
        if k[:5] in('CTYPE','CRVAL','CRPIX') or k[:3]=='CD1' or k[:3]=='CD2' or k[:3] in('PV1','PV2'):H[k]=v
    H['NAXIS']=2;return WCS(H)
def one(im,h,N,it):
    G=N.g.values;yr=(h['MJD-OBS']-57388)/365.25;ra=N.ra.values+N.pmra.fillna(0).values*yr/3.6e6/np.cos(np.radians(N.dec.values));de=N.dec.values+N.pmdec.fillna(0).values*yr/3.6e6
    x,y=wcs(h).all_world2pix(ra,de,0);ny,nx=im.shape;im=im.astype(float);gain=h['GAIN'] or 1.9;sky=np.median(im);rn=(h['RDNOISE'] or 6)
    if not(np.isfinite(x[it]) and 6<x[it]<nx-7 and 6<y[it]<ny-7):return None
    v=np.maximum(im,sky*.8)/gain+rn**2;sat=min(h['SATURATE'] or 5e4,5e4)*.8;fw=(h['SEEING'] or 5)/1.86
    F=10**(-.4*(G-20));inn=(x>7)&(x<nx-8)&(y>7)&(y<ny-8)
    c=[i for i in np.argsort(G) if inn[i] and i!=it and G[i]>13 and im[int(round(y[i]))-1:int(round(y[i]))+2,int(round(x[i]))-1:int(round(x[i]))+2].max()<sat]
    iso=[]
    for i in c:
        d=np.hypot(x-x[i],y-y[i]);o=(d<4)&(d>0)
        if F[o].sum()<.5*F[i]:iso.append(i)
        if len(iso)>=10:break
    if len(iso)<2:return None
    R=5;yy,xx=np.mgrid[-R:R+1,-R:R+1];S=[]
    for i in iso:
        cx,cy=int(round(x[i])),int(round(y[i]));px=(xx+cx).ravel();py=(yy+cy).ravel();nb_=[j for j in np.where(np.hypot(x-cx,y-cy)<9)[0] if j!=i and F[j]>.01*F[i]]
        S.append((i,px,py,im[py,px],1/np.sqrt(v[py,px]),nb_))
    def mod(p,full=False):
        r=[];A=[]
        for i,px,py,d,w,nb_ in S:
            m=psf(px-x[i]-p[3],py-y[i]-p[4],p)
            for j in nb_:m=m+F[j]/F[i]*psf(px-x[j]-p[3],py-y[j]-p[4],p)
            M=np.stack([m*w,w]);c=M@M.T;b=M@(d*w);s=np.linalg.solve(c,b);z=(d*w-s@M);r.append(np.clip(z,-25,25));A.append((s[0],np.sqrt(np.linalg.inv(c)[0,0])))
        return A if full else np.concatenate(r)
    a0=np.log(max(fw,1.6)/2/np.sqrt(2**(1/B)-1))
    try:q=least_squares(mod,[a0,a0,0,0,0,B],loss='soft_l1',f_scale=3,max_nfev=25,bounds=([-.7,-.7,-1.5,-2.5,-2.5,1.6],[2.9,2.9,1.5,2.5,2.5,9]))
    except Exception:return None
    p=q.x;A=mod(p,True)
    # target box: target free, neighbours held near their Gaia brightness, sloping background
    _r=np.array([a[0]/F[s[0]] for a,s in zip(A,S)]);_w=np.array([1/((a[1]/F[s[0]])**2+(.1*a[0]/F[s[0]])**2) for a,s in zip(A,S)]);z0=(_r*_w).sum()/_w.sum();R=9;yy,xx=np.mgrid[-R:R+1,-R:R+1];cx,cy=int(round(x[it])),int(round(y[it]));px=(xx+cx).ravel();py=(yy+cy).ravel();k=(px>=0)&(py>=0)&(px<nx)&(py<ny);px=px[k];py=py[k]
    d=im[py,px];d_=np.hypot(x-x[it],y-y[it]);nb_=[j for j in np.where(d_<R*1.5+3)[0] if j!=it];big=[j for j in nb_ if F[j]>.6 or d_[j]<5];sm=[j for j in nb_ if j not in big]
    wing=sum((z0*F[j]*psf(px-x[j]-p[3],py-y[j]-p[4],p) for j in nb_),0*px.astype(float));w=1/np.sqrt(v[py,px]+(.06*wing)**2)
    base=sum((z0*F[j]*psf(px-x[j]-p[3],py-y[j]-p[4],p) for j in sm),0*px.astype(float))
    M=[psf(px-x[it]-p[3],py-y[it]-p[4],p)]+[psf(px-x[j]-p[3],py-y[j]-p[4],p) for j in big]+[np.ones(len(px)),(px-cx)/9.,(py-cy)/9.];M=np.stack(M)*w;y_=(d-base)*w
    C=M@M.T;b=M@y_
    for n,j in enumerate(big):t=z0*F[j];e=(.2*t+1e-9);C[n+1,n+1]+=e**-2;b[n+1]+=t/e**2
    I=np.linalg.inv(C);s=I@b;c2=((y_-s@M)**2).sum()/len(px)
    f2=2*np.sqrt(2**(1/p[5])-1)*np.exp((p[0]+p[1])/2)*1.86
    return dict(flux=s[0],err=np.sqrt(I[0,0]),chi=c2,fw=f2,sx=p[3],sy=p[4],npsf=len(iso),psfchi=2*q.cost/sum(len(a[1]) for a in S),stars=[(int(a[0]),float(b_[0]),float(b_[1])) for a,b_ in zip(S,A)],sky=sky)
def chunk(a):
    s,i0,i1=a;Z=np.load(f'work/at/{s}.npz');off=Z['off'];sh=Z['shape'];pix=Z['pix'][off[i0]:off[i1]];M=json.load(open(f'work/at/{s}.json'));N=pd.read_csv(f'work/nb_{s}.csv');it=int(np.where(N.source_id==s)[0][0]);O=[]
    for i in range(i0,i1):
        h=M[i];im=pix[off[i]-off[i0]:off[i+1]-off[i0]].reshape(sh[i])
        try:r=one(im,h,N,it)
        except Exception:r=None
        if r is None:continue
        r.update(i=i,mjd=h['MJD-OBS']+h['EXPTIME']/2/86400,ex=h['EXPTIME'],fil=h['fil'],site=h['site'],lim=h['MAG5SIG'],zp=h['MAGZPT'],cloud=h['CLOUD'],id=h['id'],am=h['AIRMASS']);O.append(r)
    return O
if __name__=='__main__':
    S={s:(a,b) for s,a,b in json.load(open('work/stars.json'))}
    for s in map(int,sys.argv[1:]):
        t=time.time();n=len(json.load(open(f'work/at/{s}.json')));J=[(s,i,min(i+120,n)) for i in range(0,n,120)]
        with ProcessPoolExecutor(4) as E:O=[x for y in E.map(chunk,J) for x in y]
        D=pd.DataFrame(O)
        # zero points: each reference star gets a constant per filter, solved by iteration
        r=[(k,a,f,e,fl) for k,(L,fl) in enumerate(zip(D.stars,D.fil)) for a,f,e in L if f>0];q=pd.DataFrame(r,columns='k a f e fl'.split());q['m']=np.log(q.f);q['w']=1/((q.e/q.f)**2+.01**2);q['z']=0.;q['c']=0.
        def wm(x,g,w,rob=True):
            z=x.groupby(g).transform('median')
            for _ in range(3):
                u=w/(1+((x-z)**2*w)/9);z=(x*u).groupby(g).transform('sum')/u.groupby(g).transform('sum')
            return z
        q['al']=q.a.astype(str)+q.fl
        for _ in range(15):
            q['z']=wm(q.m-q.c,q.k,q.w);q['c']=(q.m-q.z).groupby(q.al).transform('median')
        q['r']=q.m-q.z-q.c;D['lz']=q.groupby('k').z.first().reindex(range(len(D))).values;q['u']=q.r**2*q.w;D['zsd']=(1/np.sqrt(q.groupby('k').w.sum())).reindex(range(len(D))).values;D['zchi']=np.sqrt(q.groupby('k').u.mean()).reindex(range(len(D))).values
        D['f']=D.flux*np.exp(-D.lz);D['e']=D.err*np.exp(-D.lz)
        ra,de=S[s];c=SkyCoord(ra,de,unit='deg');D['bmjd']=0.
        for a,g in D.groupby('site'):
            L=EarthLocation.from_geodetic(*[SITE[a][0]*u.deg,SITE[a][1]*u.deg,SITE[a][2]*u.m]);T=Time(g.mjd.values,format='mjd',scale='utc',location=L);D.loc[g.index,'bmjd']=g.mjd.values+T.light_travel_time(c).to_value('d')
        D.drop(columns='stars').to_parquet(f'work/lc_{s}.parquet')
        k=D.e<np.inf;print(s,n,'images',len(D),'measured',round(time.time()-t),'s | zero-point error %.3f'%D.zsd.median(),{f:(len(g),'median flux/err %.1f'%(g.f/g.e).median(),'chi %.2f'%g.chi.median()) for f,g in D.groupby('fil')},flush=True)
