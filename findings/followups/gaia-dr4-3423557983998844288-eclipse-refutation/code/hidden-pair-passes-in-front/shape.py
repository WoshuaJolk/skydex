"""Size of the body in front of the star, from the shape of the dip"""
import numpy as np,json
from scipy.optimize import least_squares
LC=json.load(open('lc.json'))['44'];t,z=map(np.array,LC);h=(t-2509.308)*24;k=abs(h)<8;h,z=h[k],z[k]

g=np.linspace(-1,1,161);X,Y=np.meshgrid(g,g);r2=X*X+Y*Y;on=r2<1;mu=np.sqrt(np.clip(1-r2,0,1));I=np.where(on,1-.25*(1-mu)-.28*(1-mu)**2,0);I/=I.sum();xs,ys,Is=X[on],Y[on],I[on]
def dip(d,p):   # smooth edge of the small body for a small grid
    r=np.hypot(xs[:,None]-d[None],ys[:,None]-0);w=np.clip((p-r)/.0125+.5,0,1);return Is@w
def model(p,h):
    b,rr,v,t0,c,sl=p;H=(h[:,None]+np.array([-.055,0,.055])).ravel();d=np.hypot((H-t0)*v,b);u=np.linspace(0,1+rr+.03,60);f=np.interp(d,u,dip(u,rr),right=0);return (1-f.reshape(-1,3).mean(1))*(1+c)+sl*h
kms=3600/695700.;s=.0030;R1=1.41
def fit(b=None,v=None,p=None):   # speed in km/s
    best=None
    for b0 in((b,) if b is not None else (.2,.6,.9)):
        for v0 in((v,) if v else (90,140)):
            lo=[0 if b is None else b-1e-4,.1 if p is None else p-1e-4,20 if v is None else v-.01,-.5,-.02,-.01];hi=[1.4 if b is None else b+1e-4,1.0 if p is None else p+1e-4,400 if v is None else v+.01,.5,.02,.01]
            q=least_squares(lambda q:(model([q[0],q[1],q[2]*kms/R1,q[3],q[4],q[5]],h)-z)/s,[b0,p or .27,v0,-.08,0,0],bounds=(lo,hi),x_scale=[.1,.03,10,.1,.003,.001],diff_step=1e-3)
            if best is None or q.cost<best.cost:best=q
    return best
rep=lambda nm,q:print('%-34s chi2 %.1f (%d points): b %.2f, body %.2f Suns, speed %.0f km/s, middle %.2f h'%(nm,2*q.cost,len(h),q.x[0],q.x[1]*R1,q.x[2],q.x[3]),flush=True)
if __name__=='__main__':
    for v in(58,62,67,72):rep('outer orbit alone, %d km/s'%v,fit(v=v))
    rep('speed free',fit())
    for b in(0,.3,.5,.7,.8,.9,1.,1.1):rep('speed free, b = %.1f'%b,fit(b=b))
    f=[.0]*0
    M1=1.06
    for M2,e in((1.0,.645),(1.3,.645),(1.0,.70),(1.3,.70)):
        P=1031.24/365.25;a=((M1+M2)*P*P)**(1/3);nu=np.radians(90-83.2);V=2*np.pi*a/P*4.74047/np.sqrt(1-e*e)*(1+e*np.cos(nu));print('orbit M2 %.1f e %.3f: speed %.0f km/s, distance %.2f au, distance per Sun radius of offset %.2f deg'%(M2,e,V,a*(1-e*e)/(1+e*np.cos(nu)),np.degrees(1/(a*(1-e*e)/(1+e*np.cos(nu))*215))))
    # geometry of the entry: b 0.85 in units of both radii together, 60.3 km/s
    R,r=1.38,.36;b=.85*(R+r)/R;print('entry: closest distance %.2f of the star radius; body radius %.2f of it: covers the star fully only below %.2f, so light lost would be'%(b,r/R,1-r/R),round(float(dip(np.array([b]),r/R)[0]),4))
    b=.85;T=lambda x:2*R*np.sqrt(max(0,x*x-b*b))/(60.3*kms);print('entry with b = 0.85 star radii: lasts %.1f h, loss %.3f'%(T(1+r/R),float(dip(np.array([b]),r/R)[0])))
    # how fast can the red dwarf move around its partner?
    for Pin in(1,2,3,5,8,12,17,23):
        m,x=.38,.66;ain=((m+x)*(Pin/365.25)**2)**(1/3);print('inner period %g d: red dwarf moves %.0f km/s, %.1f Sun radii from the common centre'%(Pin,2*np.pi*ain*x/(m+x)/(Pin/365.25)*4.74047,ain*x/(m+x)*215),end='; ')
