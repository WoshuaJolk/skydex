"""Fourth analysis, a separate program; nothing imported from the other three. Needs the Gaia files.   measure.py OUT.jsonl
Idea: align every visit on RP samples 21 to 45, build the flux-normalised spectra on a common grid, and at EVERY sample regress the flux on
x = sep*cos(PA-scan) and y = sep*sin(PA-scan). That gives the spectrum change per mas along and across the pair (a 'difference spectrum').
A line sitting on one star gives -slope*dL/du at H-alpha. Project the change spectrum on -dL/du after taking out smooth terms.
(The code projects first and regresses second, which gives the same number.)
Errors: bootstrap over visits (400). Sign: a source displaced by +d mas along the scan appears at +d/58.9 samples (set by the third analysis on ordinary stars with a resolved neighbour)."""
import sys,json,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
T='./'   # folder with dl/xp/<source>.parquet (Gaia DR4 per-visit spectra) and dl/scan_t, scan_a1, scan_a2.npy (time and the two scan angles of the DR4 scan law)
st,sa,sb=(np.load(T+f'dl/scan_{k}.npy',mmap_mode='r') for k in('t','a1','a2'))
U=np.arange(8.,46.,.25); PIX=58.93
def scan(tid):
    ob=(tid>>17)*204800; j=int(np.searchsorted(st,ob)); j=min(max(j,1),len(st)-1); f=(tid>>15)&3
    A=sa if f==0 else sb; w=(ob-int(st[j-1]))/(int(st[j])-int(st[j-1]))
    if not -.01<=w<=1.01 or int(st[j])-int(st[j-1])>60e9: return np.nan
    z=np.exp(1j*np.radians([A[j-1],A[j]])); return float(np.angle((1-w)*z[0]+w*z[1]))
def load(i,f=None):
    d=pd.read_parquet(f or T+f'dl/xp/{i}.parquet',filters=[('source_id','==',int(i))],columns=['transit_id','rp_pseudo_wavelength','rp_flux','rp_flux_error','rp_masked_samples']).drop_duplicates('transit_id')
    Y=[];A=[]
    for t,u,f_,e,m in d.itertuples(index=False):
        if u is None or f_ is None or len(f_)!=60: continue
        u=np.asarray(u,float);f_=np.asarray(f_,float).copy()
        if m is not None and len(m): f_[[k for k in m if k<60]]=np.nan
        k=np.isfinite(u)&np.isfinite(f_); z=(u>7)&(u<47)
        if (z&~k).any() or z.sum()<38: continue
        a=scan(int(t))
        if not np.isfinite(a): continue
        o=np.argsort(u[k]); Y.append((u[k][o],f_[k][o])); A.append(a)
    return Y,np.array(A)
from scipy.interpolate import CubicSpline
def align(V):
    n=len(V); s=np.zeros(n); g=np.ones(n); al=(U>=21)&(U<=45); sp=[CubicSpline(u,f) for u,f in V]
    Y=np.array([q(U) for q in sp]); Y/=Y[:,al].sum(1)[:,None]
    for _ in range(6):
        m=np.median(Y,0); D=np.gradient(m,U); W=1/np.sqrt(np.clip(m[al],1e-5,None)); B=np.c_[m[al],D[al],m[al]*(U[al]-33)/12]*W[:,None]; q=np.linalg.lstsq(B,(Y[:,al]*W).T,rcond=None)[0]
        s+=np.clip(-q[1]/q[0],-.4,.4); s-=np.median(s); Y=np.array([p(U+a) for p,a in zip(sp,s)]); Y/=Y[:,al].sum(1)[:,None]
    return Y,s
def slope(i,pa,rho,f=None,x0=15.85,sig=1.05,nb=400,seed=0,V=None):
    V,A=V or load(i,f)
    if len(V)<15: return None
    Y,s=align(V); m=np.median(Y,0); k=(U>=x0-4.5)&(U<=x0+5.5); g=U[k]-x0; L=np.exp(-.5*(g/sig)**2); dL=np.gradient(L,U[k]); C=np.median(m[(U>=x0+3.2)&(U<=x0+4.8)])
    # smooth terms, the mean spectrum, its derivative and the line itself are taken out of the template
    N=np.c_[m[k],np.gradient(m,U)[k],m[k]*g,m[k]*g*g,np.ones(k.sum()),L]; N/=np.sqrt((N**2).sum(0)); Q,_=np.linalg.qr(N); h=-dL; h=h-Q@(Q.T@h); proj=h/(h@h)/C*PIX
    p=Y[:,k]@proj    # one number a visit: line shift (mas) x line height
    # robust clip of single bad visits
    X=np.c_[np.ones(len(p)),np.sin(A),np.cos(A)]; ok=np.ones(len(p),bool)
    for _ in range(4): c=np.linalg.lstsq(X[ok],p[ok],rcond=None)[0]; r=p-X@c; q=1.4826*np.median(abs(r[ok]-np.median(r[ok]))); ok=abs(r)<4.5*q
    X,p=X[ok],p[ok]; rng=np.random.default_rng(seed); c=np.linalg.lstsq(X,p,rcond=None)[0]; B=[]
    for _ in range(nb): j=rng.integers(0,len(p),len(p)); B.append(np.linalg.lstsq(X[j],p[j],rcond=None)[0])
    B=np.array(B)[:,1:]; c=c[1:]; S=np.cov(B.T); a=np.radians(pa); u=np.array([np.sin(a),np.cos(a)]); v=np.array([-np.cos(a),np.sin(a)])
    # E,N = shift per unit; along the pair divide by the separation
    al_,ea=c@u/rho,np.sqrt(u@S@u)/rho; ac,ec=c@v/rho,np.sqrt(v@S@v)/rho
    return dict(id=str(i),n=int(len(p)),b=float(al_),e=float(ea),z=float(al_/ea),bt=float(ac),zt=float(ac/ec),pa=float(np.degrees(np.arctan2(c[0],c[1]))%360),chi2=float(c@np.linalg.solve(S,c)),pa_err=float(np.degrees(np.sqrt((np.array([c[1],-c[0]])@S@np.array([c[1],-c[0]])))/(c@c))))
if __name__=='__main__':
    P=''; o=open(sys.argv[1],'w')   # run where the two tables are
    for f in('emission_pairs.csv','control_pairs.csv'):
        for r in pd.read_csv(P+f,dtype={'gaia_dr4_id':str}).itertuples():
            try: x=slope(r.gaia_dr4_id,r.pa_deg,r.sep_mas)
            except Exception as e: print(r.gaia_dr4_id,repr(e)[:100]); continue
            if x: x['set']=f[:3]; o.write(json.dumps(x)+'\n'); o.flush()
    for i,n in((2067867362498337152,'WR 146'),(5978698590355238912,'WR 86'),(3372552842178783616,'nu Gem'),(2272185759996420992,'beta Cep')):
        try: x=slope(i,0,1.); x.update(set='truth',name=n); o.write(json.dumps(x)+'\n')
        except Exception as e: print(n,repr(e)[:100])
    print('DONE')
