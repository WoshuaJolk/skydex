import numpy as np
from astropy.io import fits
C=299792.458
class Raw:
    def __init__(s,slope,orders,match,finished):
        s.s=np.load(slope,mmap_mode='r'); s.C=np.load(orders)['C']; s.S=np.load(orders)['S']; M=np.load(match); h=fits.open(finished); t=h[1].data; s.berv=h[0].header['ESO QC BERV']
        s.W=np.asarray(t['WAVE'][0],float)/(1+s.berv/C); s.F=np.asarray(t['FLUX_EL'][0],float); b=~np.isfinite(s.F); s.F[b]=0      # telescope's own frame
        # smooth sequence of the colors at row 2048: order number fits lam = K/(m) with a quadratic correction
        lam=M[:,1]; ok=(M[:,0]>.4)&(M[:,3]>1); s.lam0=np.where(ok,lam,np.nan); s.step=M[:,3]
        n=np.r_[np.arange(0,43),np.arange(46,69)]; g=ok.copy(); g[[0]]=False
        for _ in range(4): p=np.polyfit(n[g],1/lam[g],3); r=1/lam-np.polyval(p,n); g=ok&(abs(r)*lam**2<1.5)
        s.pred=1/np.polyval(p,n); s.good=g; s.map={}
    def solve(s,i,avoid=None):
        """row <-> color for order i: local shifts of blocks of 300 rows against the finished spectrum, 3rd-order fit"""
        lw=np.log(s.W); d=lw[1]-lw[0]; y=s.S[i].astype(float); l0=np.log(s.lam0[i] if s.good[i] else s.pred[i]); st=s.step[i] if s.good[i] else 1.1; pts=[]
        p=np.array([st*d,l0])                                                      # ln lam = p0*(row-2048)+p1
        for deg,half,win in((1,40,300),(2,25,300),(3,12,250),(3,6,250)):
            pts=[]
            for c in range(300,3800,125):
                r=np.arange(c-win//2,c+win//2+1); a=y[r].copy(); 
                if avoid is not None: a[abs(r-avoid)<=7]=np.nan
                L=np.polyval(p,r-2048.); q=np.linspace(-half,half,4*half+1); m0=np.nanmedian(a)
                if not m0>3: continue
                a=a/m0-1; g=np.isfinite(a)
                if g.sum()<150 or np.nanstd(a)<.01: continue
                R=np.array([np.interp(L+x*d,lw,s.F) for x in q])
                if (np.median(R,1)<=0).any() or (R[:,g]<=0).any(): continue
                R=R/np.median(R,1)[:,None]-1; A=a[g]-a[g].mean(); B=R[:,g]-R[:,g].mean(1)[:,None]; cc=(B*A).sum(1)/np.sqrt((B**2).sum(1)*(A**2).sum()); j=int(np.nanargmax(cc))
                if cc[j]>.75 and 0<j<len(q)-1:
                    u=cc[j-1:j+2]; x=q[j]+(q[1]-q[0])*.5*(u[0]-u[2])/(u[0]-2*u[1]+u[2]); pts.append((c,np.polyval(p,c-2048.)+x*d,cc[j]))
            if len(pts)<deg+3: return None
            a=np.array(pts); g=np.ones(len(a),bool)
            for _ in range(3): p=np.polyfit(a[g,0]-2048,a[g,1],deg); r=(a[:,1]-np.polyval(p,a[:,0]-2048))/d; g=abs(r)<max(.5,3*1.48*np.median(abs(r[g])))
        s.map[i]=p; return p,1.48*np.median(abs(r[g])),int(g.sum()),len(a)
    def row(s,i,lam_bary):
        L=np.log(lam_bary/(1+s.berv/C)); r=np.arange(4096.); v=np.polyval(s.map[i],r-2048); return float(np.interp(L,v,r)) if v[0]<L<v[-1] else None
    def solve_all(s,avoid={}):
        """one joint law for all orders: ln(color x order number) = smooth function of row and order number"""
        n=np.r_[np.arange(0,43),np.arange(46,69)]; g=s.good; best=None
        for m0 in range(120,180):
            m=m0-n; v=np.log(s.lam0[g]*m[g]); p=np.polyfit(m[g],v,1); e=np.std(v-np.polyval(p,m[g]))+abs(p[0])*20
            if best is None or e<best[0]: best=(e,m0)
        s.m=best[1]-n; lw=np.log(s.W); d=lw[1]-lw[0]; X=lambda r,m:np.stack([((r-2048)/2048.)**a*((m-112)/35.)**b for a in range(6) for b in range(5) if a+b<=6],-1)
        co=None
        for rnd,(half,win,cmin) in enumerate(((30,300,.75),(20,300,.6),(10,250,.5),(5,250,.5),(4,250,.5))):
            P=[]
            for i in range(66):
                if not s.good[i]: continue
                y=s.S[i].astype(float)
                for c in range(250,3850,125):
                    r=np.arange(c-win//2,c+win//2+1); a=y[r].copy(); 
                    if i in avoid: a[abs(r-avoid[i])<=7]=np.nan
                    m0=np.nanmedian(a)
                    if not m0>3: continue
                    a=a/m0-1; L=(np.log(s.lam0[i])+s.step[i]*d*(r-2048.)) if co is None else X(r,s.m[i])@co-np.log(s.m[i])
                    if co is None and abs(c-2048)>400: continue
                    q=np.linspace(-half,half,4*half+1); g=np.isfinite(a); R=np.array([np.interp(L+x*d,lw,s.F) for x in q])
                    if (np.median(R,1)<=0).any() or (R[:,g]<=0).any() or np.nanstd(a)<.004: continue
                    R=R/np.median(R,1)[:,None]-1; A=a[g]-a[g].mean(); B=R[:,g]-R[:,g].mean(1)[:,None]; cc=(B*A).sum(1)/np.sqrt((B**2).sum(1)*(A**2).sum()); j=int(np.argmax(cc))
                    if cc[j]>cmin and 0<j<len(q)-1:
                        u=cc[j-1:j+2]; x=q[j]+(q[1]-q[0])*.5*(u[0]-u[2])/(u[0]-2*u[1]+u[2]); P.append((c,s.m[i],np.interp(0.,r-c,L)+x*d+np.log(s.m[i]),i))
            P=np.array(P); g=np.ones(len(P),bool)
            if rnd==0:   # first a simple law, as only the middle rows are known
                XX=np.stack([np.ones(len(P)),(P[:,0]-2048)/2048,(P[:,1]-112)/35,((P[:,1]-112)/35)**2,(P[:,0]-2048)/2048*(P[:,1]-112)/35],-1); idx=[0,5,1,2,6]
            else: XX=X(P[:,0],P[:,1]); idx=None
            for _ in range(6): q,*_=np.linalg.lstsq(XX[g],P[g,2],rcond=None); r=(P[:,2]-XX@q)/d; g=abs(r)<max(.4,3.5*1.48*np.median(abs(r[g])))
            if rnd==0: 
                names=[(a,b) for a in range(6) for b in range(5) if a+b<=6]; co=np.zeros(len(names)); 
                for v,ab in zip(q,((0,0),(1,0),(0,1),(0,2),(1,1))): co[names.index(ab)]=v
            else: co=q
        s.co=co; s.X=X; s.P=np.c_[P,r,g]; return len(P),int(g.sum()),1.48*np.median(abs(r[g]))
    def rows_of(s,lam_bary):
        L=np.log(lam_bary/(1+s.berv/C)); r=np.arange(4096.); o=[]
        for i in range(66):
            v=s.X(r,s.m[i])@s.co-np.log(s.m[i])
            if v[0]<L<v[-1]: o.append((i,float(np.interp(L,v,r))))
        return o
