# own2.py: my own noise model, flag, widths, matched and permutation tests. In: own.parquet, ../deep/work2.parquet (parameters, flags only)
import numpy as np,pandas as pd
rng=np.random.default_rng(3)
d=pd.read_parquet('../deep/work2.parquet').merge(pd.read_parquet('own.parquet'),on='source_id'); d=d[d.DA&(d.ruwe<1.4)&(d.np>=6)&(d.gm<18.5)&d.mass_H.between(.45,1.3)].reset_index(drop=True)
off=d.teff_H.between(7500,9600)|d.teff_H.between(13800,20000)
# noise: median of my scatter among the 150 off-strip stars nearest in G
o=d[off].sort_values('gm'); G=o.gm.values; S=o.madg.values
def loc(g):
    i=np.searchsorted(G,g); a=max(0,i-75); return a,min(len(G),a+150)
n0=np.empty(len(d)); pn=np.empty(len(d))
for k,(g,s) in enumerate(zip(d.gm,d.madg)): a,b=loc(g); n0[k]=np.median(S[a:b]); pn[k]=(np.sum(S[a:b]>=s)+.5)/(b-a+1)
d['n0']=n0; d['a']=np.sqrt(np.clip(d.madg**2-n0**2,0,None)); d['z']=np.log(d.madg/n0)*np.sqrt(d.np); d['A2']=d.madg**2-n0**2; d['pn']=pn
print('stars',len(d),'in range',d.teff_H.between(10000,13200).sum(),'noise by G',[(g,round(np.median(d.n0[(d.gm-g).abs()<.1]),1)) for g in (15,16,17,17.5,18,18.4)])
print('rank corr my a vs method 1 (its flagged stars)',d[d.puls][['a','ag']].corr('spearman').iloc[0,1].round(3),'ratio',np.median(d.a[d.puls]/d.ag[d.puls]).round(2))
TB=np.arange(10000,13201,400)
def W(x,y,TB=TB,T='teff_H',f=None):
    w=v=0; n=k=0
    if f is None: q=x[T].between(7500,9600)|x[T].between(13800,20000); f=(y[q].sum()+.3)/(q.sum()+.6)
    for t0,t1 in zip(TB[:-1],TB[1:]):
        c=(x[T]>=t0)&(x[T]<t1); N=c.sum(); 
        if N==0: continue
        Y=y[c].sum(); p=(Y+.5)/(N+1); h=t1-t0; w+=h*(Y/N-f); v+=h*h*p*(1-p)/N; n+=N; k+=Y
    return w,np.sqrt(v),k,n,f
def show(l,A,B): r=B[0]/A[0]; e=abs(r)*np.hypot(A[1]/A[0],B[1]/B[0]); print(f'{l:62s} {A[0]:4.0f}+-{A[1]:3.0f} ({A[2]}/{A[3]}, off {100*A[4]:.1f}%) {B[0]:4.0f}+-{B[1]:3.0f} ({B[2]}/{B[3]}, off {100*B[4]:.1f}%) ratio {r:.2f}+-{e:.2f}  {(A[0]-B[0])/np.hypot(A[1],B[1]):.1f} sig')
fl=lambda x,am,z=2.5:(x.a>=am)&(x.z>z)
A=d[d.mass_H.between(.55,.65)]; B=d[(d.mass_H>=.70)&(d.mass_H<.95)]
for am in (8,10,12,15,20,30): show(f'OWN estimator, >= {am} mmag, G<18.5',W(A,fl(A,am)),W(B,fl(B,am)))
for g in ((13,17),(17,17.5),(17.5,18),(18,18.5)): a=A[A.gm.between(*g)]; b=B[B.gm.between(*g)]; show(f'  >=12, G {g}',W(a,fl(a,12)),W(b,fl(b,12)))
# G-matched: for every massive strip star draw normal-mass stars with same G (0.1) and same 400 K bin; repeated
s=d[d.teff_H.between(10000,13200)].copy(); s['tb']=((s.teff_H-10000)//400).astype(int); s['gb2']=(s.gm//.25).astype(int); s['y']=fl(s,12)
a=s[s.mass_H.between(.55,.65)]; b=s[(s.mass_H>=.7)&(s.mass_H<.95)]
# reweight normal stars in each T bin to the massive G distribution
wA=wB=0
for t in range(8):
    x=a[a.tb==t]; z=b[b.tb==t]; ga=x.groupby('gb2').y.agg(['mean','size']); gb=z.groupby('gb2').size(); j=ga.join(gb.rename('m'),how='inner'); wA+=400*np.average(j['mean'],weights=j.m); wB+=400*z.y.mean()
print(f'G-matched widths (no off-strip subtraction): normal {wA:.0f}, massive {wB:.0f}, ratio {wB/wA:.2f}')
# threshold-free: integrated mean and winsorised excess variance
for cap in (400,1600):
    R=[]
    for x in (A,B):
        w=v=0; e2=np.clip(x.A2,-cap,cap); q=x.teff_H.between(7500,9600)|x.teff_H.between(13800,20000); f=e2[q].mean()
        for t0,t1 in zip(TB[:-1],TB[1:]): c=(x.teff_H>=t0)&(x.teff_H<t1); w+=400*(e2[c].mean()-f); v+=160000*e2[c].var()/c.sum()
        R.append((w,np.sqrt(v)))
    r=R[1][0]/R[0][0]; print(f'threshold-free integrated excess variance (capped {cap} mmag^2): ratio {r:.2f}+-{r*np.hypot(R[0][1]/R[0][0],R[1][1]/R[1][0]):.2f} -> rms ratio {np.sqrt(r):.2f}')
# permutation: temperature measured from the strip centre of its own mass (ridge fitted in method 1), masses shuffled between the two groups in cells of offset and G
c=lambda m:(11.86-.5*np.exp(.05)+2.91*np.log(m/.6)-3.6*np.log(m/.6)**2)*1000; ab=pd.concat([a,b]); ab['off']=ab.teff_H-c(ab.mass_H); ab['cell']=(ab.off//150).astype(int)*100+ab.gb2; ab['M']=ab.mass_H>.68; q=ab[ab.off.between(-500,500)]; 
st=lambda M:q.y[M].mean()/q.y[~M].mean(); obs=st(q.M.values); P=[]
for _ in range(2000): m=q.groupby('cell').M.transform(lambda v:rng.permutation(v.values)).values.astype(bool); P.append(st(m))
P=np.array(P); print(f'within 500 K of the ridge: share massive/normal {obs:.2f}; shuffled {P.mean():.2f}+-{P.std():.2f}, min {P.min():.2f}; z {(P.mean()-obs)/P.std():.1f}')
# grids and other samples
for h,o_ in ((200,0),(300,50),(800,0)): show(f'grid {h} K',W(A,fl(A,12),np.arange(9900+o_,13301,h)),W(B,fl(B,12),np.arange(9900+o_,13301,h)))
k=d.kTs>0
for l,m in (('with DESI entry',k),('without DESI entry',~k),('with DESI, plain DA only',k&d.desi_type.fillna('').str.fullmatch('DAZ?'))): a_=A[m[A.index]]; b_=B[m[B.index]]; show(l,W(a_,fl(a_,12)),W(b_,fl(b_,12)))
x=d[k]; a_=x[x.kMs.between(.55,.65)]; b_=x[x.kMs.between(.7,.95)]; show('DESI spectroscopic T,M',W(a_,fl(a_,12),T='kTs'),W(b_,fl(b_,12),T='kTs'))
a_=x[x.kMp.between(.55,.65)]; b_=x[x.kMp.between(.7,.95)]; show('DESI photometric T,M (Kilic)',W(a_,fl(a_,12),T='kTp'),W(b_,fl(b_,12),T='kTp'))
for am in (12,): 
    a_=A[A.north]; b_=B[B.north]; show('north',W(a_,fl(a_,am)),W(b_,fl(b_,am))); a_=A[~A.north]; b_=B[~B.north]; show('south',W(a_,fl(a_,am)),W(b_,fl(b_,am)))
for (m0,m1) in ((.70,.75),(.75,.85),(.85,.95),(.95,1.3)): b_=d[(d.mass_H>=m0)&(d.mass_H<m1)]; show(f'mass {m0}-{m1}',W(A,fl(A,12)),W(b_,fl(b_,12)))
d.to_parquet('own2.parquet')
