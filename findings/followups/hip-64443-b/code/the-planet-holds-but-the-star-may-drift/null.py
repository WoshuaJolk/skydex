# fakes without drift: one planet, normal jump (46 +- 13 from star to star), noise as fitted. how large do jump and drift come out?
import numpy as np, fit as T
from multiprocessing import Pool
f0=T.F(jump=(46,13)); b0=f0.fit(n=8); q=b0.x; P=np.exp(q[0]); a=T.a0(q[6],P); x,z,_=T.cols(T.tg,P,q[1],q[2]); w,Om,ci=q[3],q[4],q[5]; aa=x*np.cos(w)-z*np.sin(w); bb=x*np.sin(w)+z*np.cos(w); sky=a*(T.s_*(aa*np.sin(Om)+bb*np.cos(Om)*ci)+T.c_*(aa*np.cos(Om)-bb*np.sin(Om)*ci)); rv=T.kamp(q[6],np.arccos(ci),P,q[1])*T.vshape(T.tv,P,q[1],q[2],w)
def job(k):
    h=np.random.default_rng(k); y0=T.y; r=[]
    s=np.hypot(T.he,np.where(T.era==1,6,18)); v=rv+h.normal(0,s)+T.era*h.normal(46,13); T.SP['fake']=(v,T.he); T.JIT['fake']=(18.,6.); yy=sky+h.normal(0,T.ey)
    out=[]
    for kw in(dict(),dict(jump=(46,13)),dict(jump=(46,13),trend=True)):
        f=T.F(sp='fake',**kw); f.y=yy/T.ey; b=f.fit(seeds=[q],n=3,rng=k); L,e=f.parts(b.x,True); out+=[L[1]-L[0],2*b.cost,L[-1]]
    return out[0],out[4]-out[7],out[8]
if __name__=='__main__':
    with Pool(8) as p: R=np.array(p.map(job,range(400)))
    np.savetxt('null_out.csv',R,fmt='%.3f',delimiter=','); print('400 fakes, no drift: fitted free jump median %.1f, 16-84%% %.1f to %.1f; 96.5 or more: %d'%(np.median(R[:,0]),*np.percentile(R[:,0],[16,84]),(R[:,0]>=96.5).sum()))
    r=[]
    for tr in(False,True): f=T.F(jump=(46,13),trend=tr); b=f.fit(n=8); r.append(2*b.cost); L,e=f.parts(b.x,True)
    print('real: drift improves chi2 by %.1f, %.2f +- %.2f m/s/yr; fakes at least as good: %d, with positive drift: %d'%(r[0]-r[1],L[2],e[2],(R[:,1]>=r[0]-r[1]).sum(),((R[:,1]>=r[0]-r[1])&(R[:,2]>0)).sum()))
