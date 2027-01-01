import json,re,numpy as np,requests,threading,io,time,warnings,sys
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
warnings.filterwarnings('ignore')
B='https://nasa-irsa-spherex.s3.amazonaws.com/'
L=json.load(open('work/spx.json')); F={}
for x in L:
    m=re.search(r'level2_(\w+?_\d{4}_\d)D(\d)_',x)
    if m: F[(m[1],int(m[2]))]=x
H={}
for k in range(3): H.update({a:b for a,b in json.load(open(f'work/hdr{k}.json')).items() if b})
ID=list(H); P=np.array([[H[i][q] for q in ('CRVAL1','CRVAL2','PC1_1','PC1_2','PC2_1','PC2_2','MJD-AVG')] for i in ID])
lo=threading.local()
def rng(k,a,b):
    for t in range(5):
        try:
            if not hasattr(lo,'s'): lo.s=requests.Session()
            r=lo.s.get(B+k,headers={'Range':f'bytes={a}-{b}'},timeout=40)
            if r.status_code==206: return r.content
        except Exception: lo.s=requests.Session()
    raise IOError(k)
def d2pix(ra,de):
    a,d=np.radians(ra),np.radians(de);a0,d0=np.radians(P[:,0]),np.radians(P[:,1])
    c=np.sin(d0)*np.sin(d)+np.cos(d0)*np.cos(d)*np.cos(a-a0)
    xi=np.degrees(np.cos(d)*np.sin(a-a0)/c);et=np.degrees((np.cos(d0)*np.sin(d)-np.sin(d0)*np.cos(d)*np.cos(a-a0))/c)
    D=P[:,2]*P[:,5]-P[:,3]*P[:,4]
    return np.where(c>0.9,(P[:,5]*xi-P[:,3]*et)/D,9e9),np.where(c>0.9,(-P[:,4]*xi+P[:,2]*et)/D,9e9)
OFF=None
EP={};WV={}
def hend(b,o):
    """offset just after header that starts at o in bytes b"""
    i=o
    while 1:
        blk=b[i:i+2880]
        if len(blk)<2880: return None
        i+=2880
        if any(blk[q:q+80].rstrip()==b'END' for q in range(0,2880,80)): return i
def card(b,o,e,k):
    for q in range(o,e,80):
        if b[q:q+8].rstrip()==k: return b[q+10:q+80].split(b'/')[0].strip()
LY={}
def layout(k):
    b=rng(k,0,63359); o1=hend(b,0); d1=hend(b,o1); wh=b[o1:d1]
    o2=d1+16648320 if 0 else d1+((2040*2040*4+2879)//2880)*2880
    b2=rng(k,o2,o2+40319); d2=hend(b2,0); z=card(b2,0,d2,b'ZBITPIX') is not None
    n=(8*2040+int(card(b2,0,d2,b'PCOUNT'))) if z else 2040*2040*4
    o3=o2+d2+((n+2879)//2880)*2880
    b3=rng(k,o3,o3+28799); d3=o3+hend(b3,0)
    return wh,d1,o2+d2,b2[:d2],z,o3,d3
def calib(k,d,d3):
    if d in EP: return
    im=((2040*2040*4+2879)//2880)*2880
    oz=d3+im; bz=rng(k,oz,oz+28799); oe=oz+hend(bz,0)+im
    r=lo.s.get(B+k,headers={'Range':f'bytes={oe}-'},timeout=60).content
    pre=b''.join(x.ljust(80) for x in (b'SIMPLE  =                    T',b'BITPIX  =                    8',b'NAXIS   =                    0',b'EXTEND  =                    T',b'END')).ljust(2880)
    h=fits.HDUList.fromstring(pre+r)
    e=h['EPSF'].data; w=h['WCS-WAVE'].data[0]
    WV[d]=(np.array(w['X'],float),np.array(w['Y'],float),np.array(w['VALUES'],float))
    EP[d]=(np.array(e['XCENTER']),np.array(e['YCENTER']),np.array(e['EPSF'],float))
def flags(k,df,hb,z,r0,n):
    if not z: return np.frombuffer(rng(k,df+r0*8160,df+(r0+n)*8160-1),'>i4').reshape(n,2040)
    D=np.frombuffer(rng(k,df+8*r0,df+8*(r0+n)-1),'>i4').reshape(n,2)
    a=D[:,1].min(); e=(D[:,1]+D[:,0]).max(); heap=rng(k,df+8*2040+a,df+8*2040+e-1)
    hh=fits.Header.fromstring(hb.decode('latin1')); hh['NAXIS2']=n; hh['ZNAXIS2']=n; hh['PCOUNT']=len(heap)
    for q in ('CHECKSUM','DATASUM','ZHECKSUM','ZDATASUM'): hh.pop(q,None)
    D2=np.stack([D[:,0],D[:,1]-a],1).astype('>i4').tobytes()+heap
    pre=b''.join(x.ljust(80) for x in (b'SIMPLE  =                    T',b'BITPIX  =                    8',b'NAXIS   =                    0',b'EXTEND  =                    T',b'END')).ljust(2880)
    raw=pre+hh.tostring().encode('latin1')+D2; raw+=b'\0'*((-len(raw))%2880)
    return np.asarray(fits.HDUList.fromstring(raw)[1].data)
def wave(d,x,y):
    X,Y,V=WV[d]; i=np.interp(x,X,np.arange(len(X)));j=np.interp(y,Y,np.arange(len(Y)))
    return [map_coordinates(V[:,:,q],[[j],[i]],order=1)[0] for q in (0,1)]
def psf(d,x,y,xx,yy):
    E=EP[d]; i=np.argmin((E[0]-x)**2+(E[1]-y)**2); e=E[2][i]
    v=map_coordinates(e,[(yy-y)*5+16,(xx-x)*5+16],order=1,cval=0.); return v*25/e.sum()/25*25 if 0 else v/e.sum()*25
h0=5
def one(k,d,src,nbf,mjd):
    """src=(ra,dec) at epoch"""
    wh,d1,df,hb,z,o3,d3=layout(k); w=WCS(fits.Header.fromstring(wh.decode('latin1')))
    x,y=[float(v) for v in w.all_world2pix(src[0],src[1],0)]
    if not(h0+2<x<2040-h0-3 and h0+2<y<2040-h0-3): return None
    calib(k,d,d3)
    ix,iy=int(round(x)),int(round(y)); r0=iy-h0
    def sub(off,dt):
        a=off+r0*8160; raw=np.frombuffer(rng(k,a,a+(2*h0+1)*8160-1),dt).reshape(2*h0+1,2040); return raw[:,ix-h0:ix+h0+1].astype(float)
    im,va=sub(d1,'>f4'),sub(d3,'>f4'); fl=flags(k,df,hb,z,r0,2*h0+1)[:,ix-h0:ix+h0+1].astype(int)
    lam,bw=wave(d,x+1,y+1)
    yy,xx=np.mgrid[r0:r0+2*h0+1,ix-h0:ix+h0+1].astype(float)
    bad=(fl&((1<<1)|(1<<2)|(1<<6)|(1<<7)|(1<<9)|(1<<10)|(1<<11)|(1<<15)|(1<<0)|(1<<19)|(1<<25)|(1<<27)))!=0
    g=np.isfinite(im)&(va>0)&~bad
    if g.sum()<60 or (~g)[h0-1:h0+2,h0-1:h0+2].sum()>2: return None
    nx,ny=w.all_world2pix(nbf[:,0],nbf[:,1],0) if len(nbf) else (np.array([]),np.array([]))
    cols=[psf(d,x,y,xx,yy),np.ones_like(xx),(xx-x)/h0,(yy-y)/h0]
    for a,b in zip(nx,ny):
        if abs(a-x)<h0+2 and abs(b-y)<h0+2 and np.hypot(a-x,b-y)>0.25: cols.append(psf(d,a,b,xx,yy))
    A=np.array([c[g] for c in cols]).T; W=1/np.sqrt(va[g]+(0.01*np.abs(im[g]))**2)
    AW=A*W[:,None]; lam_r=np.diag([0]*4+[1e-6]*(len(cols)-4))
    N=AW.T@AW; C=np.linalg.pinv(N+lam_r*np.trace(N)/len(N)); s=C@(AW.T@(im[g]*W)); chi=np.sum((im[g]*W-AW@s)**2)/max(g.sum()-len(cols),1)
    Om=(6.15/206265)**2; u=1e9*Om  # MJy/sr*sr -> uJy*1e... 1 MJy=1e12 uJy
    return lam,bw,s[0]*1e12*Om,np.sqrt(C[0,0]*max(chi,1))*1e12*Om,d,mjd,chi,k
def setoff():
    global OFF
    i=ID[len(ID)//2]; w2=WCS(fits.Header.fromstring(rng(F[(i,2)],2880,28799).decode('latin1')));OFF={}
    for d in range(1,7):
        w=WCS(fits.Header.fromstring(rng(F[(i,d)],2880,28799).decode('latin1')))
        x=w.all_pix2world([0,2039,0,2039],[0,0,2039,2039],0); q=w2.wcs_world2pix(np.c_[x[0],x[1]],0)-1019.5; OFF[d]=(q[:,0].min(),q[:,0].max(),q[:,1].min(),q[:,1].max())
def spec(ra,de,pmra=0,pmdec=0,ref=2016.0,nbr=None,dets=range(1,7),maxn=None,pool=48):
    if OFF is None: setoff()
    px,py=d2pix(ra,de); J=[]
    for d in dets:
        a=OFF[d]; s=np.where((px>a[0]-25)&(px<a[1]+25)&(py>a[2]-25)&(py<a[3]+25))[0]
        J+=[(F[(ID[i],d)],d,P[i,6]) for i in s if (ID[i],d) in F]
    nbr=np.zeros((0,2)) if nbr is None else np.asarray(nbr)
    def f(j):
        yr=2000+(j[2]-51544.5)/365.25-ref
        try: return one(j[0],j[1],(ra+pmra*yr/3600/np.cos(np.radians(de)),de+pmdec*yr/3600),nbr,j[2])
        except Exception as e: return None
    with ThreadPoolExecutor(pool) as ex: R=[r for r in ex.map(f,J) if r]
    return len(J),sorted(R)
def binned(R,n=51,lo_=0.74,hi=5.0):
    e=np.exp(np.linspace(np.log(lo_),np.log(hi),n+1));o=[]
    l=np.array([r[0] for r in R]);f=np.array([r[2] for r in R]);s=np.array([r[3] for r in R])
    for a,b in zip(e[:-1],e[1:]):
        q=(l>=a)&(l<b)&np.isfinite(s)&(s>0)
        if q.sum()==0: o.append((np.sqrt(a*b),np.nan,np.nan,0));continue
        m=np.median(f[q]);q2=q&(np.abs(f-m)<5*np.maximum(s,1.5*np.median(np.abs(f[q]-m))))
        w=1/s[q2]**2;o.append((np.sqrt(a*b),(w*f[q2]).sum()/w.sum(),w.sum()**-.5,q2.sum()))
    return np.array(o)
