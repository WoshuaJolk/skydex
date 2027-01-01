"""Three-body run: how fast does the wide orbit turn if the 0.82 solar-mass companion is a close pair? numpy, scipy."""
import numpy as np
from scipy.integrate import solve_ivp
G=4*np.pi**2; yr=365.25
def el(m,a,e,i,O,w,M):
    E=M
    for _ in range(50): E=M+e*np.sin(E)
    x=np.array([a*(np.cos(E)-e),a*np.sqrt(1-e*e)*np.sin(E),0]);n=np.sqrt(G*m/a**3);v=np.array([-np.sin(E),np.sqrt(1-e*e)*np.cos(E),0])*n*a/(1-e*np.cos(E))
    Rz=lambda t:np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]]);Rx=lambda t:np.array([[1,0,0],[0,np.cos(t),-np.sin(t)],[0,np.sin(t),np.cos(t)]])
    R=Rz(O)@Rx(i)@Rz(w); return R@x,R@v
def run(Pin,q,inc,T=4.,m1=.842,m2=.818,P=85.19,e=.24):
    ma=m2/(1+q);mb=m2-ma;m=np.array([ma,mb,m1]);ai=(m2*(Pin/yr)**2)**(1/3);ao=((m1+m2)*(P/yr)**2)**(1/3)
    r,v=el(m2,ai,0.,inc,0.,0.,1.);R,V=el(m1+m2,ao,e,0.,0.,0.,0.)
    # masses: pair centre at -m1/(M)R ; star at m2/M R
    X=np.array([-m1/(m1+m2)*R-mb/m2*r,-m1/(m1+m2)*R+ma/m2*r,m2/(m1+m2)*R]);W=np.array([-m1/(m1+m2)*V-mb/m2*v,-m1/(m1+m2)*V+ma/m2*v,m2/(m1+m2)*V])
    def f(t,y):
        x=y[:9].reshape(3,3);a=np.zeros((3,3))
        for i,j in((0,1),(0,2),(1,2)):
            d=x[j]-x[i];k=G*d/np.linalg.norm(d)**3;a[i]+=m[j]*k;a[j]-=m[i]*k
        return np.r_[y[9:],a.ravel()]
    te=np.linspace(0,T,int(T*400));s=solve_ivp(f,(0,T),np.r_[X.ravel(),W.ravel()],method='DOP853',rtol=1e-9,atol=1e-12,t_eval=te)
    x=s.y[:9].T.reshape(-1,3,3);u=s.y[9:].T.reshape(-1,3,3);c=lambda z:z[:,2]-(ma*z[:,0]+mb*z[:,1])/m2;R=c(x);V=c(u);h=np.cross(R,V);ev=np.cross(V,h)/(G*(m1+m2))-R/np.linalg.norm(R,axis=1)[:,None]
    w=np.unwrap(np.arctan2(ev[:,1],ev[:,0]));return np.degrees(np.polyfit(te,w,1)[0])*100, np.linalg.norm(ev,axis=1).mean()
if __name__=='__main__':
    for Pin,q,i in((3.51,1,0),(3.84,.5,0),(4.38,1/3,0),(3.51,1,30),(3.51,1,60),(3.51,1,150)):
        print('inner period %.2f d, mass ratio %.2f, tilt %d deg: %.0f deg per century, mean e %.3f'%(Pin,q,i,*run(Pin,q,np.radians(i))),flush=True)
