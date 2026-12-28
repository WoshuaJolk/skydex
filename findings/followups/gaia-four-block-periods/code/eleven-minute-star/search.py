"""Tries every period from 2 minutes to 1 day (11.9 million) in Gaia and ZTF together: own level, size and phase in each light curve. Needs numpy and finufft; about a minute."""
import os; os.chdir(os.path.dirname(os.path.abspath(__file__))); exec(open('check.py').read().split("P('1.")[0]); import finufft
df=1/2750/6; n=int(719/df); L=[]
for a in range(0,n,1<<20):
    k=min(1<<20,n-a); mid=1+(a+k//2)*df; s=np.zeros(k)
    for t,y,e in (d[:3] for d in D.values()): w=e**-2; W=w.sum(); q=((y-(w@y)/W)*w*np.exp(2j*np.pi*((mid*t)%1))).astype(complex); x=(2*np.pi*df*t+np.pi)%(2*np.pi)-np.pi; s+=2*abs(finufft.nufft1d1(x,q,k,eps=1e-5,isign=1,nthreads=1))**2/W
    f=mid+(np.arange(k)-k//2)*df; i=np.argpartition(s,-60)[-60:]; L+=list(zip(s[i],f[i]))
o=[]
for s,f in sorted(L,reverse=True):
    if all(abs(f-q)>.002 for q in o): o.append(f)
    if len(o)==8: break
for f in o: v=max((sum(gain(d,x) for d in D.values()),x) for x in f+np.arange(-1e-4,1.01e-4,1e-5)); P('%.4f minutes: chi-square gain %.1f'%(1440/v[1],v[0]))
