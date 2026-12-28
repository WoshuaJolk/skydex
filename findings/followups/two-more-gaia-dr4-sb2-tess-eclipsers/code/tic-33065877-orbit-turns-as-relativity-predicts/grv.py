"""TIC 33065877: velocities, orbit tied to the TESS clock and gap. Star 1 = the one listed first in most visits (K 49.6 published)"""
from sb2 import load,kepv,IN
import numpy as np
from scipy.optimize import least_squares,brentq
P,T0,PH=30.0920194,3656.94389,.41524;INC=np.radians(89.5)
def conj(e,w,inc,front):
    f=np.linspace(-.2,.2,4001)+(np.pi/2 if front else -np.pi/2)-w;r=(1-e*e)/(1+e*np.cos(f));s=r*np.sqrt(1-np.sin(f+w)**2*np.sin(inc)**2);j=np.argmin(s);q=np.polyfit(f[j-3:j+4]-f[j],s[j-3:j+4]**2,2);f=f[j]-q[1]/2/q[0];E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(f/2));return (E-e*np.sin(E))/2/np.pi
gap=lambda e,w,A,inc=INC:(conj(e,w,inc,not A)-conj(e,w,inc,A))%1    # A: star 1 behind at the main eclipse
t,v1,e1,v2,e2,ro,ts,vs,es=load('g')
def vel(p,t,A):
    K1,K2,e,w,g=p;tp=T0-P*conj(e,w,INC,A);o=kepv(t,P,e,w,tp);return g+K1*o,g-K2*o
def fit(A,s0=.8,use=None,both=False,order=None):
    k=np.isfinite(v1)&np.isfinite(v2) if use is None else use;T,a,ea,b,eb=t[k],v1[k],e1[k],v2[k],e2[k]
    wof=lambda e,w0:brentq(lambda w:gap(e,w,A)-PH,w0-.12,w0+.12)
    p=None;sw=np.zeros(len(T),bool)
    for it in range(5):
        x1,s1,x2,s2=np.where(sw,b,a),np.where(sw,eb,ea),np.where(sw,a,b),np.where(sw,ea,eb)
        def f(q):
            w=q[4] if both else WS+(q[2]-.545)*WD;u,v=vel([q[0],q[1],q[2],w,q[3]],T,A);return np.r_[(u-x1)/np.hypot(s1,s0),(v-x2)/np.hypot(s2,s0)]
        r=least_squares(f,[49.6*SGN,56*SGN,.545,34]+([WS] if both else []),bounds=([-90,-90,.4,0]+([WS-.3] if both else []),[90,90,.7,70]+([WS+.3] if both else [])),loss='soft_l1' if it<3 else 'linear');q=r.x;w=q[4] if both else WS+(q[2]-.545)*WD;u,v=vel([q[0],q[1],q[2],w,q[3]],T,A);n=((u-b)/eb)**2+((v-a)/ea)**2<((u-a)/ea)**2+((v-b)/eb)**2
        if it>=3 and (n==sw).all():break
        sw=n
    s=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac)));return q,s,w,2*r.cost,sw,T,(x1-u),(x2-v),k
if __name__=='__main__':
    w0=np.radians(101.8);best=[]
    for A in(True,False):
        for w_ in(w0,w0+np.pi):
            try:
                WS=brentq(lambda w:gap(.545,w,A)-PH,w_-.3,w_+.3);WD=(brentq(lambda w:gap(.555,w,A)-PH,w_-.3,w_+.3)-WS)/.01
            except ValueError:print('A',A,'w near',np.degrees(w_),'gap impossible');continue
            for SGN in(1,-1):q=fit(A);best.append((q[3],A,WS,WD,SGN));print('star 1 behind at main',A,'w %.2f'%np.degrees(q[2]),'chi2 %.0f'%q[3],q[0].round(3))
    c,A,WS,WD,SGN=[b for b in best if b[1] and b[4]==1][0];q=fit(A)
    print('visits',len(q[5]),'swapped',q[4].sum());m=lambda p:1.0361e-7*(1-p[2]**2)**1.5*(abs(p[0])+abs(p[1]))**2*P
    for i in range(len(q[5])):print('  %.1f ph %.3f flag %s left %+.1f %+.1f'%(q[5][i],((q[5][i]-T0)/P)%1,ro[q[8]][i],q[6][i],q[7][i]))
    bad=np.hypot(q[6],q[7])>6;kk=np.where(q[8])[0];use=q[8].copy();use[kk[bad]]=False;print('left out',q[5][bad]);z=fit(A,use=use);print('clean: chi2 %.0f of %d K1 %.2f+-%.2f K2 %.2f+-%.2f e %.4f+-%.4f w %.2f gamma %.2f masses (sin3i) %.3f %.3f'%(z[3],2*len(z[5])-4,z[0][0],z[1][0],z[0][1],z[1][1],z[0][2],z[1][2],np.degrees(z[2]),z[0][3],m(z[0])*abs(z[0][1]),m(z[0])*abs(z[0][0])))
    y=fit(A,use=use,both=True);print('w free (velocities only for the shape): e %.4f+-%.4f w %.2f+-%.2f'%(y[0][2],y[1][2],np.degrees(y[0][4]),np.degrees(y[1][4])))
    e,w=z[0][2],z[2];d=(gap(e,w+1e-4,A)-gap(e,w-1e-4,A))/2e-4*P*1440*np.pi/180;M=m(z[0])*(abs(z[0][0])+abs(z[0][1]));a=(M*(P/365.25)**2)**(1/3);gr=np.degrees(6*np.pi*M*9.8706e-9/(a*(1-e*e)))*365.25/P;print('total mass %.3f a %.2f Suns; gap %.2f min per degree; Einstein %.6f deg/yr = %.3f min/yr'%(M,a*215.03,d,gr,gr*d))
