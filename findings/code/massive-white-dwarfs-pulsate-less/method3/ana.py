import pandas as pd,numpy as np,sys
from scipy.interpolate import UnivariateSpline
from scipy.stats import beta
rng=np.random.default_rng(5)
o=pd.read_parquet('tmp/stars.parquet'); o=o[o.n>=12].copy()
off=((o.teff_H>7000)&(o.teff_H<9500))|((o.teff_H>14000)&(o.teff_H<25000))
def noise(o,off,col,k=1.0):
    b=np.r_[11,13,14,15,15.5,np.arange(16,18.51,.1)]; q=o[off]; c=pd.cut(q.g3,b); m=q.groupby(c,observed=True)[col].median(); x=q.groupby(c,observed=True).g3.median(); n=q.groupby(c,observed=True).size()
    p=np.polyfit(x[n>=15],np.log(m[n>=15]),4,w=np.sqrt(n[n>=15])); return np.exp(np.polyval(p,np.clip(o.g3,x[n>=15].min(),18.5)))
for col in ['s2','s2all']:
    o['n_'+col]=noise(o,off,col); e=o[col]-o['n_'+col]; o['x_'+col]=np.sign(e)*np.sqrt(abs(e))*1000
o['nmad']=noise(o,off,'mad'); e=o['mad']**2-o.nmad**2; o['x_mad']=np.sign(e)*np.sqrt(abs(e))*1000
o.to_parquet('tmp/ana.parquet')
print('noise mmag per transit at G 15,16,17,17.5,18,18.4:',[round(1000*float(np.sqrt(o.n_s2.iloc[(o.g3-g).abs().argmin()])),2) for g in [15,16,17,17.5,18,18.4]])
G=[('0.55-0.65',.55,.65),('0.70-0.95',.70,.95)]
def S(q,flag,lo=10000,hi=13200,w=400,T='teff_H'):
    e=np.arange(lo,hi+1,w); i=np.digitize(q[T],e)-1; k=(i>=0)&(i<len(e)-1); n=np.bincount(i[k],minlength=len(e)-1); f=np.bincount(i[k],weights=flag[k].astype(float),minlength=len(e)-1)
    return n,f
def rep(q,col,thr=12,w=400,T='teff_H',B=2000):
    n,f=S(q,(q[col]>=thr).values,w=w,T=T); s=(f/np.maximum(n,1)).mean()
    bs=(rng.beta(f+.5,n-f+.5,(B,len(n)))).mean(1); bs2=(rng.binomial(n,f/np.maximum(n,1),(B,len(n)))/np.maximum(n,1)).mean(1)
    return s,bs2.std(),n,f,bs
if __name__=='__main__':
    for nm,sel in [('all G<18.5',o.g3<18.5),('G<18',o.g3<18),('G<17.5',o.g3<17.5)]:
      for col in ['x_s2','x_s2all','x_mad']:
        r=[]
        for g,a,b in G:
            q=o[sel&(o.mass_H>=a)&(o.mass_H<b)]; s,e,n,f,bs=rep(q,col); r.append((s,e))
            if col=='x_s2': print(nm,g,'n',n.tolist(),'flag',f.astype(int).tolist(),'share',(f/np.maximum(n,1)).round(2).tolist())
        R=r[1][0]/r[0][0]; print(f'  {nm} {col}: mean share {r[0][0]:.3f}+-{r[0][1]:.3f} vs {r[1][0]:.3f}+-{r[1][1]:.3f}; width K {3200*r[0][0]:.0f} vs {3200*r[1][0]:.0f}; ratio {R:.2f}+-{R*np.hypot(r[0][1]/r[0][0],r[1][1]/r[1][0]):.2f}')
    print('OFF strip flagged share (x_s2>=12):')
    for g,a,b in G+[('0.95-1.25',.95,1.25)]:
        for tn,t0,t1 in [('7000-9500',7000,9500),('14000-17000',14000,17000),('17000-25000',17000,25000)]:
            q=o[(o.mass_H>=a)&(o.mass_H<b)&(o.teff_H>t0)&(o.teff_H<t1)]; print('  ',g,tn,len(q),int((q.x_s2>=12).sum()),round((q.x_s2>=12).mean(),4))
    print('mass bins, summed over 8 bins of 400 K')
    for a in np.arange(.45,1.2,.05):
        q=o[(o.mass_H>=a)&(o.mass_H<a+.05)]; s,e,n,f,bs=rep(q,'x_s2'); s1,e1,*_=rep(q[q.g3<18],'x_s2')
        print(f'  {a:.2f}-{a+.05:.2f} N={n.sum():5d} minbin={n.min():3d} flagged={int(f.sum()):4d} share={s:.3f}+-{e:.3f} raw={f.sum()/n.sum():.3f}  G<18: {s1:.3f}+-{e1:.3f} ', (f/np.maximum(n,1)).round(2).tolist())
