# star models of Ekstrom et al. 2012: joint estimate of initial mass and remaining life from temperature and luminosity
from lib import *
E=rd('eks',['Mini','Line','Time','logL','logTe'])
MG=np.exp(np.linspace(np.log(5),np.log(60),240))
def build(rot):
    e=E[E.Rot==rot]; ms=sorted(e.Mini.unique()); P={m:e[e.Mini==m].sort_values('Line') for m in ms}; n=min(len(p) for p in P.values()); 
    A={k:np.array([P[m][k].values[:n] for m in ms],float) for k in('Time','logL','logTe')}; A['Time']=np.log10(np.maximum(A['Time'],1)); lm=np.log(ms); O={}
    for k in A: O[k]=np.array([[np.interp(x,lm,A[k][:,j]) for j in range(n)] for x in np.log(MG)])
    O['Time']=10**O['Time']; return O
R={}
for r in 'nr':
    o=build(r); t=o['Time']; rem=t[:,-1:]-t; dt=np.gradient(t,axis=1); w=np.maximum(dt,0)*(MG**-2.35*MG)[:,None]   # initial mass function, even spread of birth times
    R[r]=(o['logTe'].ravel(),o['logL'].ravel(),(MG[:,None]+0*t).ravel(),rem.ravel()/1e6,w.ravel(),t.ravel()/1e6)
def sample(lt,elt,ll,ell,n,rng):
    """draws of (initial mass, remaining life in Myr, age) for a star of log temperature lt and log luminosity ll"""
    out=[]
    for r,k in (('n',n//2),('r',n-n//2)):
        a,b,m,rem,w,t=R[r]; p=w*np.exp(-.5*((a-lt)/elt)**2-.5*((b-ll)/ell)**2)
        if not p.sum()>0: return None
        i=rng.choice(len(p),k,p=p/p.sum()); out.append(np.stack([m[i]*np.exp(rng.normal(0,.005,k)),rem[i],t[i]]))
    return np.concatenate(out,1)
if __name__=='__main__':
    g=np.random.default_rng(1)
    for nm,lt,ll in (('Spica',4.40,4.31),('beta Cru',4.43,4.45),('Betelgeuse',3.55,5.1),('Antares',3.563,4.98),('Canopus',3.87,4.03),('Bellatrix',4.34,3.96)):
        s=sample(lt,.02,ll,.06,4000,g); print(nm,'mass %.1f %.1f %.1f'%tuple(np.percentile(s[0],[16,50,84])),'remaining Myr %.2f %.2f %.2f'%tuple(np.percentile(s[1],[16,50,84])))
