import pandas as pd,numpy as np,warnings; warnings.filterwarnings('ignore')
from scipy.optimize import minimize
from ana import rep,G
o=pd.read_parquet('tmp/ana.parquet'); rng=np.random.default_rng(11)
def fit(q,fn,na,st,T='teff_H',Mc='mass_H'):
    M=q[Mc].values;Te=q[T].values;y=(q.x_s2.values>=12)
    def nll(p):
        A=np.clip(fn(M,p[:na]),1e-4,.98);T0,sl,w,sw,bg,k=p[na:];W=w*np.exp(sw*(M-.65))
        if not(0<bg<.05 and 1.5<k<8 and 200<w<2000 and abs(sw)<4): return 1e9
        f=np.clip(bg+(1-bg)*A*np.exp(-np.abs((Te-T0-sl*(M-.65))/W)**k),1e-6,1-1e-6); return -np.log(np.where(y,f,1-f)).sum()
    x=np.r_[st,11500,4000,500,1,.01,2.2]
    for _ in range(4): r=minimize(nll,x,method='Nelder-Mead',options=dict(maxiter=8000,maxfev=8000,xatol=1e-3,fatol=1e-3)); x=r.x
    return r
for nm,T,Mc,lim in [('GF21','teff_H','mass_H',18.5),('GF21','teff_H','mass_H',17.5),('Vincent','Teff','M',18.5),('Vincent','Teff','M',17.5)]:
    q=o[(o.g3<lim)&(o[Mc]>=.55)&(o[Mc]<1.15)&(o[T]>=9500)&(o[T]<13700)]; L=[]
    for w in [.002,.01,.02,.03,.04,.06,.1]:
        b=min((fit(q,lambda M,p,w=w:p[1]+(p[0]-p[1])/(1+np.exp((M-p[2])/w)),3,[.7,.2,m],T,Mc) for m in (.66,.70)),key=lambda r:r.fun); L.append((w,b.fun,round(b.x[2],3)))
    l=fit(q,lambda M,p:p[0]+p[1]*(M-.7),2,[.5,-1.],T,Mc); m=min(x[1] for x in L)
    print(nm,'G<',lim,'N',len(q),'-dlnL by sigmoid scale (Msun; 10-90% width = 4.4 x):',[(w,round(f-m,1),c) for w,f,c in L],' linear',round(l.fun-m,1),flush=True)
print('add mass noise to G<17.5 stars (true error 0.026 -> about 0.06):')
b=o[o.g3<17.5]
for sg in [0,.03,.054]:
    r=[]
    for _ in range(200 if sg else 1):
        z=b.assign(mass_H=b.mass_H+rng.normal(0,sg,len(b)) if sg else b.mass_H); r.append([rep(z[(z.mass_H>=a)&(z.mass_H<c)],'x_s2',B=2)[0] for g,a,c in G])
    r=np.mean(r,0); print('  sigma',sg,r.round(3),'ratio',round(r[1]/r[0],3))
print('background-subtracted'); 
for lim in [18.5,18,17.5]:
    s=[rep(o[(o.mass_H>=a)&(o.mass_H<c)&(o.g3<lim)],'x_s2')[:2] for g,a,c in G]; bg=[]
    for g,a,c in G:
        z=o[(o.mass_H>=a)&(o.mass_H<c)&(o.g3<lim)]; bg.append([(z[z.teff_H.between(7000,9500)].x_s2>=12).mean(),(z[z.teff_H.between(14000,17000)].x_s2>=12).mean()])
    B=np.mean(bg,1); print('  G<',lim,'off-strip cool/hot',np.round(bg,3).tolist(),'corrected',[round((s[i][0]-B[i])/(1-B[i]),3) for i in (0,1)],'ratio',round((s[1][0]-B[1])/(s[0][0]-B[0]),3))
print('ratio 95% interval by bootstrap over stars')
for lim in [18.5,18,17.5]:
    A=[o[(o.mass_H>=a)&(o.mass_H<c)&(o.g3<lim)&o.teff_H.between(10000,13199.9)] for g,a,c in G]; R=[]
    for _ in range(2000):
        v=[]
        for z in A:
            i=rng.integers(0,len(z),len(z)); T=((z.teff_H.values[i]-10000)//400).astype(int); f=z.x_s2.values[i]>=12; n=np.bincount(T,minlength=8); v.append((np.bincount(T,weights=f,minlength=8)/np.maximum(n,1)).mean())
        R.append(v[1]/v[0])
    print('  G<',lim,np.percentile(R,[2.5,50,97.5]).round(3))
