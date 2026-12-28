"""Two limb-darkened stars, straight path: fit of the main eclipse in Gaia G/BP/RP, ATLAS and Pan-STARRS"""
import sys;from load import *
from scipy.optimize import least_squares
from multiprocessing import Pool
N=60;_r=(np.arange(N)+.5)/N;U={'g':.65,'bp':.75,'rp':.52,'o':.62,'c':.72,'i':.52}
def hid(d,k,u):
    """share of the light of a disc (radius 1) hidden by a disc of radius k at distance d"""
    d=np.abs(np.atleast_1d(d))[:,None];c=np.clip((d**2+_r**2-k*k)/(2*np.maximum(d,1e-9)*_r),-1,1);w=_r*(1-u*(1-np.sqrt(1-_r**2)));return (np.arccos(c)/np.pi*w).sum(1)/w.sum()
lam=dict(g=640.,bp=518.,rp=785.,o=680.,c=530.,i=752.)
def J(b,q,T=4600.):
    B=lambda t:1/(np.exp(1.43878e7/lam[b]/t)-1)
    return B(T*q)/B(T)
g=gaia();n=nights();a=atlas();p=ps1();D=[]
for r in g[(abs(g.mjd-57232.8)<4)].itertuples():
    D.append(('g',r.mjd,10**(-.4*r.g),.012))
    if r.bp>-1:D+=[('bp',r.mjd,10**(-.4*r.bp),.02),('rp',r.mjd,10**(-.4*r.rp),.015)]
for r in n[[min(x,1-x)*P<3 for x in ph(n.t)]].itertuples():
    if r.l<1.5:D.append((r.F,r.t,r.l,.08 if r.F=='o' else .06))  # one bad night (57991, twice too bright) left out
pi=p[p.filterID==3]
for r in pi[[min(x,1-x)*P<3 for x in ph(pi.obsTime)]].itertuples():D.append(('i',r.obsTime,10**(-.4*r.dm),.02))
B=np.array([d[0] for d in D]);t=np.array([d[1] for d in D]);y=np.array([d[2] for d in D]);e=np.array([d[3] for d in D])
def mod(x,k,tq):
    # x: T0,P,b(0..1 of 1+k),log rate (radii of star A per day),temperature ratio, extra light in BP, RP, scale of ATLAS
    T0_,P_,b,lv,q,xb,xr,s=x;c=np.round((t-T0_)/P_);d=np.hypot(b*(1+k),np.exp(lv)*(t-T0_-c*P_));o=np.empty(len(t))
    for f in set(B):
        j=B==f;L=J(f,q)*k*k;h=hid(d[j],k,U[f])/(1+L);h=h*(1-{'bp':xb,'rp':xr}.get(f,0));h=h*(s if f in'oc' else 1);o[j]=1-h
    return o
def one(k,j=slice(None),scan=False):
    best=None
    for b0 in(.05,.3):
        for q0 in(.8,.97):
            r=least_squares(lambda x:np.r_[((y-mod(x,k,0))/e)[j],(x[5]-.04)/.04,(x[6]-.05)/.04,(x[7]-1)/.08],[57232.77,759.66,b0,np.log((1+k)/.75),q0,.03,.04,1.],bounds=([57232.5,759.3,0,-2,.3,0,0,.7],[57233,760,1,3,1.3,.2,.2,1.3]),x_scale=[.02,.02,.1,.1,.05,.03,.03,.05],max_nfev=60)
            if best is None or r.cost<best.cost:best=r
    x=best.x;L=J('g',x[4])*k*k;b=x[2]*(1+k);T14=2*np.sqrt((1+k)**2-b*b)/np.exp(x[3]);sec=hid(b/k,1/k,.65)[0]*L/(1+L);sec0=hid(0,1/k,.65)[0]*L/(1+L)
    return k,2*best.cost,*x,T14,(1+k)/np.exp(x[3]),sec,sec0,L
if __name__=='__main__':
    print('points',len(D));
    with Pool(8) as z:R=z.map(one,np.round(np.r_[np.arange(.6,1.3,.05),1.4,1.6,1.8,2.2],2))
    for r in R:print('k %.2f chi2 %5.1f T0 %.3f P %.3f b/(1+k) %.2f T2/T1 %.3f xBP %.2f xRP %.2f ATLAS %.2f | length %.2f d, R sum/speed %.2f d, light ratio %.2f, second eclipse %.2f mag (same path) %.2f (central)'%(r[0],r[1],r[2],r[3],r[4],r[6],r[7],r[8],r[9],r[10],r[11],r[14],-2.5*np.log10(1-r[12]),-2.5*np.log10(1-r[13])))
    lo=min(r[1] for r in R);G=[r for r in R if r[1]<lo+4]
    for nm,i in(('T0',2),('P',3),('length',10),('R sum/speed',11),('T2/T1',6),('light ratio',14)):print('good fits, k %.2f to %.2f: %s %.3f to %.3f'%(G[0][0],G[-1][0],nm,min(r[i] for r in G),max(r[i] for r in G)))
    print('second eclipse %.2f to %.2f mag'%tuple(-2.5*np.log10(1-f([r[13] for r in G])) for f in(min,max)))
    gj=np.array([v in('g','bp','rp') for v in B])
    with Pool(8) as z:Q=z.starmap(one,[(k,gj) for k in(.75,.85,.95,1.,1.1,1.2)])
    for r in Q:
        m=mod(r[2:10],r[0],0);w=[(B[i],round(float(((t[i]-r[2])/759.66+.5)%1*759.66-379.83),2),round(float(y[i]),2),round(float(m[i]),2)) for i in np.flatnonzero(~gj) if y[i]<.9]
        print('Gaia only k %.2f chi2 %.1f length %.2f T0 %.3f; others (offset, light, predicted)'%(r[0],r[1],r[10],r[2]),w)
    # bootstrap of residuals at k=1
    rng=np.random.default_rng(1);js=[rng.integers(0,len(D),len(D)) for _ in range(40)]
    with Pool(8) as z:Q=np.array(z.starmap(one,[(1.,q) for q in js]))
    for nm,i in(('T0',2),('P',3),('length',10),('R sum/speed',11)):print('bootstrap',nm,'%.3f +- %.3f'%(np.median(Q[:,i]),1.48*np.median(abs(Q[:,i]-np.median(Q[:,i])))))
    nx=Q[:,2]+6*Q[:,3];print('next minimum MJD %.2f +- %.2f'%(np.median(nx),nx.std()))
    b=min(R,key=lambda r:r[1]);m=mod(b[2:10],b[0],0)
    for d,q in zip(D,m):
        if q<.97 or d[2]<.9 or abs(d[2]-q)>3*d[3]:print(d[0],round(d[1],2),'dt %.2f'%(((d[1]-b[2])/b[3]+.5)%1*b[3]-b[3]/2),'light %.2f +- %.2f model %.2f'%(d[2],d[3],q))
