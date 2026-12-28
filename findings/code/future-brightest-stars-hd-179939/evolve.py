# change of a star's V brightness with time, from the star models of Ekstrom et al. 2012
from lib import *
E=pd.concat([rd(f'eks_{r}',['Mini','Line','Time','logL','logTe']) for r in 'nr'],ignore_index=True); MG=np.exp(np.linspace(np.log(.9),np.log(60),330)); MS=sorted(E.Mini.dropna().unique()); lm=np.log(MS)
def BC(T):
    X=np.log10(T); p1=[-0.118115450538963E6,0.137145973583929E6,-0.636233812100225E5,0.147412923562646E5,-0.170587278406872E4,0.788731721804990E2]; p2=[-0.370510203809015E5,0.385672629965804E5,-0.150651486316025E5,0.261724637119416E4,-0.170623810323864E3]; p3=[-0.190537291496456E5,0.155144866764412E5,-0.421278819301717E4,0.381476328422343E3]
    f=lambda p:sum(a*X**i for i,a in enumerate(p)); return np.where(X>3.9,f(p1),np.where(X>3.7,f(p2),f(p3)))
TR={}
for r in 'nr':
    e=E[E.Rot==r]; P={m:e[e.Mini==m].sort_values('Line') for m in MS}; A={k:np.array([P[m][k].values for m in MS]) for k in('Time','logL','logTe')}
    O={k:np.array([[np.interp(x,lm,A[k][:,j]) for j in range(400)] for x in np.log(MG)]) for k in('logL','logTe')}; O['Time']=10**np.array([[np.interp(x,lm,np.log10(np.maximum(A['Time'][:,j],1))) for j in range(400)] for x in np.log(MG)])/1e6
    O['Mv']=4.74-2.5*O['logL']-BC(10**O['logTe']); O['w']=np.maximum(np.gradient(O['Time'],axis=1),0)*(MG**-1.35)[:,None]; TR[r]=O
def draw(lT,eT,Mv,eM,n,rng,times):
    """n draws of the change in V magnitude at each time (Myr from now); 99 = the star does not shine then. Also returns mass."""
    out=[]; ms=[]
    for r,k in(('n',n//2),('r',n-n//2)):
        O=TR[r]; p=O['w']*np.exp(-.5*((O['logTe']-lT)/eT)**2-.5*((O['Mv']-Mv)/eM)**2); s=p.sum()
        if not s>0: return None,None
        for q in rng.choice(p.size,k,p=(p/s).ravel()):
            i,j=divmod(q,400); t=O['Time'][i,j]+times; y=np.interp(t,O['Time'][i],O['Mv'][i])-O['Mv'][i,j]; y[(t<0)|(t>O['Time'][i,-1])]=99; out.append(y); ms.append(MG[i])
    o=rng.permutation(n); return np.array(out,np.float32)[o],np.array(ms)[o]
