"""Light lost when a dark disc (radius p) crosses a star with quadratic limb darkening u1,u2; numpy only."""
import numpy as np
_x,_w=np.polynomial.legendre.leggauss(120)
def loss(z,p,u1,u2):
    z=np.abs(np.atleast_1d(z)).astype(float)[:,None]; tot=1-u1/3-u2/6
    I=lambda r:1-u1*(1-np.sqrt(np.maximum(1-r*r,0)))-u2*(1-np.sqrt(np.maximum(1-r*r,0)))**2
    lo=np.clip(np.abs(z-p),0,1); hi=np.clip(z+p,0,1); a=np.pi/4*(_x+1); r=lo+(hi-lo)*np.sin(a)**2; dr=(hi-lo)*np.sin(2*a)*np.pi/4*_w      # sin^2 substitution: smooth at both limbs of the planet
    with np.errstate(divide='ignore',invalid='ignore'): c=np.where(z*r>0,(r*r+z*z-p*p)/(2*z*r),1.)
    s=(2*r*np.arccos(np.clip(c,-1,1))*I(r)*dr).sum(1)
    k=(z[:,0]<p); ri=np.maximum(p-z,0)*(_x+1)/2; s=s+np.where(k,(2*np.pi*ri*I(ri)*_w*np.maximum(p-z,0)/2).sum(1),0)
    return np.where(z[:,0]<1+p,s/(np.pi*tot),0.)
def separation(h,b,T14,p): return np.sqrt(b*b+np.maximum((1+p)**2-b*b,0)*(2*np.asarray(h)/T14)**2)                                       # straight path across the star; h and T14 in the same unit
