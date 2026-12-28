"""ASAS-SN alone: tilt of the orbit and eclipse times, season by season. Star sizes, orbit shape and clock from the entry."""
import numpy as np,pandas as pd,sys,importlib.util
from scipy.optimize import least_squares
s=importlib.util.spec_from_file_location('em','tj/eclipse_model.py');em=importlib.util.module_from_spec(s);s.loader.exec_module(em)
P,T0,PH2=3.7323517,53456.7548,.6865;E,W=em.E,em.W
def f2M(nu):
    EE=2*np.arctan(np.sqrt((1-E)/(1+E))*np.tan(nu/2));return EE-E*np.sin(EE)
def geo(ph,tilt):
    """sky distance of the centres (orbit size = 1) and which star is in front; ph = orbit share since the main eclipse"""
    M=f2M(np.pi/2-W)+2*np.pi*ph;EE=M+E*np.sin(M)
    for _ in range(12):EE-=(EE-E*np.sin(EE)-M)/(1-E*np.cos(EE))
    nu=2*np.arctan2(np.sqrt(1+E)*np.sin(EE/2),np.sqrt(1-E)*np.cos(EE/2));r=(1-E**2)/(1+E*np.cos(nu));return r*np.sqrt(1-(np.sin(nu+W)*np.sin(np.radians(tilt)))**2),np.sin(nu+W)>0
lam,a1,a2,b1,b2,_=em.BANDS['visible'];q0=em.Q_TESS*em.planck(lam,em.T2)/em.planck(lam,em.T1)/(em.planck(790,em.T2)/em.planck(790,em.T1))
def flux(ph,tilt,q=q0,l3=0.):
    z,m=geo(ph,tilt);l1=(1-l3)/(1+q);l2=1-l3-l1;o=np.ones(len(ph));k=m&(z<em.R1+em.R2);o[k]-=l1*em.hidden(z[k],em.R1,em.R2,a1,a2);k=(~m)&(z<em.R1+em.R2);o[k]-=l2*em.hidden(z[k],em.R2,em.R1,b1,b2);return o
g=np.linspace(-.5,.5,20001);g_=g[(abs(g)<.03)|(abs(g+1-PH2)<.04)];z,m=geo(g_,84.5);p2=g_[~m][np.argmin(z[~m])]%1
def load(fn='as.csv'):
    d=pd.read_csv(fn,comment='#');d=d[(d.aperture==d.aperture.min())].dropna(subset=['mag','mag_err']);d['mjd']=d.bjd-2400000.5;d['yr']=2000+(d.mjd-51544)/365.25;d['s']=np.floor(d.yr+.42).astype(int);d['ph']=((d.mjd-T0)/P+.5)%1-.5
    d=d[d.mag_err<.03];h1=abs(d.ph)*P*24;h2=abs((d.ph-PH2+.5)%1-.5)*P*24;d['out']=(h1>3.2)&(h2>2.9);d['h1']=((d.ph+.5)%1-.5)*P*24;d['h2']=((d.ph-PH2+.5)%1-.5)*P*24
    d['key']=d.camera+'_'+d.s.astype(str);n=d[d.out].groupby('key').mag.agg(['median','size',lambda x:1.48*np.median(abs(x-x.median()))]);n.columns=['m0','n0','sc'];d=d.join(n,on='key');d=d[(d.n0>=15)&(d.sc<.04)];d['f']=10**(-.4*(d.mag-d.m0));d['sg']=np.maximum(d.sc,.008)*.921;return d.sort_values('mjd')
if __name__=='__main__':
    print('second eclipse phase in this model %.4f (clock of the entry %.4f)'%(p2,PH2))
    d=load();print(len(d),d.groupby('s').agg(n=('f','size'),sc=('sc','median'),inn=('out',lambda x:(~x).sum()),t0=('yr','min'),t1=('yr','max')).round(3).to_string())
    k=~d.out;d=d[k];off=PH2-p2
    def phs(q,dt):  # dt in days; second eclipse of the model moved to the clock
        ph=((q.mjd.values-dt-T0)/P+.5)%1-.5;sec=abs((ph-PH2+.5)%1-.5)<.05;return np.where(sec,ph-off,ph)
    S=np.sort(d.s.unique())
    def res(p):
        o=[]
        for i,s in enumerate(S):
            q=d[d.s==s];o.append((q.f.values-flux(phs(q,p[2+len(S)+i]),p[2+i],p[0],p[1]))/q.sg.values)
        return np.r_[np.concatenate(o),(p[0]-q0)/.05,(p[1]-.01)/.02]
    p0=np.r_[q0,.01,86.5-.33*(S-2016.),np.zeros(len(S))];r=least_squares(res,p0,x_scale=np.r_[.03,.02,np.full(len(S),.3),np.full(len(S),.002)],loss='soft_l1',f_scale=2,max_nfev=60)
    c=np.sqrt(np.diag(np.linalg.pinv(r.jac.T@r.jac)));c*=np.sqrt(2*r.cost/len(d));n=len(S);print('light ratio %.3f third light %.3f'%tuple(r.x[:2]),'reduced chi2 %.2f'%(2*r.cost/len(d)))
    for i,s in enumerate(S):
        q=d[d.s==s];print(s,'mean year %.2f'%q.yr.mean(),'from edge-on %.2f +- %.2f'%(90-r.x[2+i],c[2+i]),'late by %.1f +- %.1f min'%(r.x[2+n+i]*1440,c[2+n+i]*1440),'n',len(q))
