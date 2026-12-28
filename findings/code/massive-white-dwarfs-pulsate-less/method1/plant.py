# plant.py: control C3. Real light curves of stars outside the strip get multi-period sine waves at their real transit times (40 s averaging), inside a planted strip of constant strength and share for all masses;
# temperatures are blurred by half the quoted error. The same estimator, noise model and width count must return equal widths at normal and high mass, and the right strength.
import glob,os,numpy as np,pandas as pd; from measure import star,H
d=pd.read_parquet(H+'deep/work2.parquet'); o=d[d.clean&d.DA&(d.teff_H.between(7500,9600)|d.teff_H.between(13800,22000))&(d.mass_H.between(.55,.65)|d.mass_H.between(.70,.95))].copy(); rng=np.random.default_rng(11)
nm=o[o.mass_H<.66].sample(3000,random_state=1); hm=o[o.mass_H>.69]; o=pd.concat([nm,hm]).set_index('source_id'); n=len(o); Ttrue=rng.uniform(9.5,13.7,n); o['Tobs']=(Ttrue+.5*np.clip(o.eteff_H/1000,.03,.6)*rng.standard_normal(n))*1000
u=np.log(o.mass_H/.6); hot=11.80+2.8*u-3.3*u*u; inside=(Ttrue<hot)&(Ttrue>hot-.85); a=np.where(inside&(rng.random(n)<.9),np.clip(18*np.exp(.55*rng.standard_normal(n)),1,90),0.); o['ain']=a
k2=o.s2g/o.E2g; out={}; seen=set()
for f in sorted(glob.glob(H+'lc/*.parquet')):
    x=pd.read_parquet(f,columns=['source_id','t','g','eg']); x=x[x.source_id.isin(o.index)&~x.source_id.isin(seen)]
    for i,q in x.groupby('source_id'):
        seen.add(i); q=q.drop_duplicates('t').sort_values('t'); A=o.ain[i]; g=q.g.values.astype(float); t=q.t.values
        if A>0: P=rng.uniform(150,1100,3); w=rng.dirichlet([1,1,1]); g=g+sum(1e-3*A*np.sqrt(2*wi)*np.sinc(40/p)*np.sin(2*np.pi*(t*86400/p+rng.random())) for p,wi in zip(P,w))
        W,E2,D=star(g,q.eg.values.astype(float),t); out[i]=(W,E2,D)
r=pd.DataFrame(out,index=['W','E2','D']).T.reindex(o.index); s2=k2*r.E2; o['a2']=np.sqrt(np.clip((r.W*r.E2-s2)*1e6,0,None)); o['lz2']=np.log(r.W*r.E2/s2)*np.sqrt(r.D/2); z=o[o.ain>12]; q=z.a2/z.ain; print('planted stars',(o.ain>0).sum(),'recovered / planted strength: median %.3f, 16-84%% %.2f-%.2f'%(q.median(),q.quantile(.16),q.quantile(.84)))
TB=np.arange(10000,13201,400)
for am in (10,12,20):
    R=[]
    for a_,b_ in ((.55,.65),(.70,.95)):
        s=o[o.mass_H.between(a_,b_)]; y=(s.a2>=am)&(s.lz2>3); w=v=0
        for t0,t1 in zip(TB[:-1],TB[1:]): c=(s.Tobs>=t0)&(s.Tobs<t1); N=c.sum(); p=(y[c].sum()+.5)/(N+1); w+=400*(y[c].mean()-.01); v+=400**2*p*(1-p)/N
        tru=850*.9*np.mean(np.clip(18*np.exp(.55*np.random.default_rng(0).standard_normal(100000)),1,90)>=am); R.append((w,np.sqrt(v),tru))
    print(f'  limit {am} mmag: width normal {R[0][0]:.0f}+-{R[0][1]:.0f}, high mass {R[1][0]:.0f}+-{R[1][1]:.0f} (planted {R[0][2]:.0f} for both); ratio {R[1][0]/R[0][0]:.2f}+-{R[1][0]/R[0][0]*np.hypot(R[0][1]/R[0][0],R[1][1]/R[1][0]):.2f}')
