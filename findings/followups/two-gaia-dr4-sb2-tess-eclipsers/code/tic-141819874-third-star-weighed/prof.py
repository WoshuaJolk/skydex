"""How well is the swing of the pair fixed? Force it. Then tie the two orbits together: only one free number, the mass of star 3."""
from fit3 import *
S3=np.sin(G['i'])
def tied(q):  # K1 K2 g m3 L2 L3 -> full p.  1/sin^3 of the pair's tilt set to 1 (it eclipses)
    M1=1.0361e-7*(q[0]+q[1])**3*P;M=M1+q[3];Kt=(M*S3**3/(1.0361e-7*G['P']*(1-G['e']**2)**1.5))**(1/3);kp=Kt*q[3]/M
    return np.array([q[0],q[1],q[2],kp,M1/q[3],q[4],q[5]])
def optt(a,Yd=None):
    n,q0,free,sc=a;q0=np.array(q0,float);sc=np.array(sc)
    def full(z):q=q0.copy();q[free]+=z*sc;return q
    def f(z):
        q=full(z)
        if q[3]<.02 or q[4]<0 or q[5]<0 or q[4]+q[5]>.95:return 1e9
        return like(tied(q),Yd=Yd)
    S=np.vstack([np.zeros(len(free)),np.eye(len(free))]);r=minimize(f,S[0],method='Nelder-Mead',options=dict(maxfev=500,initial_simplex=S,xatol=.01,fatol=.05,adaptive=True));return n,r.fun,full(r.x),r.nfev
if __name__=='__main__':
    B=[81,80.9,-15.9,13.6,2.7,.403,.166];J1=[('swing %.0f'%k,B[:3]+[k,2.7*13.6/k]+B[5:],[0,1,2,4,5,6],[2,2,1,.4,.05,.05]) for k in(9,11,12.5,15,17,19)];q0=[81,80.9,-15.9,.85,.403,.166]
    J2=[('tied, free m3',q0,list(range(6)),[2,2,1,.08,.05,.05])]+[('tied, m3 %.2f'%m,q0[:3]+[m]+q0[4:],[0,1,2,4,5],[2,2,1,.05,.05]) for m in(.6,.7,.8,.9,1.,1.1)]
    with Pool(9) as pool:
        a=pool.map_async(opt,J1,1);b=pool.map_async(optt,J2,1)
        for n,q,p,k in a.get():print('%-14s %.1f'%(n,q),p.round(3),np.round(masses(p),3))
        for n,q,p,k in b.get():
            t=tied(p);m=masses(t);B_=p[3]/(m[0]+m[1]+p[3]);print('%-14s %.1f'%(n,q),p.round(3),'pair swing %.2f star3 %.2f masses %.3f %.3f | light share of star 3 needed by Gaia positions %.3f'%(t[3],t[3]*t[4],m[0],m[1],B_*(1-KO/t[3])))
