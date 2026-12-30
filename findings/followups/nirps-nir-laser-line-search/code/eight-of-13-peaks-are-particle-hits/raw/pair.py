"""Light or hit, with a second raw picture of the same star. pair.py test FILE PARTNER HEIGHT [ORDERLIGHT]  (078, 051, 075: folders raw/rNNN or look for 078)"""
import sys; sys.path.insert(0,'look'); from judge import *; from scipy.signal import find_peaks; from scipy.ndimage import median_filter
FI={'078':('look/slope.npy','look/orders.npz','raw/ADP.2025-04-16T12_59_30.403')}
def files(n): return FI.get(n) or (f'raw/r{int(n)}/slope.npy',f'raw/r{int(n)}/orders.npz',f'raw/r{int(n)}/finished.fits')
class Raw2(Raw):
    """the law of number 078 as start, refined on this file in two rounds"""
    def __init__(s,n):
        a,b,c=files(n); s.s=np.load(a,mmap_mode='r'); z=np.load(b); s.C,s.S=z['C'],z['S']; h=fits.open(c); t=h[1].data; s.berv=h[0].header['ESO QC BERV']; s.W=np.asarray(t['WAVE'][0],float)/(1+s.berv/C); s.F=np.asarray(t['FLUX_EL'][0],float); s.F[~np.isfinite(s.F)]=0
        L=np.load('look/law.npz'); co=L['co']; s.m=L['m']; s.X=X=lambda r,m:np.stack([((r-2048)/2048.)**a*((m-112)/35.)**b for a in range(6) for b in range(5) if a+b<=6],-1); lw=np.log(s.W); d=lw[1]-lw[0]; s.good=np.ones(66,bool)
        for half,win,cmin in((8,250,.5),(4,250,.5)):
            P=[]
            for i in range(66):
                y=s.S[i].astype(float)
                for c in range(250,3850,125):
                    r=np.arange(c-win//2,c+win//2+1); a=y[r]; m0=np.nanmedian(a)
                    if not m0>3: continue
                    a=a/m0-1; L=X(r,s.m[i])@co-np.log(s.m[i]); q=np.linspace(-half,half,4*half+1); R=np.array([np.interp(L+x*d,lw,s.F) for x in q])
                    if (np.median(R,1)<=0).any() or (R<=0).any() or np.nanstd(a)<.004: continue
                    R=R/np.median(R,1)[:,None]-1; A=a-a.mean(); B=R-R.mean(1)[:,None]; cc=(B*A).sum(1)/np.sqrt((B**2).sum(1)*(A**2).sum()); j=int(np.argmax(cc))
                    if cc[j]>cmin and 0<j<len(q)-1: u=cc[j-1:j+2]; x=q[j]+(q[1]-q[0])*.5*(u[0]-u[2])/(u[0]-2*u[1]+u[2]); P.append((c,s.m[i],np.interp(0.,r-c,L)+x*d+np.log(s.m[i]),i))
            P=np.array(P); g=np.ones(len(P),bool); XX=X(P[:,0],P[:,1])
            for _ in range(6): q,*_=np.linalg.lstsq(XX[g],P[g,2],rcond=None); r=(P[:,2]-XX@q)/d; g=abs(r)<max(.4,3.5*1.48*np.median(abs(r[g])))
            co=q
        s.co=co; s.fit=(len(P),int(g.sum()),1.48*np.median(abs(r[g])))
class Pair(Look):
    def __init__(s,R,O,W,F,WO=None,FO=None):   # R: the picture judged, O: the partner; star's spectrum in each telescope frame
        super().__init__(R,W,F); s.O=O; s.lwo=np.log(W if WO is None else WO); s.Fo=F if FO is None else FO
    def model(s,R,lw,F,i,rows,cols,r0):
        p=np.array(R.s[rows[0]:rows[-1]+1,cols[0]:cols[-1]+1],float); cen=R.C[i][rows]; u=cols[None]-cen[:,None]; p=p-np.nanmedian(np.where(abs(u)>11.5,p,np.nan)); L=R.X(rows.astype(float),R.m[i])@R.co-np.log(R.m[i]); f=np.interp(L,lw,F)
        if (f<=0).any(): return None
        x=rows-r0; ref=(abs(x)>=8)&(abs(x)<=25); S=p.sum(1); f=f*np.polyval(np.polyfit(x[ref],S[ref]/f[ref],1),x); P=np.empty_like(p); q=p/f[:,None]
        for c in range(p.shape[1]):
            g=ref.copy()
            for _ in range(3): z=np.polyfit(x[g],q[g,c],1); d=q[:,c]-np.polyval(z,x); g=ref&(abs(d)<4*1.48*np.median(abs(d[ref]))+1e-9)
            P[:,c]=np.polyval(z,x)
        return p,P,f,x,ref
    def place(s,i,r0,A,plant=None,rng=None):
        R=s.R; r1=int(round(r0)); rows=np.arange(r1-28,r1+29)
        if rows[0]<4 or rows[-1]>4091: return None
        j0=int(round(R.C[i][r1])); cols=np.arange(j0-13,j0+14); a=s.model(R,s.lw,s.F,i,rows,cols,r0); b=s.model(s.O,s.lwo,s.Fo,i,rows,cols,r0)
        if a is None or b is None: return None
        p,P,f,x,ref=a; pb,Pb,fb,_,_=b; mb=Pb*fb[:,None]; on0=P[abs(x)<=4].mean(0); on0=on0>.1*on0.max(); k=np.where(on0[None],np.clip(pb/np.where(abs(mb)>1e-6,mb,1e-6),.5,1.5),1.); star=P*f[:,None]*k
        if plant is not None: p=p+plant(x,P*k,f,rng)
        D=p-star; res=D[ref]; sig=1.48*np.median(abs(res-np.median(res,0)),0); D=D-np.median(res,0); near=abs(x)<=4; share=np.clip(P[near].mean(0),0,None); share=share/share.sum(); on=share>.25*share.max(); cum=np.cumsum(share); t=np.digitize(cum-share/2,[1/3,2/3])
        page=A*f[abs(x)<=2].mean()*4.5; E=D[near].sum(); eE=np.sqrt(near.sum()*(sig**2).sum()); T=np.array([D[near][:,t==a].sum()/share[t==a].sum() for a in range(3)]); eT=np.array([np.sqrt(near.sum()*(sig[t==a]**2).sum())/share[t==a].sum() for a in range(3)]); best=None
        for a in np.flatnonzero(abs(x)<=5)[1:-1]:
            for c in np.flatnonzero(on):
                if c<1 or c>p.shape[1]-2: continue
                o=on.copy(); o[c-1:c+2]=False; rr=slice(a-1,a+2); lev=np.median(D[rr][:,o]/P[rr][:,o],1); v=(D[rr,c-1:c+2]-lev[:,None]*P[rr,c-1:c+2]).sum(); e=np.sqrt(3*(sig[c-1:c+2]**2).sum()*1.3)
                if np.isfinite(v) and (best is None or v>best[0]): best=(v,e,a,c)
        if best is None: return None
        v,e,a,c=best; tc=t[c]; oth=[T[b] for b in range(3) if b!=tc]
        if E<.5*page: ans='absent'
        elif all(.5*E<=z<=1.5*E for z in T) and v<.25*E: ans='light'
        elif v>=.5*E and v>=5*e and all(z<.5*E for z in oth): ans='hit'
        else: ans='unclear'
        return dict(ans=ans,page=page,E=E/page,eE=eE/page,T=(T/page).round(2),eT=(eT/page).round(2),patch=v/page,epatch=e/page,row=float(x[a]),col=int(cols[c]),level=float(f[abs(x)<=2].mean()),D=D,P=P,x=x,cols=cols)
def star(n):    # the star's spectrum of a file in that file's own telescope frame
    h=fits.open(files(n)[2]); t=h[1].data; return np.asarray(t['WAVE'][0],float)/(1+h[0].header['ESO QC BERV']/C),np.nan_to_num(np.asarray(t['FLUX_EL'][0],float)),np.nan_to_num(np.asarray(t['FLUX_EL_SKYSUB'][0],float))
if __name__=='__main__':
    _,what,n,o,A,level=sys.argv; A,level=float(A),float(level); R,O=Raw2(n),Raw2(o); print('color law: blocks, used, scatter',R.fit,O.fit); W,F,K=star(n); Wo,Fo,Ko=star(o)
    L=Pair(R,O,W,F,Wo,Fo); print('planted, height',A,tests(R,L,A,level),flush=True)
    G=Pair(R,O,W,K,Wo,Fo); sky=F-K; m=median_filter(K,301); q=np.where(m>300,sky/np.maximum(m,1),0); pk,_=find_peaks(q,height=.03,distance=12); c={}
    for k in pk:
        if np.sort(abs(pk-k))[1]<40: continue
        for i,r in R.rows_of(R.W[k]*(1+R.berv/C)):
            if np.median(R.S[i][max(0,int(r)-20):int(r)+21])<25: continue
            u=G.place(i,r,q[k])
            if u: c[u['ans']]=c.get(u['ans'],0)+1
    print('airglow, with the glow in the model of the partner:',c)
