import csv,sys,pickle,re,numpy as np,collections
from concurrent.futures import ProcessPoolExecutor as PP
from orb import *
from astropy.time import Time
def one(i):
    o=objs([i])[i]; F=family(o); pickle.dump(F,open(f'fam_{i}.pkl','wb'))
    R=[r for r in csv.DictReader(open('hdu26.csv')) if r['obj']==i]; best={}
    for r in R:
        v=int(re.search(r'_v(\d+)',r['archive_filename']).group(1)); k=(r['dateobs_center'],r['hdu:hdu_idx'])
        r['v']=v
    vm={}
    for r in R: vm[r['dateobs_center']]=max(vm.get(r['dateobs_center'],(0,'')),(r['v'],r['md5sum']))
    R=[r for r in R if vm[r['dateobs_center']][1]==r['md5sum']]
    T=sorted({r['dateobs_center'] for r in R}); mj=Time([t.rstrip('Z') for t in T],scale='utc').mjd; ob=obs_ctio(mj); td=utc2tdb(mj)
    c=np.array([x[1] for x in F]); w=np.exp(-.5*(c-c.min())); w/=w.sum(); sel=[x for x in F if x[1]<c.min()+11.8]
    S=np.array([o.sky(x[0],td,ob)[0] for x in sel]); ra=np.degrees(np.arctan2(S[...,1],S[...,0]))%360; de=np.degrees(np.arcsin(S[...,2]))
    J={t:k for k,t in enumerate(T)}; out=[]
    for r in R:
        k=J[r['dateobs_center']]; m=.0015
        a=(ra[:,k]>float(r['hdu:ra_min'])+m)&(ra[:,k]<float(r['hdu:ra_max'])-m)&(de[:,k]>float(r['hdu:dec_min'])+m)&(de[:,k]<float(r['hdu:dec_max'])-m)
        if a.any(): out.append(dict(obj=i,mjd=mj[k],band=r['ifilter'].split()[0],exp=float(r['exposure']),depth=r['depth'],seeing=r['seeing'],md5=r['md5sum'],hdu=int(r['hdu:hdu_idx']),frac=a.mean(),ra_lo=ra[a,k].min(),ra_hi=ra[a,k].max(),de_lo=de[a,k].min(),de_hi=de[a,k].max(),caldat=r['caldat'],prop=r['proposal']))
    return out
if __name__=='__main__':
    with PP(3) as ex: d=sum(ex.map(one,IDS),[])
    w=csv.DictWriter(open('chips26.csv','w',newline=''),d[0].keys()); w.writeheader(); w.writerows(d)
    for i in IDS:
        q=[x for x in d if x['obj']==i]; print(i,'chips',len(q),'exposures',len({x['mjd'] for x in q}),'nights',len({x['caldat'] for x in q}),dict(collections.Counter(x['band'] for x in q)))
        n=collections.defaultdict(list)
        for x in q: n[x['caldat']].append(x)
        print('  ',' '.join(f"{k[5:]}:{len({x['mjd'] for x in v})}({max((x['ra_hi']-x['ra_lo']) for x in v)*3600:.0f}\"x{max((x['de_hi']-x['de_lo']) for x in v)*3600:.0f}\")" for k,v in sorted(n.items())))
