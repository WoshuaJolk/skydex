"""Blended-image model: Gaia image of pair + steady neighbour, position that a single-star fit returns. sys.argv[1]: extra noise"""
import sys,numpy as np,orbit
from lc import *
from scipy.optimize import least_squares
# line-spread function: 1.45 m aperture at 0.6 micron, 59 mas pixel, small smear; mas
x=np.arange(-500,500.5,2.);a=np.pi*1.45*x/206264806/.6e-6;L0=np.sinc(a/np.pi)**2
L0=np.convolve(L0,np.ones(30)/30,'same');L0=np.convolve(L0,np.exp(-.5*(np.arange(-60,61,2)/15.)**2),'same');L0/=L0.max();print('FWHM %.0f mas'%(2*x[L0<.5][x[L0<.5]>0][0]))
LL=lambda z:np.interp(z,x,L0)+.002
D=np.arange(0,331,6.);Q=np.linspace(.02,.98,33);px=np.arange(-354,355,6.);c0=np.arange(-60,400,2.);M=np.log(LL(px[None]-c0[:,None]));N=LL(px[None]-c0[:,None]).sum(1)
T=np.zeros((len(D),len(Q)))
for i,d in enumerate(D):
    for j,q in enumerate(Q):
        im=(1-q)*LL(px)+q*LL(px-d);im/=im.sum();s=M@im-np.log(N);k=s.argmax();k=np.clip(k,1,len(c0)-2);T[i,j]=c0[k]+(s[k-1]-s[k+1])/(s[k-1]-2*s[k]+s[k+1]) if d else 0.
from scipy.interpolate import RegularGridInterpolator as I
TI=I((D,Q),T,bounds_error=False,fill_value=None)
def shift(d,q):return np.sign(d)*TI(np.c_[np.minimum(abs(d),330),np.clip(q,.02,.98)])
if __name__=='__main__':
    ex=float(sys.argv[1]) if len(sys.argv)>1 else .1
    g=target();t=g['t'];w=1/np.hypot(g['s'],ex);S,C=np.sin(g['psi']),np.cos(g['psi']);A0=B(g,2)
    def res(p,mv):
        E,Nn,q=p[:3];vE,vN=(p[3:5] if mv else (0,0));d=S*(E+vE*t)+C*(Nn+vN*t);y=g['y']-shift(d,q/g['F']);b=orbit.lsq(A0,y,w)[0];return (y-A0@b)*w
    for loss in('linear','soft_l1'):
      for mv in(0,1):
        o=[]
        for r in(40,80,130,180,250):
            for th in np.radians(np.arange(0,360,30)):
                for q in(.2,.45,.7):o.append(((res([r*np.sin(th),r*np.cos(th),q]+[0,0]*mv,mv)**2).sum(),r*np.sin(th),r*np.cos(th),q))
        o.sort();sol=[]
        for c in o[:14]:
            f=least_squares(res,list(c[1:])+[0,0]*mv,args=(mv,),x_scale=[20,20,.1]+[3,3]*mv,bounds=([-320,-320,.03]+[-40,-40]*mv,[320,320,.9]+[40,40]*mv),loss=loss,f_scale=2);sol.append((2*f.cost,tuple(f.x.round(3))))
        sol=sorted(set(sol));print(loss,'moving' if mv else 'fixed')
        for c,p in sol[:4]:
            z=res(np.array(p),mv)/w;print('  chi2 %.0f rms %.2f sep %.0f PA %.0f share %.2f motion'%(c,z.std(),np.hypot(*p[:2]),np.degrees(np.arctan2(*p[:2]))%360,p[2]),p[3:])
