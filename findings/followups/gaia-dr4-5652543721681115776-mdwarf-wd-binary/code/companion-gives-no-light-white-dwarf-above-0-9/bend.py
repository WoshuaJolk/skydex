"""Does the companion shine? Two images closer than Gaia's image width: the measured place is not the plain light centre. For a weak second light with share F at along-scan distance u
   measured place = star + F/(1-F) u exp(-u^2/4 s^2)   (Gaussian image of width s, fit with a single image)
A dark companion has F = 0. Fitted with the full orbit from the passes alone (speeds not used) or with the speeds."""
from fit1 import *
S0=45.
def sky(q,d):     # star's own orbit along the scan (AU x parallax later), and speeds
    return model(q,d,q[7])
def place(u,F,s):  # position of the best single image for two images at 0 (1-F) and u (F): solve for x
    x=F*u*np.exp(-u*u/4/s/s)
    for _ in range(25):
        a=(1-F)*np.exp(-x*x/4/s/s);b=F*np.exp(-(x-u)**2/4/s/s);x=(b*u)/(a+b)
    return x
def rs(z,d,F,s,rv=True,lin=False,full=False,pl=None):
    q=z[:8];o,v,K=model(q[:7],d,q[7]);plx=(z[8] if pl is None else pl)+d['zp'];o1=o*plx;u=-o1*(q[6]+q[7])/q[6]     # companion minus star along the scan
    sh=o1+(F*u if lin else place(u,F,s));w=1/np.hypot(d['s'],d['ja']);S,C=np.sin(d['psi']),np.cos(d['psi']);A=np.array([S,C,S*d['t'],C*d['t'],d['f']]).T*w[:,None];y=(d['y']-sh)*w;p=np.linalg.lstsq(A,y,rcond=None)[0];r1=y-A@p
    wv=1/np.hypot(d['sv'],d['jv']);g=np.sum(wv*wv*(d['v']-v))/np.sum(wv*wv);r2=(d['v']-v-g)*wv*(1 if rv else 0)
    if full:return r1,r2,p,u,sh,K
    return np.r_[r1,r2,[(q[7]-PR[0])/PR[1],(p[4]-z[8])/.001]]
SC=[.005,.01,.05,.02,.01,.005,.05,.05,.02]
def go(a):
    z,d,F,s,rv,lin=a;l=np.r_[LO,1.];h=np.r_[HI,20.];l[7]=.05;b=None
    for m in(1.,1.3,1.8):
        q=np.array(z);q[6]=min(q[6]*m,7.9)
        r=least_squares(rs,np.clip(q,l+1e-6,h-1e-6),bounds=(l,h),x_scale=SC,args=(d,F,s,rv,lin),max_nfev=80)
        if b is None or 2*r.cost<b[0]:b=(2*r.cost,r.x)
    return b
def har(z,d):      # what is left against the scan angle
    r=rs(z,d,0.,S0,full=True)[0];o=[]
    for k in(1,2,3,4):
        A=np.c_[np.cos(k*d['psi']),np.sin(k*d['psi'])];o.append((k,round(r@r-np.sum((r-A@np.linalg.lstsq(A,r,rcond=None)[0])**2),1)))
    return o
if __name__=='__main__':
    d=getd();x=np.load('best.npy');z=np.r_[x,7.8814]
    with Pool(9) as p:
        c,z=go((z,d,0.,S0,True,False));r=rs(z,d,0.,S0,full=True);print('dark: chi2 %.1f passes %.1f speeds %.1f companion %.3f largest distance along scan %.0f mas; gain of scan-angle terms (2 numbers each)'%(c,(r[0]**2).sum(),(r[1]**2).sum(),z[6],abs(r[3]).max()),har(z,d))
        for j in np.arange(0,.2,.002):
            d['ja']=j
            if (rs(z,d,0.,S0,full=True)[0]**2).sum()<=len(d['y'])-12:break
        print('extra noise of the passes %.3f mas'%j);c,z=go((z,d,0.,S0,True,False));np.save('z.npy',np.r_[z,j])
        Fs=(0.,.005,.01,.02,.03,.05,.07,.1,.15,.2)
        for s in(45.,52.,60.):
            for rv in(True,False):
                R=p.map(go,[(z,d,F,s,rv,False) for F in Fs],chunksize=1);print('image width %.0f, speeds %s:'%(s,rv),' '.join('F %.3f %+.1f (%.2f);'%(F,q[0]-R[0][0],q[1][6]) for F,q in zip(Fs,R)),flush=True)
        R=p.map(go,[(z,d,F,45.,True,True) for F in Fs],chunksize=1);print('plain light centre (no bend), with speeds:',' '.join('F %.3f %+.1f (%.2f);'%(F,q[0]-R[0][0],q[1][6]) for F,q in zip(Fs,R)))
