"""lithium, H-alpha and speed from an ESPaDOnS spectrum (marks: see README.md). Put the files from the Canadian Astronomy Data Centre into spec/"""
import sys,numpy as np
from astropy.io import fits
C=299792.458
def read(i):
    d=fits.open(f'spec/{i}i.fits')[0].data; w,s,e=d[0]*10,d[1],d[4]; k=np.isfinite(s)&(e>0); o=np.r_[0,np.where(np.diff(w)<-1)[0]+1,len(w)]; return [(w[a:b][k[a:b]],s[a:b][k[a:b]],e[a:b][k[a:b]]) for a,b in zip(o,o[1:])]
def part(S,a,b):
    "the order that covers a..b with the smallest errors"
    Q=[(w,s,e) for w,s,e in S if w.min()<a-3 and w.max()>b+3]; 
    if not Q: return None
    w,s,e=min(Q,key=lambda q:np.median(q[2][(q[0]>a)&(q[0]<b)]/np.maximum(q[1][(q[0]>a)&(q[0]<b)],1e-3))); k=(w>a)&(w<b); return w[k],s[k],e[k]
def norm(w,s,e):
    x=(w-w.mean())/np.ptp(w); k=np.ones(len(w),bool)
    for _ in range(12):
        p=np.polyfit(x[k],s[k],2); r=s-np.polyval(p,x); u=np.std(r[k]); k=(r>-.7*u)&(r<3*u)
    m=np.polyval(p,x); return s/m,e/m
def ew(S,v,line,half,cont=6.):
    "width in milliangstrom, error; v in km/s, zero in the star's own frame"
    L=line*(1+v/C); q=part(S,L-cont-half,L+cont+half)
    if q is None: return np.nan,np.nan
    w,s,e=q; o=(abs(w-L)>half+.2); x=w-L; r=s/np.median(s); p=np.polyfit(x[o],r[o],1); up=o&(r-np.polyval(p,x)>-np.std(r[o])*.5); p=np.polyfit(x[up],r[up],1); f=r/np.polyval(p,x); er=np.maximum(e/np.median(s),0)
    k=abs(w-L)<=half; dw=np.gradient(w); d=1-f; base=np.std(d[o]); return 1e3*np.sum(d[k]*dw[k]),1e3*np.sqrt(np.sum(np.maximum(er[k],base*.5)**2*dw[k]**2))
def cross(A,B,n0=8,n1=26):
    "speed of A against B: the same orders in both, correlation added up"
    K=np.arange(-300,301); T=0
    for a,b in list(zip(A,B))[n0:n1]:
        lo,hi=max(a[0].min(),b[0].min())+3,min(a[0].max(),b[0].max())-3
        if lo<5880<hi or lo<6290<hi or 6860<hi and lo<6940: continue          # sodium of the night sky, oxygen of the air
        g=np.exp(np.arange(np.log(lo),np.log(hi),1.5/C)); f=[]
        for q in(a,b): n,_=norm(*q); f.append(np.interp(g,q[0],np.clip(n,.2,1.1))-1)
        T=T+np.array([np.corrcoef(f[0][300:-300],np.roll(f[1],k)[300:-300])[0,1] for k in K])
    i=int(np.argmax(T)); return K[i]*1.5,T[i]/np.median(abs(T))
if __name__=='__main__':
    S={i:read(i) for i in('3107545','3107103','3107546')}
    print([ '%.0f-%.0f'%(o[0].min(),o[0].max()) for o in S['3107545']][20:])
    print('3107546 against 3107103',cross(S['3107546'],S['3107103'])); print('3107545 against 3107546',cross(S['3107545'],S['3107546']))
    for i in S:                                     # own speed from strong lines
        T=[]; V=np.arange(-200,201,2.)
        for v in V: T.append(np.nansum([ew(S[i],v,L,.35,3)[0] for L in(6717.681,6439.075,6462.567,6393.601,6430.846,6494.98,6122.217,6162.173,6102.723)]))
        T=np.array(T); print(i,'speed from nine strong lines',V[T.argmax()],'sum %.0f'%T.max(),'typical %.0f +- %.0f'%(np.median(T),1.48*np.median(abs(T-np.median(T)))))
