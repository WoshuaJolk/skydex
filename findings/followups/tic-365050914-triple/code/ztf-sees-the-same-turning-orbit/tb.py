"""cos i of the pair over time in the entry's two three-body solutions (own integrator), and the Gaia visits"""
import numpy as np,json,ctypes,pandas as pd
G=2.959122082855911e-4
def kepl(P_,k,h,L,i,Om,M):
    e=np.hypot(k,h);w=np.arctan2(h,k);MA=(L-w)%(2*np.pi);E=MA
    for _ in range(60):E-=(E-e*np.sin(E)-MA)/(1-e*np.cos(E))
    a=(G*M*P_**2/4/np.pi**2)**(1/3);b=np.sqrt(1-e*e);n=2*np.pi/P_;X=a*(np.cos(E)-e);Y=a*b*np.sin(E);q=n*a/(1-e*np.cos(E));VX=-q*np.sin(E);VY=q*b*np.cos(E)
    cO,sO,co,so,ci,si=np.cos(Om),np.sin(Om),np.cos(w),np.sin(w),np.cos(i),np.sin(i);A=np.array([cO*co-sO*so*ci,sO*co+cO*so*ci,so*si]);B=np.array([-cO*so-sO*co*ci,-sO*so+cO*co*ci,co*si]);return X*A+Y*B,VX*A+VY*B
W=[0.784513610477560,0.235573213359357,-1.17767998417887,1.31518632068391];W=W+W[:3][::-1]
C=r'''
#include <math.h>
static void acc(const double*m,const double*x,double*a){for(int i=0;i<9;i++)a[i]=0;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double d[3],r2=0;for(int k=0;k<3;k++){d[k]=x[3*j+k]-x[3*i+k];r2+=d[k]*d[k];}double f=2.959122082855911e-4/(r2*sqrt(r2));for(int k=0;k<3;k++){a[3*i+k]+=f*m[j]*d[k];a[3*j+k]-=f*m[i]*d[k];}}}
void go(const double*m,double*x,double*v,double h,int per,int nout,const double*W,double*out){double a[9];for(int n=0;n<nout;n++){double*o=out+3*n;double r[3],u[3];for(int k=0;k<3;k++){r[k]=x[3+k]-x[k];u[k]=v[3+k]-v[k];}o[0]=r[1]*u[2]-r[2]*u[1];o[1]=r[2]*u[0]-r[0]*u[2];o[2]=r[0]*u[1]-r[1]*u[0];
 for(int q=0;q<per;q++)for(int s=0;s<7;s++){double k=W[s]*h;for(int i=0;i<9;i++)x[i]+=.5*k*v[i];acc(m,x,a);for(int i=0;i<9;i++){v[i]+=k*a[i];x[i]+=.5*k*v[i];}}}}
'''
open('tb.c','w').write(C);import os;os.system('gcc -O3 -march=native -ffast-math -shared -fPIC -o tb.so tb.c -lm');L=ctypes.CDLL('./tb.so')
dp=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
def cosi(p,sgn,nout,step=5.):
    """|cos i| every `step` days from BTJD 2000"""
    m12=p['mEB'];mA=m12/(1+p['q']);mB=m12-mA;mC=p['mC'];M=m12+mC
    r1,v1=kepl(p['P1'],p['k1'],p['h1'],p['L1'],p['i1'],p['Om2']+p['dOm'],m12);r2,v2=kepl(p['P2'],p['k2'],p['h2'],p['L2'],p['i2'],p['Om2'],M)
    f=lambda a,b:np.concatenate([-b*mC/M-a*mB/m12,-b*mC/M+a*mA/m12,b*m12/M]);x=f(r1,r2);v=f(v1,v2);m=np.array([mA,mB,mC]);per=int(round(step/.05));o=np.zeros((nout,3));L.go(dp(m),dp(x),dp(v),ctypes.c_double(sgn*step/per),per,nout,dp(np.array(W)),dp(o));return 2000+sgn*step*np.arange(nout),o[:,2]/np.linalg.norm(o,axis=1)
def track(p):
    a=cosi(p,1,600);b=cosi(p,-1,600);return np.r_[b[0][::-1],a[0][1:]],np.r_[b[1][::-1],a[1][1:]]
yr=lambda t:2014+(t+341.5)/365.25
if __name__=='__main__':
    J=json.load(open('tj/tic365050914_model.json'));T={k:track(J['parameters_'+k]) for k in('co_rotating','counter_rotating')}
    I=pd.read_csv('tj/tic365050914_inclination.csv')
    for k,(t,c) in T.items():
        c=abs(c);print(k,'chi2 against the 12 TESS values %.1f'%(((np.interp(I.btjd_tdb,t,c)-I.abs_cos_i)/I.err)**2).sum(),{y:round(float(np.interp(y,yr(t),c)),4) for y in(2010,2014.6,2016,2018.6,2019.66,2020.55,2021.53,2022.59,2023.6,2024.58,2025.53,2027,2030)})
    np.savez('tracks.npz',**{k+'_'+n:v for k,(t,c) in T.items() for n,v in(('t',t),('c',abs(c)))})
