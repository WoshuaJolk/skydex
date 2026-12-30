import sys; sys.path.insert(0,'look'); from lib import *
class Look:
    def __init__(s,R,W,F):   # W,F: finished spectrum used as "the star" (its own barycentric colors, moved to this exposure's frame before)
        s.R=R; s.lw=np.log(W); s.F=F
    def place(s,i,r0,A,plant=None,rng=None):
        R=s.R; r1=int(round(r0)); rows=np.arange(r1-28,r1+29)
        if rows[0]<4 or rows[-1]>4091: return None
        cen=R.C[i][rows]; j0=int(round(R.C[i][r1])); cols=np.arange(j0-13,j0+14); p=np.array(R.s[rows[0]:rows[-1]+1,cols[0]:cols[-1]+1],float)
        u=cols[None]-cen[:,None]; dark=np.median(np.where(abs(u)>11.5,p,np.nan)[:, :],axis=1) if False else np.nanmedian(np.where(abs(u)>11.5,p,np.nan)); p=p-dark
        L=R.X(rows.astype(float),R.m[i])@R.co-np.log(R.m[i]); f=np.interp(L,s.lw,s.F)
        if (f<=0).any(): return None
        x=rows-r0; ref=(abs(x)>=8)&(abs(x)<=25)
        S=p.sum(1); k=np.polyfit(x[ref],S[ref]/f[ref],1); f=f*np.polyval(k,x)           # star's light per row in the picture's units
        P=np.empty_like(p); q=p/f[:,None]
        for c in range(p.shape[1]):
            g=ref.copy()
            for _ in range(3): z=np.polyfit(x[g],q[g,c],1); d=q[:,c]-np.polyval(z,x); g=ref&(abs(d)<4*1.48*np.median(abs(d[ref]))+1e-9)
            P[:,c]=np.polyval(z,x)
        star=P*f[:,None]; 
        if plant is not None: p=p+plant(x,P,f,rng)
        D=p-star; res=D[ref]; sig=np.sqrt(np.maximum(.03**2,0)+ (1.48*np.median(abs(res),0))**2)       # noise per column from the same rows
        near=abs(x)<=4; share=P[near].mean(0); share=np.clip(share,0,None)/np.clip(share,0,None).sum(); on=share>.25*share.max(); cum=np.cumsum(share); t=np.digitize(cum-share/2,[1/3,2/3])
        page=A*f[abs(x)<=2].mean()*4.5; E=D[near].sum(); eE=np.sqrt(near.sum()*(sig**2).sum()); T=np.array([D[near][:,t==a].sum()/share[t==a].sum() for a in range(3)]); eT=np.array([np.sqrt(near.sum()*(sig[t==a]**2).sum())/share[t==a].sum() for a in range(3)])
        # patch: against what the other columns of the same rows say
        best=(-9,)
        for a in np.flatnonzero(abs(x)<=5)[1:-1]:
            for c in np.flatnonzero(on):
                if c<1 or c>p.shape[1]-2: continue
                o=on.copy(); o[c-1:c+2]=False; rr=slice(a-1,a+2); lev=np.median(D[rr][:,o]/P[rr][:,o],1); v=(D[rr,c-1:c+2]-lev[:,None]*P[rr,c-1:c+2]).sum(); e=np.sqrt(3*(sig[c-1:c+2]**2).sum()*1.3)
                if v>best[0]: best=(v,e,a,c)
        v,e,a,c=best; tc=t[c]; oth=[T[b] for b in range(3) if b!=tc]
        if E<.5*page: ans='absent'
        elif all(.5*E<=z<=1.5*E for z in T) and v<.25*E: ans='light'
        elif v>=.5*E and v>=5*e and all(z<.5*E for z in oth): ans='hit'
        else: ans='unclear'
        return dict(ans=ans,E=E/page,eE=eE/page,T=(T/page).round(2),eT=(eT/page).round(2),patch=v/page,epatch=e/page,row=float(x[a]),col=int(cols[c]),level=float(f[abs(x)<=2].mean()),D=D,P=P,x=x,cols=cols)
def line(A):
    def g(x,P,f,rng): 
        w=4.2/2.3548; q=np.exp(-.5*((x-rng.uniform(-.5,.5))/w)**2); L=A*f[:,None]*q[:,None]*np.clip(P,0,None); return L+rng.normal(0,1,L.shape)*np.sqrt(L*.0022)
    return g
def hit(A):
    def g(x,P,f,rng):
        z=np.zeros_like(P); E=A*f[abs(x)<=2].mean()*4.5; share=P[abs(x)<=2].mean(0); c=rng.choice(np.flatnonzero(share>.5*share.max())); a=int(np.argmin(abs(x)))+rng.integers(-1,2); k=[(0,0)]; 
        for _ in range(rng.integers(1,4)): 
            b=k[rng.integers(len(k))]; n=(b[0]+rng.integers(-1,2),b[1]+rng.integers(-1,2)); 
            if n not in k and max(abs(n[0]),abs(n[1]))<=1: k.append(n)
        if len(k)==1: k.append((0,1))
        w=rng.dirichlet(np.ones(len(k))*2)
        for (d,h),v in zip(k,w): z[a+d,c+h]+=E*v
        return z
    return g
def tests(R,L,A,level,n=200,seed=7,avoid=None):
    rng=np.random.default_rng(seed); out={}
    for name,mk in(('line',line),('hit',hit)):
        c={}; k=0; tries=0
        while k<n and tries<4000:
            tries+=1; i=int(rng.choice(np.flatnonzero(R.good))); r=rng.uniform(300,3800)
            if avoid and any(abs(r-b)<60 and i==a for a,b in avoid): continue
            lv=np.median(R.S[i][int(r)-20:int(r)+21])
            if lv<.5*level: continue
            o=L.place(i,r,A,mk(A),rng)
            if o is None: continue
            c[o['ans']]=c.get(o['ans'],0)+1; k+=1
        out[name]=c
    return out
