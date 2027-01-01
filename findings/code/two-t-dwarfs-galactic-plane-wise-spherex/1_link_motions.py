import pyarrow.parquet as pq, s3fs, sys, numpy as np, pandas as pd, time, os, warnings
warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor
from scipy.spatial import cKDTree
from astropy_healpix import HEALPix
fs=s3fs.S3FileSystem(anon=True)
R='nasa-irsa-wise/unwise/neo7/catalogs/time_domain/healpix_k5/unwise-neo7-time_domain-healpix_k5.parquet'
C=['ra','dec','flux','fracflux','band','EPOCH','MJDMEAN','primary']
import pyarrow.compute as pc, pyarrow as pa
pa.set_memory_pool(pa.system_memory_pool())
import requests, io, threading
U='https://nasa-irsa-wise.s3.amazonaws.com/'
_l=threading.local(); POOL=ThreadPoolExecutor(24)
def get(k,r):
    if not hasattr(_l,'s'): _l.s=requests.Session()
    for t in range(5):
        try:
            x=_l.s.get(U+k,headers={'Range':'bytes=%d-%d'%r},timeout=40)
            if x.status_code==206 and len(x.content)==r[1]-r[0]+1: return x.content
        except Exception: _l.s=requests.Session()
        time.sleep(0.5*(t+1))
    raise IOError(k)
class F(io.RawIOBase):
    def __init__(s,size,parts): s.size=size; s.parts=parts; s.p=0
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else (s.p+o if w==1 else s.size+o); return s.p
    def tell(s): return s.p
    def read(s,n=-1):
        if n<0: n=s.size-s.p
        for a,b in s.parts:
            if a<=s.p and s.p+n<=a+len(b): d=b[s.p-a:s.p-a+n]; s.p+=n; return d
        r=bytearray(n)
        for a,b in s.parts:
            lo=max(a,s.p);hi=min(a+len(b),s.p+n)
            if lo<hi: r[lo-s.p:hi-s.p]=memoryview(b)[lo-a:hi-a]
        s.p+=n; return bytes(r)
C=[c for c in C if c!='fracflux']
def load(p):
    D=[]
    for o in fs.ls(f'{R}/healpix_k0={p//1024}/healpix_k5={p}/',detail=True):
        k=o['name'].split('/',1)[1]; z=o['size']; tl=min(z,65536)
        tail=get(k,(z-tl,z-1)); m=pq.ParquetFile(F(z,[(z-tl,tail)])).metadata
        rs=[]
        for g in range(m.num_row_groups):
            rg=m.row_group(g)
            for i in range(rg.num_columns):
                c=rg.column(i)
                if c.path_in_schema in C:
                    a=min(x for x in (c.dictionary_page_offset,c.data_page_offset) if x); rs.append((a,c.total_compressed_size))
        jobs=[(a,[POOL.submit(get,k,(q,min(q+4000000,a+n)-1)) for q in range(a,a+n,4000000)]) for a,n in rs]
        parts=[(z-tl,tail)]+[(a,b''.join(f.result() for f in fs_)) for a,fs_ in jobs]
        T=pq.ParquetFile(F(z,parts)).read(columns=C); del parts,jobs
        T=T.filter(pc.and_(pc.equal(T['primary'],1),pc.greater(T['flux'],150))); D.append(T.to_pandas())
    return pd.concat(D)
import numba as nb
@nb.njit(cache=True)
def grid(x,y,cs,nx,ny,x0,y0):
    n=len(x); cell=np.empty(n,np.int64); cnt=np.zeros(nx*ny+1,np.int64)
    for i in range(n):
        c=int((x[i]-x0)/cs)*ny+int((y[i]-y0)/cs); cell[i]=c; cnt[c+1]+=1
    for i in range(nx*ny): cnt[i+1]+=cnt[i]
    pos=cnt.copy(); o=np.empty(n,np.int64)
    for i in range(n): o[pos[cell[i]]]=i; pos[cell[i]]+=1
    return cnt,o
@nb.njit(cache=True)
def w1match(x2,y2,e2,x1,y1,e1,f1,cnt,o,cs,nx,ny,x0,y0,rad):
    w=np.zeros(len(x2))
    for i in range(len(x2)):
        cx=int((x2[i]-x0)/cs);cy=int((y2[i]-y0)/cs);best=rad*rad
        for a in range(max(cx-1,0),min(cx+2,nx)):
            for b in range(max(cy-1,0),min(cy+2,ny)):
                for q in range(cnt[a*ny+b],cnt[a*ny+b+1]):
                    j=o[q]
                    if e1[j]!=e2[i]: continue
                    d=(x1[j]-x2[i])**2+(y1[j]-y2[i])**2
                    if d<best: best=d; w[i]=f1[j]
    return w
@nb.njit(cache=True)
def tracks(x,y,t,f,e,ck,order,cnt,o,cs,nx,ny,x0,y0):
    n=len(x); used=np.zeros(n,np.bool_); R=[]
    buf=np.empty(20000,np.int64)
    for s in order:
        if used[s] or abs(t[s])>3: continue
        cx=int((x[s]-x0)/cs);cy=int((y[s]-y0)/cs);m=0
        for a in range(max(cx-1,0),min(cx+2,nx)):
            for b in range(max(cy-1,0),min(cy+2,ny)):
                for q in range(cnt[a*ny+b],cnt[a*ny+b+1]):
                    j=o[q]; r=f[j]/f[s]
                    if r<0.63 or r>1.59: continue
                    if np.hypot(x[j]-x[s],y[j]-y[s])<1.0+1.5*abs(t[j]-t[s]) and m<20000: buf[m]=j;m+=1
        if m<8: continue
        ok=np.ones(m,np.bool_); r=np.empty(m); good=True
        for it in range(4):
            c=0.;st=0.;sx=0.;sy=0.;stt=0.;stx=0.;sty=0.
            for i in range(m):
                if ok[i]:
                    j=buf[i];tt=t[j];xx=x[j]-x[s];yy=y[j]-y[s]
                    c+=1;st+=tt;sx+=xx;sy+=yy;stt+=tt*tt;stx+=tt*xx;sty+=tt*yy
            if c<8: good=False;break
            D=c*stt-st*st
            if D<1e-6: good=False;break
            vx=(c*stx-st*sx)/D;vy=(c*sty-st*sy)/D;ax=(sx-vx*st)/c;ay=(sy-vy*st)/c
            for i in range(m):
                j=buf[i]; r[i]=np.hypot(x[j]-x[s]-ax-vx*t[j],y[j]-y[s]-ay-vy*t[j])
            sg=max(np.median(r[ok]),0.05)
            ok=r<3.5*sg
        if not good: continue
        mask=0; c=0; rr=0.; tmin=99.;tmax=-99.;st=0.;stt=0.
        for i in range(m):
            if ok[i]:
                j=buf[i]; mask|=(1<<int(e[j])); c+=1; rr+=r[i]**2; tmin=min(tmin,t[j]);tmax=max(tmax,t[j]);st+=t[j];stt+=t[j]**2
        ne=0
        for q in range(32): ne+=(mask>>q)&1
        if ne<8 or tmax-tmin<8: continue
        idx=buf[:m][ok]
        for j in idx: used[j]=True
        rms=np.sqrt(rr/c/2); S=np.sqrt(stt-st*st/c)
        R.append((x[s]+ax,y[s]+ay,vx,vy,rms/S,rms,float(c),np.median(f[idx]),np.median(ck[idx]),np.mean((ck[idx]>8).astype(np.float64)),tmax-tmin))
    return R
def proc(p,d,W2lim=15.7,cmin=1.1):
    fl=10**((22.5-W2lim)/2.5)
    ra0,de0=np.median(d.ra),np.median(d.dec)
    ra=((d.ra.values-ra0+180)%360-180)*np.cos(np.radians(d.dec.values))*3600
    de=(d.dec.values-de0)*3600
    b=d.band.values;f=d.flux.values.astype(float);t=(d.MJDMEAN.values-57200)/365.25;ep=d.EPOCH.values.astype(np.int64)
    k2=(b==2)&(f>fl);k1=b==1
    if k2.sum()<100: return None
    x0,y0=ra.min()-1,de.min()-1; cs=2.5; nx=int((ra.max()-x0)/cs)+2; ny=int((de.max()-y0)/cs)+2
    cnt,o=grid(ra[k1],de[k1],cs,nx,ny,x0,y0)
    w=w1match(ra[k2],de[k2],ep[k2],ra[k1],de[k1],ep[k1],f[k1],cnt,o,cs,nx,ny,x0,y0,2.4)
    c=np.where(w>0,2.5*np.log10(f[k2]/np.maximum(w,1)),9.)
    q=c>cmin-0.25
    X,Y,TT,FF,EE,ck=ra[k2][q],de[k2][q],t[k2][q],f[k2][q],ep[k2][q],c[q]
    if len(X)<8: return None
    cs=10.; nx=int((ra.max()-x0)/cs)+2; ny=int((de.max()-y0)/cs)+2
    cnt,o=grid(X,Y,cs,nx,ny,x0,y0)
    out=tracks(X,Y,TT,FF,EE,ck,np.argsort(-FF),cnt,o,cs,nx,ny,x0,y0)
    if not out: return None
    R=np.array(out); dec=de0+R[:,1]/3600
    o=pd.DataFrame(dict(pix=p,ra=ra0+R[:,0]/3600/np.cos(np.radians(dec)),dec=dec,pmra=R[:,2],pmdec=R[:,3],epm=np.maximum(R[:,4],.004),rms=R[:,5],n=R[:,6],W2=22.5-2.5*np.log10(R[:,7]),c12=R[:,8],fno1=R[:,9],span=R[:,10]))
    o['pm']=np.hypot(o.pmra,o.pmdec); o['sn']=o.pm/o.epm
    return o[o.c12>cmin]
if __name__=='__main__':
    a,n=int(sys.argv[1]),int(sys.argv[2]); tmax=float(sys.argv[3])
    os.makedirs('work/m',exist_ok=True); t0=time.time()
    hp=HEALPix(nside=32,order='nested',frame='icrs')
    b=hp.healpix_to_skycoord(np.arange(12288)).galactic.b.deg
    pix=np.where(abs(b)<11.5)[0]
    pix=pix[np.random.RandomState(1).permutation(len(pix))][a::n]
    pix=[p for p in pix if not os.path.exists(f'work/m/{p}.pq')]
    ex=ThreadPoolExecutor(1); q=[]; it=iter(pix); done=0
    for p in it:
        q.append((p,ex.submit(load,p)))
        if len(q)<2: continue
        pp,fu=q.pop(0)
        try:
            d=fu.result(); o=proc(pp,d); (o if o is not None else pd.DataFrame()).to_parquet(f'work/m/{pp}.pq'); done+=1
        except Exception as e: print('ERR',pp,repr(e)[:150],flush=True)
        if time.time()-t0>tmax: break
    print(a,done,'left',len(pix)-done,time.time()-t0)
