"""Build the small working tables from public DR1, DR9 and programme 1009."""
from pathlib import Path
from fetch import bands, pair, extra, jobs, stem
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
import pyarrow.parquet as pq

RA, DEC = 245.279947, 55.687146
dx=3600*np.cos(np.radians(DEC))
def coords(ra,dec):
    return np.column_stack([(ra-RA)*dx,(dec-DEC)*3600])
target=np.array([[0.,0.],[1.785,1.168],[-.316,1.177]])
tid=39633332836764409
def catalog(job):
    cols='x_psf y_psf ra_psf dec_psf is_extended psf_flux psf_flux_err aper02_flux aper04_flux warning_flags psf_flags image_flags image_flags2'.split()
    p=pq.read_table('cache/'+stem(*job)+'_cat.parquet',columns=cols)
    t=p.to_pandas().dropna(subset=['ra_psf','dec_psf']).reset_index(drop=True)
    utc=p.schema.metadata[b'roman.meta.exposure.start_time'].decode()
    return t,coords(t.ra_psf,t.dec_psf),utc

def tbl():
    d=pd.read_csv('desi.csv')
    d['dist']=np.linalg.norm(coords(d.mean_fiber_ra,d.mean_fiber_dec),axis=1)
    print('DR1 within 8 arcsec',d[d.dist<=8].to_string(index=False))
    d[d.dist<=8].drop(columns='dist').to_csv('fiber.csv',index=False)
    d=d[(d.zwarn==0)&(d.coadd_fiberstatus==0)&(d.spectype.isin(['STAR','QSO']))].sort_values(['deltachi2','targetid'],ascending=[False,True]).reset_index(drop=True)
    d=d.drop_duplicates("targetid").reset_index(drop=True)
    x=coords(d.mean_fiber_ra,d.mean_fiber_dec)
    d=d.drop(index=list(set(j for i,j in cKDTree(x).query_pairs(.6)))).reset_index(drop=True)
    x=coords(d.mean_fiber_ra,d.mean_fiber_dec)
    rows=[]
    ref=[]
    cols='psf_flux aper02_flux aper04_flux psf_flags warning_flags image_flags image_flags2 is_extended'.split()
    for job in jobs(pair+extra):
        b,v,k,e=job
        t,xy,utc=catalog(job)
        good=(t.psf_flux>0)&(t.psf_flags==0)&(t.warning_flags==0)
        if (v,k) in pair:
            row=dict(band=b,visit=v,det=k,exp=e,utc=utc)
            for n,o in zip('ABG',target):
                s=np.linalg.norm(xy-o,axis=1)
                ii=np.flatnonzero(s<.35)
                if n in 'AB': assert len(ii)==1
                elif len(ii)!=1: continue
                i=ii[0]
                row[n+'E'],row[n+'N']=xy[i]
                if n=='G': continue
                for c in cols:
                    row[n+'_'+c]=t[c].values[i]
            rows.append(row)
        if good.sum():
            r,ind=cKDTree(xy[good]).query(x,distance_upper_bound=.6)
            mask=np.isfinite(r)
            h=t[good].iloc[ind[mask]]
            ref.extend(zip(d.targetid.values[mask],[b]*len(h),h.psf_flux.values,r[mask],h.is_extended.values))
    a=pd.DataFrame(rows)
    a.to_csv('pair.csv',index=False,float_format='%.7f')
    t=pd.DataFrame(ref,columns=['targetid','band','flux','dist','extended'])
    g=t.groupby(['targetid','band']).flux
    m=31.4-2.5*np.log10(g.median().unstack().dropna().astype('float64'))
    m['min_n']=g.size().unstack().min(axis=1)
    m['max_dist']=t.groupby('targetid').dist.max()
    m['extended_fraction']=t.groupby('targetid').extended.mean()
    z=d.set_index('targetid')[['mean_fiber_ra','mean_fiber_dec','spectype','subtype','z']].join(m,how='inner').drop(index=tid)
    z.to_csv('controls.csv',float_format='%.7f')
if __name__=='__main__': tbl()
