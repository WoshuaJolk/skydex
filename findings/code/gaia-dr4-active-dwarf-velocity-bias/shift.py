"""Offset test: median(Gaia - APOGEE) of active/young stars minus that of matched inactive stars. usage: shift.py explore|confirm"""
import sys,json,pickle; half=sys.argv[1] if len(sys.argv)>1 else ''; sys.path.insert(0,'code'); import numpy as np, rvtest as V, analyse as A, young as Y
from scipy.spatial import cKDTree; from scipy.stats import spearmanr
def shift(oa,ob,rng,nb=4000,k=5):
    s=np.array([.3,150.]); dist,j=cKDTree(ob[:,4:6]/s).query(oa[:,4:6]/s,k); g=dist[:,-1]<1; d=(oa[:,0]-oa[:,2])[g]; m=(ob[:,0]-ob[:,2])[j[g]]; n=len(d); f=lambda i:np.median(d[i])-np.median(m[i])
    B=[f(rng.integers(0,n,n)) for _ in range(nb)]; return dict(n=n,raw=np.median(d),matched=np.median(m),shift=f(np.arange(n)),se=np.std(B),lo99=np.percentile(B,.5),hi99=np.percentile(B,99.5)),g
if __name__=='__main__':
    act,con=A.load('data/slices'); rng=np.random.default_rng(7); ev=half=='explore'; out={}
    for nm,kw in(('main',{}),('strict',dict(vmax=.3,nmin=3))):
        D=V.apogee(**kw); ra,oa=V.table(act,D,ev); rb,ob=V.table(con,D,ev); ids={r['source_id'] for r,k in zip(act,Y.young(act,con)) if k}; y=np.array([r['source_id'] in ids for r in ra]); ai=np.array([A.fl(r['activityindex']) for r in ra]); t=oa[:,5]
        sel=dict(ACTIVE=y|True,YOUNG=y,ACTIVE_not_young=~y); sel.update({f'act {a}-{b}':(ai>=a)&(ai<b) for a,b in((.05,.06),(.06,.08),(.08,9))}); sel.update({f'Teff {a}-{b}':(t>=a)&(t<b) for a,b in((3000,4000),(4000,4700),(4700,5600))}); sel['errGaia<1.5']=oa[:,1]<1.5
        for k,m in sel.items():
            if m.sum()>=12: r,_=shift(oa[m],ob,rng); out[nm+' '+k]=r; print('%-26s n=%3d raw %+.2f matched %+.2f shift %+.2f +- %.2f (99%%: %+.2f..%+.2f)'%(nm+' '+k,r['n'],r['raw'],r['matched'],r['shift'],r['se'],r['lo99'],r['hi99']))
        r,g=shift(oa,ob,rng); print(nm,'Spearman dRV vs activity',spearmanr(ai,oa[:,0]-oa[:,2])); h=rng.random(len(ob))<.15; r,_=shift(ob[h],ob[~h],rng); out[nm+' null']=r; print(nm,'NULL control-control %+.2f +- %.2f'%(r['shift'],r['se']))
        print(nm,'telescope/field spread: APOGEE rv_teff med',np.median([float(D[r['source_id']]['rv_teff']) for r in ra]),'Gaia Teff med',np.median(t))
    json.dump(out,open(f'data/shift_{half}.json','w'),indent=1,default=float)
