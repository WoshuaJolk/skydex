"""measure for streaks as well: t = sum of all pixels within 5 rows of the place that stand more than 4 times their scatter above the level of their own row (median of the other columns), divided by the page's height; practice: streak.py FILE PARTNER HEIGHT LIGHT"""
from shape import *
def streak(A):
    def g(x,P,f,rng):
        z=np.zeros_like(P); E=A*f[abs(x)<=2].mean()*4.5; share=P[abs(x)<=2].mean(0); on=np.flatnonzero(share>.3*share.max()); a0=int(np.argmin(abs(x))); n=rng.integers(3,11); th=rng.uniform(0,np.pi); c0=rng.choice(on[2:-2]); s=np.linspace(-n/2,n/2,6*n)
        for q in s:
            a,c=a0+q*np.sin(th),c0+q*np.cos(th); a1,c1=int(np.floor(a)),int(np.floor(c)); fa,fc=a-a1,c-c1
            for da,wa in((0,1-fa),(1,fa)):
                for dc,wc in((0,1-fc),(1,fc)):
                    if 0<=a1+da<P.shape[0] and 0<=c1+dc<P.shape[1]: z[a1+da,c1+dc]+=wa*wc
        return z/z.sum()*E
    return g
def total(u,A):
    x,D,P=u['x'],u['D'],u['P']; ref=(abs(x)>=8)&(abs(x)<=25); share=P[abs(x)<=4].mean(0); on=share>.15*share.max(); lev=np.nanmedian((D/np.where(P>0,P,np.nan))[:,on],1); Z=D-lev[:,None]*P; sg=1.48*np.median(abs(Z[ref]),0); near=(abs(x)<=5)[:,None]&on[None]; hot=near&(Z>4*np.maximum(sg,np.median(sg[on]))[None]); page=u['page']; c=float((Z*x[:,None])[hot].sum()/Z[hot].sum()) if hot.any() else 9.; return float(Z[hot].sum()/page),int(hot.sum()),c,Z,hot
def values2(L,A,level,n=200,seed=12):
    rng=np.random.default_rng(seed); out={}
    for name,mk in(('nothing',None),('line',line),('hit',hit),('streak',streak)):
        o=[]; t=0
        while len(o)<n and t<5000:
            t+=1; i=int(rng.choice(66)); r=rng.uniform(300,3800); lv=np.median(L.R.S[i][int(r)-20:int(r)+21])
            if lv<.5*level: continue
            u=L.place(i,r,A,mk(A) if mk else None,rng)
            if u: o.append(total(u,A)[:3])
        out[name]=np.array(o)
    return out
if __name__=='__main__':
    n,o,A,level=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); R,O=Raw2(n),Raw2(o); W,F,K=star(n); Wo,Fo,Ko=star(o); L=Pair(R,O,W,F,Wo,Fo); V=values2(L,A,level)
    for k,v in V.items(): print(n,o,A,'%-8s t 1 5 25 50 75 95 of 100'%k,np.percentile(v[:,0],[1,5,25,50,75,95]).round(2),'| share above .3 .4 .5 .6 with its middle within 2 rows:',[round(float(((v[:,0]>=m)&(abs(v[:,2])<=2)).mean()),3) for m in(.3,.4,.5,.6)],'| below .25 (any middle)',round(float((v[:,0]<.25).mean()),3))
