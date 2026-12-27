"""Search for light around four asteroids in public CFHT and ZTF images (images.csv). Needs numpy, scipy, astropy.
Downloads small cutouts to ./sci, subtracts the star profile of the same frame from the object, turns every frame to north up,
stacks, and measures the light 3-9 arcsec from the centre in eight directions. CFHT frames are binned 3x3 first. Control: random stars
from the same frames with noise added to the level of the object. Position angle error from bootstrap over frames. Writes tail_result.csv."""
import csv,glob,os,urllib.request,numpy as np
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import map_coordinates,gaussian_filter,maximum_filter
import warnings; warnings.filterwarnings('ignore')
HERE=os.path.dirname(os.path.abspath(__file__))
META={q['file']:dict(q,ra=float(q['ra_deg']),dec=float(q['dec_deg'])) for q in csv.DictReader(open(os.path.join(HERE,'images.csv')))}
def load(n):
    z=os.path.join('sci',n)
    if os.path.exists(z): return
    for _ in range(4):
        try:
            b=urllib.request.urlopen(META[n]['url'],timeout=80).read()
            if b[:6]==b'SIMPLE': open(z,'wb').write(b); return
        except OSError: pass
    print('missing',n)
def cfht(f,h):
    """Chip with the object, binned 3x3 (0.56 arcsec pixels). The distortion terms are dropped, and the world coordinates are tied to the brightest peak within 3.4 arcsec of the prediction."""
    H=[x for x in fits.open(f) if x.data is not None]
    for x in H:
        w=WCS(x.header); X,Y=map(float,w.all_world2pix(h['ra'],h['dec'],0))
        if 40<X<x.data.shape[1]-40 and 40<Y<x.data.shape[0]-40: break
    d=x.data.astype(float); d[d<=0]=np.nan; ny,nx=[a//3*3 for a in d.shape]; d=d[:ny,:nx].reshape(ny//3,3,nx//3,3).mean((1,3)); k=x.header.copy()
    for a in('CRPIX1','CRPIX2'): k[a]=(k[a]-.5)/3+.5
    for a in('CD1_1','CD1_2','CD2_1','CD2_2'):
        if a in k: k[a]*=3
    for a in list(k):
        if a.startswith('PV'): del k[a]
    X=(X+.5)/3-.5; Y=(Y+.5)/3-.5; a,b=map(float,WCS(k).all_world2pix(h['ra'],h['dec'],0)); k['CRPIX1']+=X-a; k['CRPIX2']+=Y-b
    z=gaussian_filter(np.nan_to_num(d-np.nanmedian(d)),1); yy,xx=np.mgrid[:d.shape[0],:d.shape[1]]; i,j=np.unravel_index(np.where(np.hypot(xx-X,yy-Y)<6,z,-9).argmax(),z.shape)
    return d,WCS(k),float(j),float(i)
gx,gy=np.meshgrid(np.arange(-16,16.01,1.),np.arange(-16,16.01,1.)); r=np.hypot(gx,gy); pa=np.degrees(np.arctan2(gx,gy))%360   # gx = east, gy = north (arcsec)
def grid(d,w,ra,de):
    c=np.cos(np.radians(de)); x,y=w.all_world2pix(ra+gx/3600/c,de+gy/3600,0); return map_coordinates(d,[y,x],order=1,cval=np.nan)
def norm(g):
    b=np.nanmedian(g[(r>12)&(r<16)]); g=g-b; return g,g[r<2.5].sum()
def cen(d,x,y):
    for _ in range(4):
        i,j=int(round(y)),int(round(x)); s=d[i-3:i+4,j-3:j+4]
        if s.shape!=(7,7): return None
        s=np.clip(s,0,None); Y,X=np.mgrid[i-3:i+4,j-3:j+4]; W=np.exp(-((X-x)**2+(Y-y)**2)/4.5)*s
        if W.sum()<=0: return None
        x,y=x+1.6*((W*X).sum()/W.sum()-x),y+1.6*((W*Y).sum()/W.sum()-y)
    return x,y
def eins(f):
    h=META[os.path.basename(f)]; big=h['telescope']=='CFHT'
    if big: d,w,x,y=cfht(f,h); zp=26
    else: D=fits.open(f)[0]; w=WCS(D.header); d=D.data.astype(float); zp=D.header.get('MAGZP',26); x,y=map(float,w.all_world2pix(h['ra'],h['dec'],0))
    snr,satur,iso,least=(2.7,30000,14,4) if big else (6,12000,18,6)
    ok=np.isfinite(d); m=np.median(d[ok]); s=1.4826*np.median(abs(d[ok]-m)); d=np.where(ok,d-m,0)
    c=cen(d,x,y)
    if c is None or np.hypot(c[0]-x,c[1]-y)>1.5: return f,'no centre'
    ra,de=map(float,w.all_pix2world(c[0],c[1],0)); O,K=norm(grid(d,w,ra,de)); n=s*np.sqrt((r<2.5).sum())
    if K<snr*n: return f,'faint %.1f'%(K/n)
    g=gaussian_filter(d,1); P=np.argwhere((g==maximum_filter(g,9))&(g>6*s/2.8)); S=[]
    if any(3<np.hypot(j-x,i-y)<12 for i,j in P): return f,'neighbour'
    for i,j in P:
        if np.hypot(j-x,i-y)<25 or np.sort(np.hypot(P[:,1]-j,P[:,0]-i))[1]<iso: continue
        q=cen(d,float(j),float(i))
        if q is None or d[i,j]>satur: continue
        a,b=map(float,w.all_pix2world(q[0],q[1],0)); T,k=norm(grid(d,w,a,b))
        if np.isfinite(T).all() and k>(max(.4*K,8*n) if big else .5*K): S.append((k/K,T/k))
    if len(S)<least: return f,'few stars'
    bright=[t for k,t in S if k>2]; psf=np.median([t for _,t in S] if len(bright)<5 else bright,0)
    return dict(f=f,o=h['object'],d=h['utc'],b=h['band'],K=K,s=s,O=O/K,P=psf,S=S,v=(s/K)**2,zp=zp)
def stack(I,V):
    I=np.array(I); W=1/np.array(V)[:,None,None]; m=np.median(I,0); q=1.4826*np.median(abs(I-m),0)+1e-6; W=W*(abs(I-m)<4*q); return (I*W).sum(0)/W.sum(0)
SEC=[(r>=3)&(r<9)&(abs((pa-p+180)%360-180)<=22.5) for p in range(0,360,45)]
sec=lambda I:np.array([I[m].sum() for m in SEC])
def paz(I): m=(r>=3)&(r<9); v=I[m]; a=np.radians(pa[m]); return np.degrees(np.arctan2((v*np.sin(a)).sum(),(v*np.cos(a)).sum()))%360
def lauf(M,n,name,N=300):
    rng=np.random.default_rng(5)
    V=[x['v'] for x in M]; I=stack([x['O']-x['P'] for x in M],V); o=sec(I); C=[]
    for _ in range(N):
        J=[]
        for x in M:
            k,t=x['S'][rng.integers(len(x['S']))]; J.append(t-x['P']+rng.normal(0,1,t.shape)*np.sqrt(max(0,1-1/k**2))*x['s']/x['K'])
        C.append(sec(stack(J,V)))
    C=np.array(C);jk=[]
    for _ in range(N):
        q=rng.integers(len(M),size=len(M)); jk.append(paz(stack([M[i]['O']-M[i]['P'] for i in q],[M[i]['v'] for i in q])))
    z=np.exp(1j*np.radians(jk)).mean(); s=C.std(0); t=C.sum(1); sig=(o-C.mean(0))/s
    row=[name,n,len(M),round(o.sum()-t.mean(),2),round(t.std(),2),round(paz(I)),round(np.degrees(np.sqrt(-2*np.log(abs(z))))),*sig.round(1)]
    print(f"{name} {n:10s} n{len(M):3d} sigma PA0..315 {sig.round(1).tolist()} excess3-9 {o.sum()-t.mean():.2f}+-{t.std():.2f} PA {paz(I):.0f}+-{np.degrees(np.sqrt(-2*np.log(abs(z)))):.0f} sectors {o.round(2).tolist()}",flush=True); return I,row
if __name__=='__main__':
    os.makedirs('sci',exist_ok=True)
    with ThreadPoolExecutor(6) as p: list(p.map(load,META))
    with ProcessPoolExecutor(8) as p: Q=list(p.map(eins,[os.path.join('sci',n) for n in META if os.path.exists(os.path.join('sci',n))]))
    print('not used:',[q for q in Q if isinstance(q,tuple)]); J=[]
    for o in dict.fromkeys(m['object'] for m in META.values()):
        L=[q for q in Q if isinstance(q,dict) and q['o']==o]; v0=np.median([y['v'] for y in L])*.5
        for x in L: x['v']=max(x['v'],v0)
        J+=[(L,'all',o)]
        if len(L)>5: J+=[(L[::2],'even',o),(L[1::2],'odd',o)]
    with ProcessPoolExecutor(8) as e: r=list(e.map(lauf,*zip(*J)))
    with open(os.path.join(HERE,'tail_result.csv'),'w',newline='') as f:
        w=csv.writer(f); w.writerow('object sample frames extra_light_3_9_arcsec err position_angle_deg pa_err'.split()+[f'sigma_pa{p}' for p in range(0,360,45)]); w.writerows([q[1] for q in r])
    np.save('stack.npy',np.array([[stack([x['O'] for x in M],[x['v'] for x in M]),stack([x['P'] for x in M],[x['v'] for x in M]),q[0]] for (M,n,o),q in zip(J,r) if n=='all']))
