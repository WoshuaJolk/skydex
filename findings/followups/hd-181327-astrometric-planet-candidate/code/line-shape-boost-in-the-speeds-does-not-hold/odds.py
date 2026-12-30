# odds of the Gaia orbit from the DACE speeds. run: odds.py g|h [variant]
import sys; HH=sys.argv[1]; VV=sys.argv[2] if len(sys.argv)>2 else 'real'; sys.argv=['x',HH,'1']
import numpy as np
from post import kep,MS,MJ
from dace import load
d=load('HD181327'); f=lambda k:np.array([np.nan if x is None else float(x) for x in d[k]])
sel=np.array([a and x=='POSTDRS_A' for a,x in zip(d['is_latest_drs'],d['source_product_file_ext'])])
bj,rv,er,bi,ebi=[f(k)[sel] for k in('rjd','rv','rv_err','ccf_bispan','ccf_bispan_err')]; bj+=2400000
N=np.floor(bj-.2); un=np.unique(N); T0=2457936.875; JG=np.exp(np.linspace(np.log(3),np.log(60),25))
def nightly(w=None):
    o=[]
    for n in un:
        k=N==n; q=1/er[k]**2; o.append((bj[k].mean(),(q*rv[k]).sum()/q.sum(),q.sum()**-.5,(q*bi[k]).sum()/q.sum(),2*q.sum()**-.5,k.sum()))
    return np.array(o)
Z=nightly(); t,v,s,B,sB=Z[:,:5].T; post=(t>2457173)*1.
def curves(p,t,k,seed=5):
    q=p[np.random.default_rng(seed).choice(len(p),k,replace=False)]; P,mm,e=np.exp(q[:,0:1]),np.exp(q[:,1:2])*MJ,q[:,2:3]
    E=kep(2*np.pi*((t-T0)/365.25/P)-q[:,6:7],e); nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); K=28.4329*(mm/MJ)*np.sqrt(1-q[:,3:4]**2)*P**(-1/3)*(MS+mm)**(-2/3)/np.sqrt(1-e*e)
    w=q[:,4:5]; return K*(np.cos(nu+w)+e*np.cos(w)),K[:,0],q
def lnl(Y,M,s): # nuisance columns with flat priors, jitter marginalised (log-uniform 3-60 m/s)
    o=[]
    for j in JG:
        g=1/np.sqrt(s*s+j*j); Mw=M*g[:,None]; Q,R=np.linalg.qr(Mw); y=Y*g; c=(y*y).sum(-1)-((y@Q)**2).sum(-1); o.append(-.5*c+np.log(g).sum()-np.log(abs(np.diag(R))).sum())
    a=np.array(o); m=a.max(0); return m+np.log(np.exp(a-m).mean(0))
def odds(v,C,M,s):
    a=lnl(v-C,M,s); b=a.max(); return float(b+np.log(np.exp(a-b).mean())-lnl(v,M,s)),np.exp(a-b)
def mat(post,B=None): o=np.c_[1-post,post] if 0<post.sum()<len(post) else np.ones((len(post),1)); return o if B is None else np.c_[o,(B+30)/25]
PO=np.concatenate([np.load(f'post_{HH}{k}.npy') for k in(1,2,3)])
if __name__=='__main__' and VV=='real':
    C,K,q=curves(PO,t,20000); print('nights',len(t),'speeds',sel.sum(),'| 2003:',np.round(Z[:2],1).tolist())
    y=np.floor(t); A=np.ones(len(t),bool); no2=A.copy(); no2[1]=False; no3=A.copy(); no3[:2]=False; clip=A.copy()
    def show(nm,k,b):
        M=mat(post[k],B[k] if b else None); l,w=odds(v[k],C[:,k],M,s[k]); w/=w.sum(); o=np.argsort(K); kq=np.interp([.16,.5,.84],np.cumsum(w[o]),K[o]); P=np.exp(q[:,0]); o2=np.argsort(P); pq=np.interp([.16,.5,.84],np.cumsum(w[o2]),P[o2])
        print(HH,'%-34s %-9s lnodds %6.2f  K %s P %s ess %d'%(nm,'shape' if b else 'plain',l,np.round(kq,1),np.round(pq,2),1/(w**2).sum()))
    for nm,k in(('all 28 nights',A),('without the 82 s exposure (3 Aug 03)',no2),('without either 2003 night',no3)):
        for b in(0,1): show(nm,k,b)
    # leave one night out, with the shape correction
    r=[]
    for i in range(len(t)): k=A.copy(); k[i]=False; r.append(odds(v[k],C[:8000][:,k],mat(post[k],B[k]),s[k])[0])
    k=np.argsort(r); print('leave one out (shape): lowest',[(round(r[i],2),round(t[i]-2400000,1),round(B[i],0)) for i in k[:4]],'highest',[(round(r[i],2),round(t[i]-2400000,1),round(B[i],0)) for i in k[-3:]])
