"""Speed of the calcium gas in Gaia16azv with optical-depth absorption, exp(-tau), which can never remove more than all the light.
Two cases: the gas dims the smooth light only, or the smooth light and the calcium emission too. Written by the AI agent that read the page last.
Run: uv run --with numpy,scipy,pandas python speed_check.py"""
import os
import pandas as pd,numpy as np
from scipy.optimize import lsq_linear
C=os.path.dirname(os.path.abspath(__file__))+'/'
M=pd.read_csv(C+'rp_response.csv'); wl=np.array([float(c) for c in M.columns if c!='pixel']); Q=M.drop(columns='pixel').to_numpy(float); pw=M.pixel.to_numpy(float)
lam=pd.read_csv(C+'rp_pixels.csv').rp_wavelength_nm.to_numpy(); c0=2.998e5; L=np.array([849.8,854.2,866.2]); gf=np.array([.11,1.,.6])
bb=lambda t:(wl/800.)**-5/np.expm1(1.4387769e7/(wl*t))*np.expm1(1.4387769e7/(800.*t)); dust=lambda a:10**(-.4*a*.62*(800./wl)**1.6)
cont=np.array([bb(t)*dust(a) for t in (2500,3500,5000,9000) for a in (0.,3.,6.)])
def prep(sets,z):
    Y=[];E=[];P=[]
    for x,y,e in sets:
        l=np.interp(x,np.arange(60),lam); k=(l>690)&(l<1010)&(x>9)&(x<51); g=np.median(y[k]); yy=y[k]/g; Y.append(yy);E.append(np.hypot(e[k]/g,.03*np.clip(yy,.3,None)));P.append(np.array([np.interp(x[k],pw,Q[:,i]) for i in range(len(wl))]).T/g)
    Y=np.concatenate(Y);E=np.concatenate(E); P=np.vstack(P)/E[:,None]; return Y/E,P/np.median(P.sum(1)),len(Y)
def run(name,sets,z=.00244):
    y,P,N=prep(sets,z); em=np.array([sum(g*np.exp(-.5*((wl-c*(1+z))/(c*s/c0))**2) for c,g in zip(L,(.5,1,.9))) for s in (1500,2500,4000)])
    def fit(tr,ea):
        B=np.vstack([cont*tr,em*(tr if ea else 1)]).T; A=P@B; n=np.linalg.norm(A,axis=0); return 2*lsq_linear(A/n,y,bounds=(0,np.inf)).cost
    for ea in (False,True):
        o={}
        for u in range(0,14001,1000):
            for s in (300,1000,1500,2500,4000):
                for tau in (.3,1,3,10,40):
                    T=sum(g*np.exp(-.5*((wl-c*(1+z)*(1-u/c0))/(c*s/c0))**2) for c,g in zip(L,gf)); o[u,s,tau]=fit(np.exp(-tau*T),ea)
        m=pd.Series(o); u=m.groupby(level=0).min(); B=u.min(); ok=u[u<B+4*max(1,B/N)].index; sl=m[(m.index.get_level_values(0)<=1000)&(m.index.get_level_values(1)<=1500)].min()
        print(name,'emission absorbed too' if ea else 'only smooth light absorbed','N %d none %.0f best %.0f %s allowed %d-%d slow %.0f'%(N,fit(np.ones_like(wl),ea),B,tuple(map(float,m.idxmin())),min(ok),max(ok),sl),flush=True)
S=pd.read_csv(C+'gaia_spectra.csv'); S=S[S.band=='rp']; f=lambda a,b:[(q.pixel.to_numpy(),q.flux.to_numpy(),q.error.to_numpy()) for v,q in S[(S.day>=a)&(S.day<=b)].groupby('visit')]
run('azv days 0-7',f(-1,8)); run('azv days 49,81',f(48,82))
X=pd.read_csv(C+'comparison_spectra.csv')
for al,d in (('Gaia18dff',31),('Gaia18dff',0),('Gaia17bmy',67)):
    q=X[(X.alert==al)&(abs(X.day-d)<1)]; run('%s day %d'%(al,d),[(q.pixel.to_numpy(),q.flux.to_numpy(),q.error.to_numpy())],.0024 if al=='Gaia18dff' else .00013)
