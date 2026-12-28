"""Pair plus third star from Gaia's split velocities. Does the pair itself swing with the 249-day orbit seen in Gaia's positions?"""
import numpy as np
from scipy.optimize import least_squares
np.seterr(all='ignore')
Z=np.load('spec.npz');T0A=Z['T'];D=Z['D'];k=np.isfinite(D[:,0]);T,D=T0A[k],D[k];P,T0=4.4267628,1953.23695
v1,e1,v2,e2,ro=D.T;sw=ro==0;A,EA,B,EB=np.where(sw,v2,v1),np.where(sw,e2,e1),np.where(sw,v1,v2),np.where(sw,e1,e2)
# Gaia positions: 249.41 d, e .290, w 25.06, a .9497 mas, i 95.39, parallax 4.640; time counted from 2017.5
G=dict(P=249.40577,e=.28955,w=np.radians(25.059),tp=936.875-50.6717,a=.94974/4.63972,i=np.radians(95.393));KO=29.7847*G['a']*np.sin(G['i'])/(G['P']/365.25)/np.sqrt(1-G['e']**2)
def kep(t,P,e,w,tp):
    M=2*np.pi*(t-tp)/P;E=M.copy()
    for _ in range(60):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));return np.cos(n+w)+e*np.cos(w)
def inner(t,K1,K2,a,b,dt):   # round orbit (a, b unused)
    f=2*np.pi*(t-T0-dt)/P;return -K1*np.sin(f),K2*np.sin(f)
def model(p,t,outer):
    u,v=inner(t,p[0],p[1],0,0,p[3]);o=0
    if outer=='gaia':o=p[4]*kep(t,G['P'],G['e'],G['w'],G['tp'])
    if outer=='free':o=p[4]*kep(t,p[5],np.clip(np.hypot(p[6],p[7]),0,.9),np.arctan2(p[7],p[6]),p[8])
    return p[2]+u+o,p[2]+v+o
def fit(outer,s0=1.5,x0=None,sel=None,EE=None):
    k=np.ones(len(T),bool) if sel is None else sel;a,b=(A,B) if EE is None else EE
    f=lambda p:np.r_[(model(p,T[k],outer)[0]-a[k])/np.hypot(EA[k],s0),(model(p,T[k],outer)[1]-b[k])/np.hypot(EB[k],s0)]
    x0=x0 or [80,80,-16,0]+([9] if outer=='gaia' else []);r=least_squares(f,x0,x_scale=[1,1,1,.02]+[1,5,.1,.1,10][:len(x0)-4]);C=np.linalg.pinv(r.jac.T@r.jac);return r.x,np.sqrt(np.diag(C)),2*r.cost,r.fun
m=lambda K1,K2:(1.0361e-7*(K1+K2)**2*P*K2,1.0361e-7*(K1+K2)**2*P*K1)
if __name__=='__main__':
    print(len(T),'split visits; swapped:',T[sw].round(1));print('expected swing of the pair from Gaia positions, dark third star: %.2f km/s'%KO)
    for n,o,x0 in(('no third star','',None),('third star, Gaia clock and shape','gaia',None),('third star, everything free','free',[80,80,-16,0,9,249.4,.26,.12,886.])):
        x,e,c,r=fit(o,x0=x0);print('%-34s chi2 %.0f of %d  K %.1f+-%.1f %.1f+-%.1f gamma %.1f clock %+.0f+-%.0f min'%(n,c,2*len(T)-len(x),x[0],e[0],x[1],e[1],x[2],x[3]*1440,e[3]*1440),'masses %.3f %.3f'%m(x[0],x[1]),'outer',x[4:].round(2),e[4:].round(2))
    x,e,c,r=fit('gaia')
    # any wrong direction? turn the outer orbit by half a turn (Gaia positions cannot tell), scan the outer period blindly
    PS=1/np.linspace(1/2000,1/20,1500);S=[]
    for p2 in PS:
        w=2*np.pi*T/p2;q=2*np.pi*(T-T0)/P;W=np.r_[1/np.hypot(EA,1.5),1/np.hypot(EB,1.5)];s,c_=np.sin(q),np.cos(q);O=np.ones(len(T));z=0*O
        M=np.c_[np.r_[s,z],np.r_[z,s],np.r_[c_,z],np.r_[z,c_],np.r_[O,O],np.r_[np.sin(w),np.sin(w)],np.r_[np.cos(w),np.cos(w)]]*W[:,None];y=np.r_[A,B]*W;c1=np.linalg.lstsq(M,y,rcond=None)[0];S.append(((y-M@c1)**2).sum())
    S=np.array(S);j=np.argsort(S)[:8];print('blind search 20-2000 d, sine: best',[(round(PS[i],1),round(S[i],0)) for i in j[:5]])
    print('visit, leftover of star 1 and 2 after the pair orbit alone, expected pull');u,v=inner(T,x[0],x[1],0,0,x[3]);o=x[4]*kep(T,G['P'],G['e'],G['w'],G['tp'])
    for i in range(len(T)):print('  %.1f %+.1f %+.1f | %+.1f'%(T[i],A[i]-x[2]-u[i],B[i]-x[2]-v[i],o[i]))
