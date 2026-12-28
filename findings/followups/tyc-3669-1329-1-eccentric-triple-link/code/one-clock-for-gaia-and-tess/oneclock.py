"""Gaia passes and TESS on ONE clock: TESS dip shape, free start time and period, size A of the delay on Gaia's outer orbit. Then wrong orbits."""
from tess import *
from scipy.optimize import minimize
c0,D=times('main');o=orb('tyc');FL=.25
t,f,e=prep('g',8);AG=np.arange(-12,12.1,.5)
def gmod(d,P):   # Gaia chi2 for delays d (min) and period P: brightness = a + b*shape
    q=H((t-d/1440-2900)/P,14)@c0-1;A=np.c_[np.ones(len(t)),q]/e[:,None];p=np.linalg.lstsq(A,f/e,rcond=None)[0];r=f/e-A@p;return r@r,p
def tot(A,o,s2,full=0,use='gt',fl=FL):
    zt=z1(D.t.values,o);zg=z1(t,o);er=np.hypot(D.err.values,fl);y=D.oc.values-A*zt;best=None
    def chi_(x):
        T0,dp=x;c=0
        if 't' in use:c+=(((y-T0-dp*(D.t.values-2900)/1000)/er)**2).sum()
        if 'g' in use:c+=gmod(T0+dp*(t-2900)/1000+A*zg,P0)[0]/s2
        return c
    V=np.c_[np.ones(len(y)),(D.t.values-2900)/1000]/er[:,None];x0=np.linalg.lstsq(V,y/er,rcond=None)[0] if 't' in use else np.zeros(2)
    if use=='t':return (chi_(x0),x0)
    b=min((minimize(chi_,[x0[0],x0[1]+k],method='Nelder-Mead',options=dict(xatol=.01,fatol=.02,maxiter=120)) for k in(-2,0,2)),key=lambda r:r.fun);return b.fun,b.x
def size(o,s2,use='gt',G=AG):
    c=np.array([tot(A,o,s2,use=use)[0] for A in G]);j=c.argmin();l,h=max(0,j-3),min(len(G),j+4);q=np.polyfit(G[l:h]-G[j],c[l:h],2);return c,G[j]-q[1]/2/q[0],1/np.sqrt(max(q[0],1e-9))
def job(k):
    p=dict(o);p['T']=o['T']+o['P']*k/36;c,A,s=size(p,S2,G=np.arange(-12,.1,1.));return k,c.min(),A
s0=minimize(lambda x:gmod(x[0]+x[1]*(t-2900)/1000-3.4*z1(t,o),P0)[0],[-0.,-6.],method='Nelder-Mead');S2=s0.fun/(len(t)-5)
if __name__=='__main__':
    print('Gaia with TESS shape: chi2/dof %.2f'%S2,'n',len(t),'depth ratio G/TESS %.2f'%gmod(s0.x[0]+s0.x[1]*(t-2900)/1000,P0)[1][1])
    for use in('g','t','gt'):
        c,A,s=size(o,S2,use);i=int(np.argmin(abs(AG)));print(use,'size %.2f +- %.2f, best chi2 %.1f, gain over none %.1f, over reversed %.1f'%(A,s,c.min(),c[i]-c.min(),np.interp(-A,AG,c)-c.min()),tot(A,o,S2,use=use)[1].round(2),flush=True)
    from multiprocessing import Pool
    with Pool(9) as p:r=p.map(job,range(36))
    print('orbit started at 36 dates (steps of 4.7 d): chi2 '+' '.join('%.0f'%x[1] for x in r))
