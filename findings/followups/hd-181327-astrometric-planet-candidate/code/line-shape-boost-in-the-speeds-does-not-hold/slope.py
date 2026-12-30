# is the shape correction real? slope of speed against bisector inside single nights, and between nights
from odds import *
X=[];Y=[];E=[]
for n in un:
    k=N==n
    if k.sum()<2: continue
    w=1/er[k]**2; X+=list(bi[k]-(w*bi[k]).sum()/w.sum()); Y+=list(rv[k]-(w*rv[k]).sum()/w.sum()); E+=list(er[k])
X,Y,E=map(np.array,(X,Y,E)); nn=len(X); ng=sum((N==n).sum()>1 for n in un)
def sl(x,y,e,j=6): w=1/(e**2+j*j); return (w*x*y).sum()/(w*x*x).sum()
b=sl(X,Y,E); g=np.random.default_rng(1); grp=np.concatenate([[n]*(N==n).sum() for n in un if (N==n).sum()>1]); ug=np.unique(grp); B_=[]
for _ in range(2000):
    c=np.concatenate([np.where(grp==h)[0] for h in g.choice(ug,len(ug))]); B_.append(sl(X[c],Y[c],E[c]))
print('inside nights: %d speeds in %d nights, slope %.2f +- %.2f'%(nn,ng,b,np.std(B_)))
o=mat(post,B); r=np.linalg.lstsq(o/np.hypot(s,14)[:,None],v/np.hypot(s,14),rcond=None)[0]; cv=np.linalg.inv((o/np.hypot(s,14)[:,None]).T@(o/np.hypot(s,14)[:,None]))
print('between nights, no planet: slope %.2f +- %.2f'%(r[2]/25,cv[2,2]**.5/25))
C,K,q=curves(PO,t,20000)
l,w=odds(v,C,o,s); w/=w.sum(); top=np.argsort(-w)[:2000]; sp=[np.linalg.lstsq(o/np.hypot(s,12)[:,None],(v-C[i])/np.hypot(s,12),rcond=None)[0][2]/25 for i in top]; print('between nights, with the orbit: slope %.2f'%((w[top]*sp).sum()/w[top].sum()))
P0=mat(post)
for nm,bb in(('0 (none)',0),('inside-night slope',b),('inside + 1 sigma',b+np.std(B_)),('inside - 1 sigma',b-np.std(B_)),('-0.3',-.3),('-0.45',-.45),('-0.6',-.6)):
    ss=np.hypot(s,abs(bb)*sB); vv=v-bb*B; l,_=odds(vv,C,P0,ss); k=np.arange(len(t))>1; l2,_=odds(vv[k],C[:,k],P0[k],ss[k]); res=vv-P0@np.linalg.lstsq(P0,vv,rcond=None)[0]; print(HH,'fixed slope %-20s %.2f: odds %.2f  (no 2003 nights %.2f)  night scatter %.1f'%(nm,bb,l,l2,res.std(ddof=2)))
