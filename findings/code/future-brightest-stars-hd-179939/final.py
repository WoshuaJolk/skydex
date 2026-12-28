import importlib.util,numpy as np,pandas as pd; from concurrent.futures import ProcessPoolExecutor
s=importlib.util.spec_from_file_location('sky','4_sky.py'); sky=importlib.util.module_from_spec(s); s.loader.exec_module(sky)
def one(j): T,b,w,a,rec=sky.run(N=200,seed=100+j); return T,b,w,a
def det(n,N=1500):   # closest pass of one star, no ageing
    a=pd.read_csv('all.csv'); p=a[a.name==n].iloc[0].to_dict(); p.update(sky.FIX.get(n,{})); g=np.random.default_rng(5); q=dict(ra0=np.full(N,p['ra0']),de0=np.full(N,p['de0']),**{k:g.normal(p[k],p['e'+k],N) for k in('P','A','D','V')}); f=1 if p['V']<0 else -1
    d=sky.path(q,2500,f); m=p['m']+5*np.log10(d*q['P']/1000); k=d.argmin(0); return n,p['HIP'],p['m'],1000/p['P']*3.26156,*np.percentile(f*k*.002,[50,16,84]),*np.percentile(d.min(0)*3.26156,[50,16,84]),*np.percentile(m.min(0),[50,16,84])
if __name__=='__main__':
    with ProcessPoolExecutor(3) as ex: R=list(ex.map(one,range(3)))
    T=R[0][0]; a=R[0][3]; w=np.concatenate([r[2] for r in R],1); b=np.concatenate([r[1] for r in R],1); r,W=sky.reign(T,w,a); r=r[r.end-r.start>.01].copy(); r['mag']=[np.median(b[(T>=x)&(T<=y)].min(0)) for x,y in zip(r.start,r.end)]; r.round(3).to_csv('timeline.csv',index=False); print(r.round(2).to_string(index=False))
    N=[n for n in a.name if n in set(r.star)|{'HIP 36186','HIP 25240','alf Aql','rho Pup','HIP 85661','Gaia 4202466035590247040','Gaia 2026319223312827520','HIP 20406','Gaia 2933503521200215424'}]
    with ProcessPoolExecutor(3) as ex: D=pd.DataFrame(list(ex.map(det,N)),columns='star hip mag_now ly_now t t_lo t_hi ly ly_lo ly_hi mag mag_lo mag_hi'.split()).sort_values('t')
    D.round(3).to_csv('passes.csv',index=False); print(D.round(2).to_string(index=False))
