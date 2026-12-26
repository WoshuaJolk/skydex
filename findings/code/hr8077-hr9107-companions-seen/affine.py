"""affine.py [x y sig_radial sig_across]: the red camera's true map from pixels to sky (scale, rotation, shear) from Gaia pairs at different angles (Gaia DR4 positions and
motions carried to the night). Then the place of HR 9107's companion on the sky. Model: sky (N,E) = M (x,y), M one scale + rotation, or a free 2x2 matrix."""
from fast import *; import csv,os
Rr='gaia_pairs/'
G={}
for f in ('pairs_gaiadr4.csv','pairs2_gaiadr4.csv'):
    for r in csv.DictReader(open(Rr+f)): G[int(r['source_id'])]={k:float(v) for k,v in r.items() if v and k!='source_id'}
def pred(p,s,mjd):
    a,b=G[p],G[s]; dt=(mjd-57936.875)/365.25; c=np.cos(np.radians(a['dec'])); e=np.hypot(np.hypot(b['pmra_error'],a['pmra_error'])*dt,np.hypot(b['ra_error'],a['ra_error']))
    return (b['dec']-a['dec'])*3.6e6+(b['pmdec']-a['pmdec'])*dt,(b['ra']-a['ra'])*c*3.6e6+(b['pmra']-a['pmra'])*dt,e
P=[('A',162260226605718784,162260226608005120,61019.335,['N20251210A0112','N20251210A0113'],'N20251210A0116'),
('B',276340227351323648,276340227346006656,61023.363,['N20251214A0043','N20251214A0044'],'N20251214A0050'),
('C',145921994918655488,145921999215653632,61019.429,['N20251210A0176','N20251210A0177','N20251210A0178'],'N20251210A0116'),
('D',3419115128091798272,3419115132386033280,61020.52,['N20251211A0296','N20251211A0297'],'N20251210A0116'),
('E',531679945809995776,531679950107527040,61020.299,['N20251211A0091','N20251211A0092','N20251211A0093','N20251211A0094'],'N20251210A0116')]
cen=lambda Z:Z-np.median(Z[R>.49])
rows=[]
for n,p,s,mjd,fs,cal in P:
    fs=[f for f in fs if os.path.exists(D+f+'r.npz')]
    if not fs: continue
    N_,E_,es=pred(p,s,mjd); X0,Y0=-N_/10.47,-E_/10.47; bl=[np.load(D+f+'r.npz')['PS'][k] for f in fs for k in range(4)]; C=cen(load([cal+'r'])); res=[]
    def peak(Z,hi,W=8,c0=None):
        m=(R>.015)&(R<hi)&(FX>=0); u,v=FX[m],FY[m]; a,b=u/hi,v/hi; B=np.column_stack([a**i*b**j for i in range(7) for j in range(7-i) if (i+j)%2==0]); q=Z[m]/C[m]; w=1/(1+(R[m]/(.6*hi))**4)
        co=np.linalg.lstsq(B*w[:,None],q*w,rcond=None)[0]; d=(q-B@co)*w*w
        f=lambda gx,gy:((np.exp(2j*np.pi*v[:,None]*gy[None])*d[:,None]).T@np.exp(2j*np.pi*u[:,None]*gx[None])).real
        x0,y0=(X0,Y0) if c0 is None else c0; g=np.arange(-W,W+.01,.5) if c0 is None else np.arange(-2,2.01,.5); A=f(x0+g,y0+g); j=np.unravel_index(A.argmax(),A.shape); x,y=x0+g[j[1]],y0+g[j[0]]; sn=A.max()/A.std()
        for st in (.15,.04,.01):
            h=np.arange(-4,5)*st; Q=f(x+h,y+h); j=np.unravel_index(Q.argmax(),Q.shape); x+=h[j[1]]; y+=h[j[0]]
        return x,y,sn
    for hi in (.18,.25,.32):
        x,y,sn=peak(cen(sum(bl)/len(bl)),hi); k=len(bl); J=np.array([peak(cen(sum(bl[:i]+bl[i+1:])/(k-1)),hi,c0=(x,y))[:2] for i in range(k)]); e=np.sqrt((k-1)/k*((J-J.mean(0))**2).sum(0)); res.append((x,y,*e,sn))
    b=min(res,key=lambda r:np.hypot(r[2],r[3])); l=np.hypot(*b[:2]); s_=np.hypot(N_,E_); an=(np.degrees(np.arctan2(-b[1],-b[0]))-np.degrees(np.arctan2(E_,N_))+90)%180-90
    print('pair %s: Gaia N %.1f E %.1f mas (+-%.1f), sep %.1f; peaks'%(n,N_,E_,es,s_),[(round(float(r[0]),2),round(float(r[1]),2),round(float(r[4]),1)) for r in res],'best (%.2f+-%.2f, %.2f+-%.2f) detector angle %.0f deg -> %.3f mas/px, header angle minus Gaia %.2f'%(b[0],b[2],b[1],b[3],np.degrees(np.arctan2(b[1],b[0]))%180,s_/l,an),flush=True)
    rows.append((b[0],b[1],N_,E_,max(np.hypot(b[2],b[3]),.1),es))
rows=[r for r in rows if r[5]<2]   # pair D left out: its brighter star is itself an unresolved binary (RUWE 7.7), so its predicted place is uncertain by more than 2 mas
rows=np.array(rows); X=rows[:,:2]; S=rows[:,2:4]; w=1/np.hypot(rows[:,4]*10.5,rows[:,5])
def fitM(X,S,w,gen):
    if gen: return np.linalg.lstsq(X*w[:,None],S*w[:,None],rcond=None)[0].T
    A=np.vstack([np.column_stack([-X[:,0],-X[:,1]])*w[:,None],np.column_stack([-X[:,1],X[:,0]])*w[:,None]]); a,b=np.linalg.lstsq(A,np.r_[S[:,0]*w,S[:,1]*w],rcond=None)[0]; return np.array([[-a,-b],[b,-a]])
av=[float(v) for v in sys.argv[1:]] if len(sys.argv)>1 else [-4.96,6.63,.13,.10]
for gen in (False,True):
    if gen and len(X)<3: continue
    M=fitM(X,S,w,gen); r=(X@M.T-S); print('general matrix' if gen else 'one scale + rotation',M.round(3).tolist(),'misfits (mas):',np.round(np.hypot(*r.T),1).tolist(),'chi2 %.1f'%((r*w[:,None])**2).sum()); rng=np.random.default_rng(3); O=[]; v=np.array(av[:2]); u=v/np.hypot(*v)
    for k in range(4000):
        M_=fitM(X+rng.normal(size=X.shape)*rows[:,4:5]/np.sqrt(2),S+rng.normal(size=S.shape)*rows[:,5:6]/np.sqrt(2),w,gen); q=v+u*rng.normal(0,av[2])+np.array([-u[1],u[0]])*rng.normal(0,av[3]); n,e=-(M_@q); O.append((np.hypot(n,e),np.degrees(np.arctan2(e,n))%360))   # minus: the companion lies at -s (side.py)
    O=np.array(O); print('   HR 9107 companion: separation %.1f +- %.1f mas, position angle %.2f +- %.2f deg'%(O[:,0].mean(),O[:,0].std(),O[:,1].mean(),O[:,1].std()))
