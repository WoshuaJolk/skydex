import importlib.util,numpy as np,pandas as pd,sys; from concurrent.futures import ProcessPoolExecutor
s=importlib.util.spec_from_file_location('sky','4_sky.py'); sky=importlib.util.module_from_spec(s); s.loader.exec_module(sky)
C={'wide range P=12.0+-1.5':dict(P=12.0,eP=1.5,V=15.0,eV=.4),'Hipparcos 1997 12.59+-1':dict(P=12.59,eP=1.0,V=15.3,eV=.2),'Gaia DR3 14.9':dict(P=14.9,eP=.15,V=15.3,eV=.2),'Hipparcos 2007 10.94':dict(P=10.94,eP=.5,V=15.3,eV=.2)}
def one(k):
    T,b,w,a,rec=sky.run(N=150,seed=5,fix={**sky.FIX,'HIP 57791':C[k]}); r,W=sky.reign(T,w,a); i=list(a.name).index('HIP 57791'); x=rec[rec.name=='HIP 57791'].round(2).values.tolist(); m=(w==i)
    return k,x,'ever title %.2f'%m.any(0).mean(),'typical kyr %.0f'%(np.median(m.sum(0)[m.any(0)])*2 if m.any() else 0),'max chance %.2f'%W[:,i].max(),r[r.end<-3].round(2).values.tolist()
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex:
        for o in ex.map(one,C): print(*o,sep='\n   ',flush=True)
