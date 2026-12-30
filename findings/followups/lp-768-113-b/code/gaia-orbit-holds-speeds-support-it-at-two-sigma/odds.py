# do the speeds support the Gaia orbit of LP 768-113? ln odds of the Gaia-only orbits (nothing fitted but zero point and jitter) against no planet, and node against opposite node
import csv,sys,numpy as np; ARG=sys.argv[1:]; sys.argv=['x','g','1']
from post import kep,MS,MJ
T0=2457936.875; NODE=None; JG=np.exp(np.linspace(np.log(1),np.log(30),25)); PO=np.concatenate([np.load(f'post_g{k}.npy') for k in(1,2,3,4)]); Q=PO[np.random.default_rng(5).choice(len(PO),12000,replace=False)]
NODE=np.cos(Q[:,5]-np.radians(8.2))>0  # the entry's node (8.2 deg) or the opposite one
def curves(t,q=Q):
    P,mm,e=np.exp(q[:,0:1]),np.exp(q[:,1:2])*MJ,q[:,2:3]; E=kep(2*np.pi*((t-T0)/365.25/P)-q[:,6:7],e); nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
    K=28.4329*(mm/MJ)*np.sqrt(1-q[:,3:4]**2)*P**(-1/3)*(MS+mm)**(-2/3)/np.sqrt(1-e*e); w=q[:,4:5]; return K*(np.cos(nu+w)+e*np.cos(w)),K[:,0]
def lnl(Y,M,s,red=0,t=None):
    # zero point and other columns with flat priors; jitter marginalised; optional share of the jitter that is correlated over 10 days
    o=[]
    for j in JG:
        if red: L=np.linalg.cholesky(np.diag(s*s+(1-red)*j*j)+red*j*j*np.exp(-abs(t[:,None]-t)/10)); Yw=np.linalg.solve(L,Y.T).T if Y.ndim>1 else np.linalg.solve(L,Y); Mw=np.linalg.solve(L,M); ld=np.log(np.diag(L)).sum()
        else: g=1/np.sqrt(s*s+j*j); Yw=Y*g; Mw=M*g[:,None]; ld=-np.log(g).sum()
        U,R=np.linalg.qr(Mw); c=(Yw*Yw).sum(-1)-((Yw@U)**2).sum(-1); o.append(-.5*c-ld-np.log(abs(np.diag(R))).sum())
    a=np.array(o); m=a.max(0); return m+np.log(np.exp(a-m).mean(0))
lme=lambda a:a.max()+np.log(np.exp(a-a.max()).mean())
def test(t,v,s,extra=None,red=0,C=None):
    M=np.ones((len(t),1)); M=M if extra is None else np.c_[M,(extra-extra.mean())/extra.std()]
    if C is None: C=curves(t)[0]
    n=lnl(v,M,s,red,t); a=lnl(v-C,M,s,red,t); h=NODE; return lme(a)-n,lme(a[h])-lme(a[~h]),a
if __name__=='__main__':
    R=[r for r in csv.DictReader(open('carm.csv')) if r['in_a_rv']=='true']; g=lambda k:np.array([float(r[k]) for r in R]); t,v,s=g('bjd'),g('a_rv_ms'),g('err_a_rv_ms'); K=curves(t)[1]; A=np.ones(len(t),bool); L=A.copy(); L[-1]=False
    for nm,k,ex,red in(('24 speeds',A,None,0),('correlated noise (half, 10 d)',A,None,.5),('correlated noise (all, 10 d)',A,None,.95),('with BIS slope',A,'ccf_bis',0),('with H-alpha slope',A,'halpha',0),('with dLW slope',A,'dlw',0),('without 2020',L,None,0),('without 2020, correlated',L,None,.95)):
        o,n,a=test(t[k],v[k],s[k],None if ex is None else g(ex)[k],red); w=np.exp(a-a.max()); w/=w.sum(); f=lambda x:np.round(np.interp([.16,.5,.84],np.cumsum(w[np.argsort(x)]),np.sort(x)),2)
        print('%-30s ln odds planet/no planet %.2f, right/opposite node %.2f | K %s P %s m %s'%(nm,o,n,f(K),f(np.exp(Q[:,0])),f(np.exp(Q[:,1]))))
    y=2016+(t-2457388.5)/365.25
    for a,b in((2016,2017.3),(2017.3,2018.2),(2018.2,2021)): m=(y>a)&(y<b); print(a,b,m.sum(),'mean speed %.1f sd %.1f'%(v[m].mean(),v[m].std()),*['%s %.3f'%(q,g(q)[m].mean()) for q in('ccf_bis','halpha','dlw','ccf_fwhm','ccf_contrast')])
