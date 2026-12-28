"""Period search on the even nights and the test on the odd nights and in TESS.

For reading: these are the working scripts, joined in one file. They need the downloaded images, spectra and
light curves, which are too large to keep here. check.py runs on the tables beside it.
"""

# ----- lsearch.py
# likelihood period search (box with ingress ignored): gain = chi2(flat)-chi2(dark box), punishes full light inside the box
import sys;sys.path.insert(0,'.');sys.path.insert(0,'work');import numpy as np,numba as nb,test1,pfind
@nb.njit(parallel=True,fastmath=True)
def scan(t,g,a,hw,lf0,dl,N):
    z=np.zeros(N,np.float32)
    for i in nb.prange(N):
        f=np.exp(lf0+i*dl);P=1/f;A=0.
        for j in range(len(t)):
            x=(t[j]-a)*f
            if abs(x-np.floor(x+.5))*P<hw:A+=g[j]
        z[i]=A
    return z
def data(s,lo=.05,tess=True):
    d=test1.light(s);t=d.bmjd.values*86400;r=d.r.values;e=np.hypot(d.re.values,.08);G=np.clip((r-1)**2/e**2-(r-lo)**2/e**2,-30,30);g=pfind.gaia(s);gt=g.t.values*86400.;ge=np.hypot(g.s.values,.05);gG=np.clip((g.r.values-1)**2/ge**2-(g.r.values-lo)**2/ge**2,-60,60);return t,G,gt,gG,d,g
if __name__=='__main__':
    s=int(sys.argv[1]);th=float(sys.argv[2])*86400;sg=float(sys.argv[3]);t,G,gt,gG,d,g=data(s);k=np.floor(d.mjd.values)%2==0;t=t[k] if 'even' in sys.argv else t;G=G[k] if 'even' in sys.argv else G;T=np.r_[t,gt];Q=np.r_[G,gG];span=max(abs(T-th));R=[]
    for hw in (90,130,180,240,320,420,560,750,900):
        a=th+sg*hw;dl=.35*hw/span;lf0=np.log(1/(80*3600.));N=int(np.log(80)/dl);z=scan(T,Q,a,hw*.93,lf0,dl,N);k=np.argpartition(-z,30)[:30];R+=[(z[i],1/np.exp(lf0+i*dl)/3600,hw,a/86400) for i in k]
    R.sort(reverse=True);seen=[]
    for x in R:
        if any(abs(x[1]/y[1]-1)<3e-5 for y in seen):continue
        seen.append(x);print('gain %.1f P %.6f h hw %d T0 %.6f'%x)
        if len(seen)>12:break

# ----- newp.py
# test of a period found on even nights: refine on even nights + Gaia, test on odd nights and TESS
import sys;sys.path.insert(0,'.');sys.path.insert(0,'work');import numpy as np,test1,pfind
from lsearch import data
def run(s,P,T0,H,dPm):
    t,G,gt,gG,d,g=data(s);ev=np.floor(d.mjd.values)%2==0;w=1/d.re.values**2;r=d.r.values
    def refine(k):
        T=np.r_[t[k],gt];Q=np.r_[G[k],gG];n=np.round((T-T0)/P);k_=abs(T-T0-n*P)<4*H+3000;T=T[k_];Q=Q[k_];n=n[k_];B=[]
        for dp in np.linspace(-dPm,dPm,161):
            x=T-T0-n*(P+dp);o=np.argsort(x);xs=x[o];c=np.r_[0,np.cumsum(Q[o])];a=np.arange(-H,H,4.)
            for D in np.geomspace(max(H*.5,60),H*2.2,24):
                v=c[np.searchsorted(xs,a+D)]-c[np.searchsorted(xs,a-D)];m=v.argmax();B.append((v[m],dp,a[m],D))
        b=np.array(B);k_=b[:,0]>b[:,0].max()-1;q=np.median(b[k_],0);return P+q[1],T0+q[2],q[3],b[:,0].max()
    p,c,h,G_=refine(ev);print(s,'refined on even nights: P %.7f h T0 %.6f half %.0f s gain %.1f'%(p/3600,c/86400,h,G_));rng=np.random.default_rng(3)
    T=pfind.tess(s);m=T.groupby('sec').e.median();T=T[~T.sec.isin(m.index[m<m.median()/4])]
    for nm,tt,rr,ww,hh in (('odd nights',t[~ev],r[~ev],w[~ev],h),('even',t[ev],r[ev],w[ev],h),('odd cyan',*(lambda k:(t[k],r[k],w[k]))(~ev&(d.fil.values=='c')),h),('odd orange',*(lambda k:(t[k],r[k],w[k]))(~ev&(d.fil.values=='o')),h),('TESS',T.t.values*86400,1+T.f.values,1/T.e.values**2,max(h,100))):
        q=test1.stat(tt,rr,ww,c,p,hh);z=np.array([(lambda q:q[0]/q[1])(test1.stat(tt,rr,ww,c+rng.random()*p,p*(1+rng.uniform(.003,.08)*rng.choice([-1,1])),hh)) for _ in range(1500)]);z=z[np.isfinite(z)];print('  %-11s n %d depth %.2f+-%.2f raw z %.1f scaled z %.1f | wrong max %.1f sd %.2f'%(nm,q[2],q[0],q[1],q[0]/q[1],q[0]/q[1]/max(1,z.std()),z.max(),z.std()))
    a=refine(np.ones(len(t),bool));print('  all: P %.7f T0 %.6f half %.0f gain %.1f'%(a[0]/3600,a[1]/86400,a[2],a[3]));v=((gt-a[1])/a[0]+.5)%1*a[0]-a[0]/2;print('  Gaia inside:',[(round(x),round(y,2)) for x,y in sorted(zip(v,g.r.values)) if abs(x)<2.5*a[2]],'Gaia low:',[(round(x),round(y,2)) for x,y in sorted(zip(v,g.r.values)) if y<.7])
if __name__=='__main__':a=sys.argv;run(int(a[1]),float(a[2])*3600,float(a[3])*86400,float(a[4]),float(a[5]))
