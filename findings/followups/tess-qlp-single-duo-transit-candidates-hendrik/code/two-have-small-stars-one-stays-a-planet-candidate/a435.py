"""TIC 435235950: both eclipses in TESS, then velocities with both eclipse times fixed -> shape, masses, sizes"""
import numpy as np
from scipy.optimize import least_squares,brentq
from rvfit import rv
from kep import mass
P=725.4974/20;T=2850.5608
def lc(f):
    z=np.load(f);t=z['t']-56999.5;x=z['x'].astype(float);med=np.median(x,0);b=med<np.percentile(med,40);j,i=int(round(float(z['py']))),int(round(float(z['px'])));y=x[:,j-1:j+2,i-1:i+2].sum((1,2))-9*np.median(x[:,b],1);return t,y
def trap(f,tc,w=14):
    t,y=lc(f);h=(t-tc)*24;k=abs(h)<w;h,y=h[k],y[k];y=y/np.median(y[abs(h)>5])
    def m(p):
        u=np.linspace(-.25,.25,7);s=np.mean([np.clip((p[2]-abs(h+q-p[0]))/max(p[2]-p[3],.05),0,1) for q in u],0);return (1-p[1]*s)*(p[4]+p[5]*h/20)
    r=min((least_squares(lambda p:(m(p)-y)/.002,[a,.02,b,1,1,0],loss='soft_l1',bounds=([-6,0,.8,0,.9,-.2],[6,.5,6,5,1.1,.2])) for a in(-1,0,1) for b in(1.5,3)),key=lambda r:r.cost);C=np.linalg.inv(r.jac.T@r.jac);s=1.48*np.median(abs(m(r.x)-y))/.002;return tc+r.x[0]/24,r.x[1:4],C[0,0]**.5*s/24,C[1,1]**.5*s
if __name__=='__main__':
    p=trap('t4/56.npz',2825.62,8);s1=trap('t4/56.npz',T,8);s2=trap('t4/83.npz',3576.0582)
    for n,q in(('main S56',p),('second S56',s1),('second S83',s2)):print('%s: middle %.4f +- %.4f depth %.4f +- %.4f total %.2f h flat %.2f h'%(n,q[0],q[2],q[1][0],q[3],2*q[1][1],2*q[1][2]))
    P=(s2[0]-s1[0])/20;f=((p[0]-s1[0])/P)%1;print('P %.5f; main eclipse at phase %.4f after the small one'%(P,f))
    d=rv('2813440493572665088');d=d[d.rv_validity_flag];t,v,e=d.t.values,d.v.values,d.e.values;w=e**-2.
    def E2M(E,ec):return E-ec*np.sin(E)
    def conj(ec,om,s):
        f_=s*np.pi/2-om;E=2*np.arctan(np.sqrt((1-ec)/(1+ec))*np.tan(f_/2));return E2M(E,ec)/(2*np.pi)
    def x(ec,om):
        M=2*np.pi*((t-p[0])/P+conj(ec,om,1));M=(M+np.pi)%(2*np.pi)-np.pi;E=M+ec*np.sin(M)
        for _ in range(60):E=E-(E-ec*np.sin(E)-M)/(1-ec*np.cos(E))
        nu=2*np.arctan2(np.sqrt(1+ec)*np.sin(E/2),np.sqrt(1-ec)*np.cos(E/2));return np.cos(nu+om)+ec*np.cos(om)
    need=(1-f)%1   # small one minus main one
    G=[]
    for es in np.arange(-.6,.61,.01):   # e sin(omega)
        fn=lambda ck:((conj(np.hypot(ck,es),np.arctan2(es,ck),-1)-conj(np.hypot(ck,es),np.arctan2(es,ck),1))%1)-need
        try:ck=brentq(fn,0,.65)
        except ValueError:continue
        ec=np.hypot(ck,es);om=np.arctan2(es,ck);A=np.c_[np.ones(len(t)),x(ec,om)];C=np.linalg.inv(A.T@(A*w[:,None]));c=C@(A.T@(w*v));G.append(((w*(v-A@c)**2).sum(),es,ck,ec,c[1],C[1,1]**.5,c[0]))
    G=np.array(G);b=G[G[:,0].argmin()];ok=G[G[:,0]<b[0]+1];print('velocities with both eclipse times: chi2 %.1f for %d, e cos w %.3f, e sin w %.2f (%.2f to %.2f), e %.2f (%.2f to %.2f), K %.1f +- %.1f km/s, mean %.1f'%(b[0],len(t),b[2],b[1],ok[:,1].min(),ok[:,1].max(),b[3],ok[:,3].min(),ok[:,3].max(),b[4],b[5],b[6]))
    es=(s2[1][1]/p[1][1]);print('from the lengths: e sin w about %.2f'%((es-1)/(es+1)));
    for M in(.65,.73,.8):print('  star %.2f Suns -> companion %.3f (%.3f to %.3f)'%(M,mass(b[4],P,b[3],M),mass(b[4]-b[5],P,b[3],M),mass(b[4]+b[5],P,b[3],M)))
    L=s2[1][0];L=(s1[1][0]+s2[1][0])/2;print('light of the companion: at least %.3f of the total in the TESS band; size ratio at least about %.2f'%(L,p[1][0]**.5))
    from datetime import datetime,timedelta as D
    for n in range(33,60):
        a=p[0]+n*P
        if 4403<a<4530:print('next main eclipse',round(a,2),datetime(2000,1,1,12)+D(days=a+2457000-2451545))
