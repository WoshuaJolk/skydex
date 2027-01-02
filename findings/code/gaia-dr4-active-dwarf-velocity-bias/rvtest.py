"""Part B. usage: rvtest.py explore|confirm"""
import sys,csv,glob,pickle,json; half=sys.argv[1] if len(sys.argv)>1 else ''; sys.argv=sys.argv[:1]; sys.path.insert(0,'code'); import numpy as np, analyse as A, young as Y
from scipy.spatial import cKDTree
fl=A.fl
def apogee(vmax=1.,nmin=2):
    D={}
    for p in sorted(glob.glob('data/apogee_?.csv')):
        for r in csv.DictReader(l for l in open(p) if l[0]!='#'):
            if int(r['nvisits'])<nmin or float(r['vscatter'])>vmax or float(r['snr'])<20 or int(r['starflag'])&0b11001 or abs(float(r['vhelio_avg']))>1000: continue
            if r['gid'] not in D or float(r['snr'])>float(D[r['gid']]['snr']): D[r['gid']]=r
    return D
def table(R,D,even):
    R=[r for r in R if r['source_id'] in D and ((int(r['source_id'])>>35)%2==0)==even]
    o=np.array([[fl(r['radial_velocity']),fl(r['radial_velocity_error']),float(D[r['source_id']]['vhelio_avg']),float(D[r['source_id']]['verr']),fl(r['phot_g_mean_mag']),fl(r['teff']),fl(r['ruwe'])] for r in R]).reshape(-1,7); return R,o
mad=lambda z:1.4826*np.median(np.abs(z-np.median(z)))
def zed(o,c): d=o[:,0]-o[:,2]-c; return d,d/np.sqrt(o[:,1]**2+o[:,3]**2+.01)
def compare(oa,ob,c,rng,nb=2000,k=5):
    da,za=zed(oa,c); db,zb=zed(ob,c); s=np.array([.3,150.]); dist,j=cKDTree(ob[:,4:6]/s).query(oa[:,4:6]/s,k); g=dist[:,-1]<1; za,da,j=za[g],da[g],j[g]; oa=oa[g]; n=len(za)
    out=lambda d,z:(np.abs(z)>5)&(np.abs(d)>10); f=lambda i:(mad(za[i])/mad(zb[j[i]].ravel()),out(da,za)[i].mean()-out(db,zb)[j[i]].mean())
    B=np.array([f(rng.integers(0,n,n)) for _ in range(nb)]); return dict(n=n,inflation=mad(za),inflation_matched=mad(zb[j].ravel()),ratio=f(np.arange(n))[0],ratio_99lo=np.percentile(B[:,0],1),ratio_99hi=np.percentile(B[:,0],99),rms68_kms=mad(da),rms68_matched=mad(db[j].ravel()),median_err=np.median(oa[:,1]),median_err_matched=np.median(ob[j,1]),outlier=out(da,za).mean(),outlier_matched=out(db,zb)[j].mean(),outdiff_99lo=np.percentile(B[:,1],1),median_shift=np.median(da))
if __name__=='__main__':
    act,con=A.load('data/slices'); y=Y.young(act,con); yo=[r for r,k in zip(act,y) if k]; ev=half=='explore'; rng=np.random.default_rng(5); res={}
    for nm,kw,ru in(('main',{},9),('strict_binary_cut',dict(vmax=.3,nmin=3),1.1)):
        D=apogee(**kw); T={k:table(R,D,ev) for k,R in(('ACTIVE',act),('YOUNG',yo),('CONTROL',con))}; T={k:[r for r in v[0] if fl(r['ruwe'])<ru] and v[1][v[1][:,6]<ru] for k,v in T.items()}
        b=T['CONTROL']; c=np.median(b[:,0]-b[:,2]); res[nm]=dict(zero=c,ACTIVE=compare(T['ACTIVE'],b,c,rng),YOUNG=compare(T['YOUNG'],b,c,rng)); h=rng.random(len(b))<.15; res[nm]['null_control_vs_control']=compare(b[h],b[~h],c,rng)
    print(json.dumps(res,indent=1,default=lambda v:round(float(v),3))); json.dump(res,open(f'data/rv_{half}.json','w'),indent=1,default=float)
