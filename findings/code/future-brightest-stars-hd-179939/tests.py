import importlib.util,sys,numpy as np,pandas as pd; from concurrent.futures import ProcessPoolExecutor
s=importlib.util.spec_from_file_location('sky','4_sky.py'); sky=importlib.util.module_from_spec(s); s.loader.exec_module(sky)
TT={'standard':{}, 'no ageing':dict(evo=False),'Galaxy model B':dict(model='B'),'fainter limit 1.5':dict(lim=1.5),'another seed':dict(seed=9),'Vega at -20.6 km/s':dict(fix={**sky.FIX,'alf Lyr':dict(V=-20.6,eV=.2)})}
def one(k):
    T,b,w,a,rec=sky.run(N=120,**TT[k]); r,W=sky.reign(T,w,a); tot=pd.Series((W*.002).sum(0),a.name); g=[f'{x.star.strip()} {x.start:.2f}..{x.end:.2f} ({x.max_chance:.2f})' for x in r.itertuples() if x.end-x.start>.02]; med=np.median(b,1); return k,g,(tot*1000).round(0).sort_values(ascending=False).head(12).to_dict(),f'faintest typical champion {med.max():.2f}'
if __name__=='__main__':
    with ProcessPoolExecutor(3) as ex:
        for k,g,t,m in ex.map(one,TT): print('##',k,m,'\n  ',' | '.join(g),'\n  ',t,flush=True)
