"""Star 2, controls. Planted speeds on Gaia's dates with Gaia's errors: true orbit 124 d or 369 d; which of the two wins? Redrawn speeds: period, e, K, and the speeds predicted for LAMOST."""
import sys
from star2 import *
qg=(float(O[ID['g']]['period']),float(O[ID['g']]['eccentricity']),np.radians(float(O[ID['g']]['arg_periastron'])),float(O[ID['g']]['t_periastron']))
def loc(a,starts=3):       # local fit near given orbits
    t,v,e,qs,w=a;b=None
    for q0 in qs:
        r=least_squares(lambda q:vfit((q[0],np.clip(q[1],0,.92),q[2],q[3]),t,v,e)[0],q0,bounds=([q0[0]*(1-w),-.01,q0[2]-7,q0[3]-q0[0]],[q0[0]*(1+w),.93,q0[2]+7,q0[3]+q0[0]]),x_scale=(q0[0]*.005,.05,.3,q0[0]*.03),max_nfev=40)
        if b is None or 2*r.cost<b[0]:b=(2*r.cost,tuple(r.x))
    return b
def grid(P,e=(.3,.65)):return [(P*f,a,w,g*P) for f in(.99,1,1.01) for a in e for w in(.5,2.6,4.7) for g in(0,.33,.67)]
def one(a):
    v,mode=a
    if mode=='pl':A=loc((T,v,E,grid(124.1),.04));B_=loc((T,v,E,grid(367.),.06));return A[0],B_[0]
    A=loc((T[v],V[v],E[v],[Q1,(Q1[0]*.997,*Q1[1:]),(Q1[0]*1.003,*Q1[1:])],.04));q=A[1];p=vfit(q,T[v],V[v],E[v])[1];return (q[0],q[1],p[1],*(p[0]+p[1]*shape(q,LT)))
LT=np.array([2456226.28,2456595.28,2456680.08,2457030.11])-2457936.875
c1,Q1=loc((T,V,E,grid(124.1),.03));c2,Q2=loc((T,V,E,grid(367.),.03))
if __name__=='__main__':
    p1=vfit(Q1,T,V,E)[1];p2=vfit(Q2,T,V,E)[1];print('real speeds: 124 d orbit chi2 %.1f (P %.2f e %.2f K %.1f mean %.1f), 367 d orbit %.1f (P %.1f): difference %.1f, 36 speeds'%(c1,Q1[0],Q1[1],p1[1],p1[0],c2,Q2[0],c2-c1))
    print('predicted for LAMOST 2012, 2013, Jan 2014, Jan 2015:',np.round(p1[0]+p1[1]*shape(Q1,LT),1),'published orbit',np.round((lambda p:p[0]+p[1]*shape(qg,LT))(vfit(qg,T,V,E)[1]),1))
    r=np.random.default_rng(1);m1=p1[0]+p1[1]*shape(Q1,T);m2=p2[0]+p2[1]*shape(Q2,T);n=40
    with Pool(8) as p:X=np.array(p.map(one,[(m1+r.normal(0,E),'pl') for _ in range(n)]+[(m2+r.normal(0,E),'pl') for _ in range(n)],chunksize=2));B=np.array([z for z in p.map(one,[(r.integers(0,len(T),len(T)),'bo') for _ in range(160)],chunksize=4)])
    a,b=X[:n],X[n:];print('planted 124 d: 124 wins %d of %d, median gain %.0f | planted 367 d: 124 wins %d of %d, largest gain of 124 %.1f, median %.0f (real %.1f)'%((a[:,0]<a[:,1]).sum(),n,np.median(a[:,1]-a[:,0]),(b[:,0]<b[:,1]).sum(),n,(b[:,1]-b[:,0]).max(),np.median(b[:,1]-b[:,0]),c2-c1))
    for i,nm in enumerate(('P','e','K','2012','2013','Jan 2014','Jan 2015')):print('   redrawn %s %.2f (%.2f to %.2f)'%(nm,*np.percentile(B[:,i],[50,16,84])))
    np.save('q124.npy',np.array(Q1))
