# neighbour-corrected measurements for the two draft pages: name,o,p,ra,dec
import sys,numpy as np,pandas as pd,pyarrow.parquet as pq,json
def q(a,R=5/60):
    n,o,p,r,d=a.split(','); r,d=float(r),float(d); f=pq.ParquetFile('part_%s_%s.parquet'%(o,p)); cd=np.cos(np.radians(d)); X=[]
    for g in range(f.metadata.num_row_groups):
        t=f.read_row_group(g,columns=['objra','objdec']); ra,de=t['objra'].to_numpy(),t['objdec'].to_numpy(); k=np.where(np.hypot((ra-r)*cd,de-d)<R)[0]
        if not len(k): continue
        for x in f.read_row_group(g,columns=['objectid','filterid','fieldid','objra','objdec','lightcurve.hmjd','lightcurve.mag','lightcurve.magerr','lightcurve.catflags'] if 0 else ['objectid','filterid','fieldid','objra','objdec','lightcurve']).take(k).to_pylist():
            l=x['lightcurve']; l={c:np.array([y[c] for y in l]) for c in('hmjd','mag','magerr','catflags')} if isinstance(l,list) else {c:np.array(l[c]) for c in('hmjd','mag','magerr','catflags')}
            j=l['catflags']==0
            if j.sum()>40: X.append((x['objectid'],x['filterid'],x['fieldid'],np.hypot((x['objra']-r)*cd,x['objdec']-d)*3600,l['hmjd'][j],l['mag'][j],l['magerr'][j]))
    out=[]
    for x in X:
        if x[3]>1.8: continue
        m0=np.median(x[5]); C=[y for y in X if y[1]==x[1] and y[2]==x[2] and y[3]>4 and abs(np.median(y[5])-m0)<1.5]
        Z={}
        for y in C:
            v=y[5]-np.median(y[5])
            for h,vv in zip(np.round(y[4],3),v): Z.setdefault(h,[]).append(vv)
        for h,m,e in zip(x[4],x[5],x[6]):
            z=Z.get(round(float(h),3),[])
            if len(z)>=5: out.append((n,'gri'[x[1]-1],x[2],h,m,e,np.median(z),len(z),m-np.median(z)))
    return pd.DataFrame(out,columns='star band field mjd mag err zero nstar corr'.split())
if __name__=='__main__':
    for a in sys.argv[1:]:
        D=q(a); D.to_csv('ztf_nights_%s.csv'%a.split(',')[0],index=False,float_format='%.4f'); print(a,D.groupby(['band','field']).agg(n=('mjd','size'),med=('corr','median'),ns=('nstar','median')).round(3).to_string())
        D['q']=2018+((D.mjd-58119)/365.25*6).round()/6; print(D.groupby(['q','band'])['corr'].agg(['median','sem','size']).round(3).unstack().to_string())
