# Write DE440 Chebyshev coefficients (1985-2105) and collocation tables for the C integrator.
import numpy as np, struct, naif_de440
from jplephem.spk import SPK
from numpy.polynomial import legendre as L, polynomial as P
k=SPK.open(naif_de440.de440); J0,J1=2341900.5,2490600.5
order=[(0,10),(0,1),(0,2),(0,3),(3,301),(3,399),(0,4),(0,5),(0,6),(0,7),(0,8)]
with open('eph.bin','wb') as f:
    for c,t in order:
        s=k[c,t]; init,intlen,co=s.load_array()
        init=init/86400+2451545.0 if init<1e9 and abs(init)>1e7 else init
        step=intlen if intlen<1000 else intlen/86400
        i0=int((J0-init)//step); i1=int((J1-init)//step)+1
        co=np.asarray(co)[:,i0:i1+1,:]                    # xyz, interval, coef
        # check coefficient order using a direct evaluation
        T=2461400.7; i=int((T-init)//step); u=2*(T-init-i*step)/step-1
        a=[np.polynomial.chebyshev.chebval(u,np.asarray(s.load_array()[2])[d,i]) for d in range(3)]
        b=[np.polynomial.chebyshev.chebval(u,np.asarray(s.load_array()[2])[d,i][::-1]) for d in range(3)]
        tr=s.compute(T); rev=np.abs(np.array(b)-tr).max()<np.abs(np.array(a)-tr).max()
        assert min(np.abs(np.array(a)-tr).max(),np.abs(np.array(b)-tr).max())<1e-3,(c,t,a,b,tr)
        if rev: co=co[:,:,::-1]
        co=np.ascontiguousarray(co.transpose(1,0,2))      # interval, xyz, coef
        f.write(struct.pack('ddii',init+i0*step,step,co.shape[0],co.shape[2])); f.write(co.astype('f8').tobytes())
        print(c,t,step,co.shape,'reversed' if rev else 'plain')
n=8; x,_=L.leggauss(n); c=(x+1)/2
V=np.vander(c,n,increasing=True); Vi=np.linalg.inv(V)      # monomial coefs alpha = Vi a
def rowx(t): return np.array([t**(m+2)/((m+1)*(m+2)) for m in range(n)])@Vi
def rowv(t): return np.array([t**(m+1)/(m+1) for m in range(n)])@Vi
Ax=np.array([rowx(t) for t in c]); Av=np.array([rowv(t) for t in c])
bx=rowx(1.); bv=rowv(1.)
leg=np.array([(2*m+1)*np.array([_[j]/2*L.legval(x[j],np.eye(n)[m]) for j in range(n)]) for m in range(n)])
with open('col.bin','wb') as f:
    for M in (c,Ax,Av,bx,bv,Vi,leg[n-1]): f.write(np.asarray(M,'f8').tobytes())
