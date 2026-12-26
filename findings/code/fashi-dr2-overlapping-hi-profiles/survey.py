"""Find overlapping broad-plus-two velocity windows in FASHI DR2.

Run python survey.py to fetch public catalogues and verify summaries.
Run python profiles.py to repeat the Arecibo channel test.
"""
import argparse
from pathlib import Path
import hashlib
import json
import time
import urllib.request
import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
DOWNLOAD = 'https://nadc.china-vo.org/res/file_upload/download?id='
INPUTS = {
    'dr1.csv':('https://zcp521.github.io/img/Table2-FASHI_extragalactic_HI_source_catalog.csv',
               'e0346a4bedba17630d52f364676417a0fb270777ec3bcf62d57b2efddc6712a6'),
    'dr2.csv':(DOWNLOAD+'1538184','9c612acac23776b99630f72330f818ca01b6e76517d0107a7872b056b703db4a'),
    'cross.csv':(DOWNLOAD+'1538185','eab413cf007256c94450393987dc15dd7f471a1aefec569e96817e2ecaa8d61f'),
    'alfa.csv':('https://egg.astro.cornell.edu/alfalfa/data/a100files/a100.code12.table2.190808.csv',
                'a029d2786d0c41098777f1c2a17d2a4c993d1654a5144618b7998a537d6bdcd6'),
}
C=299792.458

def read(url):
    for k in range(3):
        try:
            with urllib.request.urlopen(url,timeout=180) as response:
                return response.read(60_000_000)
        except (OSError,TimeoutError):
            if k==2:
                raise
            time.sleep(2+3*k)

def source(cache,name):
    url,want=INPUTS[name]
    path=cache/name
    if path.is_file():
        data=path.read_bytes()
    else:
        print('Downloading',name,flush=True)
        data=read(url)
    if hashlib.sha256(data).hexdigest()!=want:
        raise RuntimeError('Different input version for '+name)
    if not path.is_file():
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_bytes(data)
    return path

def options(doc):
    parser=argparse.ArgumentParser(description=doc)
    parser.add_argument('--cache',type=Path,default=Path('fashi-profile-inputs'))
    parser.add_argument('--write',action='store_true',help='Replace the derived tables beside the script')
    return parser

def compare(args,tables):
    for name,entry in tables.items():
        data=(entry.to_csv(index=False,float_format='%.6f') if isinstance(entry,pd.DataFrame)
              else json.dumps(entry,sort_keys=True,allow_nan=False,indent=2)+'\n')
        path=HERE/name
        if args.write:
            path.write_text(data,encoding='utf8')
        elif path.read_text(encoding='utf8')!=data:
            raise RuntimeError(f'Output changed: {name}. Check input and package versions.')
        else:
            print('Reproduced',name)

def coord(table,x='ra',y='dec'):
    return SkyCoord(table[x],table[y],unit='deg')

def pairs(first,second,radius):
    a=cKDTree(first.cartesian.xyz.value.T)
    b=cKDTree(second.cartesian.xyz.value.T)
    m=a.sparse_distance_matrix(b,2*np.sin(np.deg2rad(radius/7200)),output_type='coo_matrix')
    out=pd.DataFrame(dict(i=m.row,j=m.col,sep=np.rad2deg(2*np.arcsin(m.data/2))*3600))
    return out.sort_values(['i','j']).reset_index(drop=True)

def fast_triplets(f,sky,friends):
    # Generate all close rows on either side of a broad central line.
    v,w=f.v_opt.to_numpy(),f.W_50.to_numpy()
    i,j=friends.i.to_numpy(),friends.j.to_numpy()
    keep=(i!=j)&(w[i]>=100)&(abs(v[j]-v[i])<=1.1*w[i])
    q=friends.assign(dv=v[j]-v[i])[keep]
    p=q[q.dv<0].merge(q[q.dv>0],on='i',suffixes=('_l','_h')).sort_values(
        ['i','j_l','j_h']).reset_index(drop=True)
    i,j,k=[p[b].to_numpy() for b in ('i','j_l','j_h')]
    b,l,h=[f.iloc[ids].reset_index(drop=True) for ids in (i,j,k)]
    width=b.v_rad_max-b.v_rad_min
    # Coverage is the envelope from the low component's start to the high
    # component's end within the broad interval. Gap width is tested separately.
    cover=(np.minimum(h.v_rad_max,b.v_rad_max)-np.maximum(l.v_rad_min,b.v_rad_min))/width
    gap=h.v_rad_min-l.v_rad_max
    def intersect(lo,hi):
        return np.maximum(0,np.minimum(hi,b.v_rad_max)-np.maximum(lo,b.v_rad_min))
    union=intersect(l.v_rad_min,l.v_rad_max)+intersect(h.v_rad_min,h.v_rad_max)
    union-=intersect(np.maximum(l.v_rad_min,h.v_rad_min),np.minimum(l.v_rad_max,h.v_rad_max))
    z=pd.DataFrame(dict(
        mid=b.fashi_id,low=l.fashi_id,high=h.fashi_id,name=b.name,ra=b.ra,dec=b.dec,
        vel=b.v_opt,vl=l.v_opt,vh=h.v_opt,w=b.W_50,wl=l.W_50,wh=h.W_50,sn=b.snr,
        r_l=p.sep_l,r_h=p.sep_h,r_lh=sky[j].separation(sky[k]).arcsec,
        min_delta=np.minimum(-p.dv_l,p.dv_h),max_delta=np.maximum(-p.dv_l,p.dv_h)/w[i],
        split=(v[k]-v[j])/w[i],max_width=np.maximum(w[j],w[k])/w[i],
        gap=gap,coverage=cover,union_coverage=union/width,
        positive=(b.S_bf>0)&(b.S_sum>0)&(l.S_bf>0)&(l.S_sum>0)&(h.S_bf>0)&(h.S_sum>0),
        fit_broad=b.S_bf,fit_parts=l.S_bf+h.S_bf,direct_broad=b.S_sum,direct_parts=l.S_sum+h.S_sum,
        ratio_fit=(l.S_bf+h.S_bf)/b.S_bf,ratio_direct=(l.S_sum+h.S_sum)/b.S_sum))
    z['extent']=z[['r_l','r_h','r_lh']].max(axis=1)
    z['core']=(z.w>=150)&(z.sn>=8)&(z.min_delta>50)&(z.max_delta<=.65)&(
        z.split.between(.4,1.1))&(z.max_width<.70)&z.positive
    z['close']=z.extent<=90
    z['windows']=(abs(z.gap)<=30)&(z.coverage>=.7)
    z['primary']=z.core&z.close&z.windows
    return z

def summarize(q):
    def stats(x):
        return [round(float(y),4) for y in [x.min(),x.median(),x.max()]] if len(x) else []
    return dict(triplets=len(q),distinct_broad=int(q.mid.nunique()),
                fit_range=stats(q.ratio_fit),direct_range=stats(q.ratio_direct),
                fit_within_20pct=int(q.ratio_fit.between(.8,1.2).sum()))

def measures(z):
    selected=z[z.primary]
    result={'primary':summarize(selected),'all_generated':len(z)}
    result['sensitivity']={}
    for radius,window,cov in [(60,30,.7),(120,30,.7),(90,15,.7),(90,50,.7),
                               (90,30,.6),(90,30,.8),(90,30,.9),(180,30,.7)]:
        keep=z.core&(z.extent<=radius)&(abs(z.gap)<=window)&(z.coverage>=cov)
        result['sensitivity'][f'{radius}arcsec_{window}kms_{cov}']=summarize(z[keep])
    result['sensitivity']['union_70']=summarize(selected[selected.union_coverage>=.7])
    result['sensitivity']['exclude_previously_reported_and_pilot']=summarize(
        selected[~selected.mid.isin([20260124272,20260017372,20260151756])])
    for close in (False,True):
        for win in (False,True):
            q=z[z.core&(z.close==close)&(z.windows==win)]
            result[f'close_{close}_windows_{win}']=summarize(q)
    return result

def load(cache):
    a=pd.read_csv(source(cache,'alfa.csv'))
    f=pd.read_csv(source(cache,'dr2.csv'))
    dr1=pd.read_csv(source(cache,'dr1.csv'),skiprows=[1])
    x=pd.read_csv(source(cache,'cross.csv'))
    assert len(f)==156411 and len(x)==28352
    assert f.fashi_id.is_unique and a.AGCNr.is_unique
    return a,f,dr1,x

def member_rows(g,f,a,x):
    groups=[]
    for tag in ('mid','low','high'):
        q=f.set_index('fashi_id').loc[g[tag]].reset_index()
        q=q.rename(columns={tag:'fashi_id'})
        q['broad_id']=g.mid.to_numpy()
        q['role']=tag
        groups.append(q)
    z=pd.concat(groups,ignore_index=True)
    assert z.fashi_id.is_unique
    # The manuscript labels each endpoint in the radio convention. Convert to
    # the optical definition in the ALFALFA VHELIO column.
    for tag in ('min','max'):
        v=z['v_rad_'+tag]
        z['opt_'+tag]=v/(1-v/C)
    assigned=x[x.FASHI_ID.isin(z.fashi_id)]
    assert assigned.FASHI_ID.is_unique
    z['table3_agc']=z.fashi_id.map(assigned.set_index('FASHI_ID').AGCNr).astype('Int64')
    z['table3_flux_jy']=z.table3_agc.map(a.set_index('AGCNr').HIflux)
    cols=['broad_id','role','fashi_id','name','ra','dec','radec_err','v_opt','v_opt_err','W_50',
          'W_50_err','freq','snr','ell_maj','ell_min','ell_pa','v_rad_min','v_rad_max',
          'opt_min','opt_max','S_bf','S_sum','table3_agc','table3_flux_jy']
    return z[cols].sort_values(['broad_id','v_opt']).reset_index(drop=True)

def neighbours(g,survey,objects,velocity,identifier,cols):
    m=pairs(coord(g),survey,270)
    i,j=m.i.to_numpy(),m.j.to_numpy()
    dv=objects[velocity].to_numpy()[j]-g.vel.to_numpy()[i]
    q=objects.iloc[j][cols].reset_index(drop=True)
    q['broad_id']=g.mid.to_numpy()[i]
    q['sep_arcsec']=m.sep
    q['dv_kms']=dv
    return q[abs(dv)<=500].sort_values(['broad_id',identifier]).reset_index(drop=True)

def compare_agc(g,rows,near):
    # Table 3 can link just the broad row, just the pair, or broad+one side.
    # Prefer a broad link, otherwise sum the two separate component links.
    out=[]
    for t in g.itertuples():
        obs=rows[rows.broad_id==t.mid]
        broad=obs[obs.role=='mid'].iloc[0]
        sides=obs[(obs.role!='mid')&obs.table3_agc.notna()]
        if pd.notna(broad.table3_agc):
            ref='broad' if not len(sides) else 'mixed'
            target=broad.table3_flux_jy
        elif len(sides)==2:
            ref='both sides'
            target=sides.table3_flux_jy.sum()
        else:
            continue
        nearby=near[near.broad_id==t.mid]
        out.append(dict(broad_id=t.mid,reference=ref,agc_neighbors=len(nearby),agc_flux=target,
            broad_over_agc=t.fit_broad/1000/target,parts_over_agc=t.fit_parts/1000/target,
            total_over_agc=(t.fit_broad+t.fit_parts)/1000/target,
            direct_total_over_agc=(t.direct_broad+t.direct_parts)/1000/target,
            sum_all_agc=nearby.HIflux.sum(),fit_total_over_all_agc=(
                t.fit_broad+t.fit_parts)/1000/nearby.HIflux.sum()))
    return pd.DataFrame(out)

def crowded(first,other,velocity,limit):
    pair=pairs(first,other,limit)
    a,b=pair.i.to_numpy(),pair.j.to_numpy()
    return np.unique(a[(a!=b)&(np.abs(velocity[b]-velocity[a])<=500)])

def comparison(f,a,x,g,refs):
    # Context only. Select isolated, one-to-one catalogue links. Avoid
    # matching on measured FAST flux or any ALFALFA observables.
    idx=x[~x.AGCNr.duplicated(False)&~x.FASHI_ID.duplicated(False)]
    fsky=coord(f)
    asky=coord(a,'RAdeg_HI','DECdeg_HI')
    i=pd.Index(f.fashi_id).get_indexer(idx.FASHI_ID)
    j=pd.Index(a.AGCNr).get_indexer(idx.AGCNr)
    assert i.min()>=0 and j.min()>=0
    b=f.iloc[i].reset_index(drop=True)
    y=a.iloc[j].reset_index(drop=True)
    sep=fsky[i].separation(asky[j]).arcsec
    allowed=(b.W_50>=150)&(b.snr>=8)&(b.S_bf>0)&(b.S_sum>0)&(y.HIcode==1)&(
        y.HIflux>0)&(abs(b.v_opt-y.Vhelio)<=100)&(sep<=120)&(sep>.2)
    allowed &= ~np.isin(i,crowded(fsky,fsky,f.v_opt.to_numpy(),180))
    allowed &= ~np.isin(j,crowded(asky,asky,a.Vhelio.to_numpy(),270))
    pool=b[allowed].reset_index(drop=True)
    alf=y[allowed].reset_index(drop=True)
    assert not pool.fashi_id.isin(g.mid).any()
    def design(q):
        return np.column_stack([q.v_opt,np.log(q.W_50),np.log(q.ell_maj),np.log(q.rms)])
    features=design(pool)
    tree=cKDTree(features/features.std(axis=0))
    sample=f.set_index('fashi_id').loc[refs.broad_id]
    d,ix=tree.query(design(sample)/features.std(axis=0),k=30)
    all_ids=np.repeat(refs.broad_id.to_numpy(),30)
    t=pool.iloc[ix.ravel()].reset_index(drop=True)
    a2=alf.iloc[ix.ravel()].reset_index(drop=True)
    result=pd.DataFrame(dict(broad_id=all_ids,fashi=t.fashi_id,agc=a2.AGCNr,distance=d.ravel(),
        flux_fast=t.S_bf/1000,flux_agc=a2.HIflux,ratio=t.S_bf/1000/a2.HIflux))
    return result,dict(pool=len(pool),unique=int(result.fashi.nunique()),
        percentiles=[round(float(x),4) for x in np.percentile(result.ratio,[5,25,50,75,95])],
        above_1p7=int((result.ratio>=1.7).sum()))

def main():
    args=options(__doc__).parse_args()
    a,f,dr1,x=load(args.cache)
    sky=coord(f)
    z=fast_triplets(f,sky,pairs(sky,sky,180))
    g=z[z.primary].sort_values('mid').reset_index(drop=True)
    rows=member_rows(g,f,a,x)
    stats=measures(z)
    near=neighbours(g,coord(a,'RAdeg_HI','DECdeg_HI'),a,'Vhelio','AGCNr',
                   ['AGCNr','Name','RAdeg_HI','DECdeg_HI','RAdeg_OC','DECdeg_OC',
                    'Vhelio','W50','HIflux','sigflux','HIcode'])
    peers=neighbours(g,sky,f,'v_opt','fashi_id',['fashi_id','name','ra','dec','v_opt','W_50','S_bf','S_sum'])
    dr1_matches=neighbours(g,coord(dr1),dr1,'cz','ID_FASHI',
                          ['ID_FASHI','Name','ra','dec','cz','W_50','S_bf','S_sum'])
    ref=compare_agc(g,rows,near)
    ref['sum_all_fast']=ref.broad_id.map(peers.groupby('broad_id').S_bf.sum())/1000
    ref['all_summed_over_all_agc']=ref.broad_id.map(peers.groupby('broad_id').S_sum.sum())/1000/ref.sum_all_agc
    ref['all_fast_over_all_agc']=ref.sum_all_fast/ref.sum_all_agc
    _,sep,_=coord(g).match_to_catalog_sky(coord(a,'RAdeg_HI','DECdeg_HI'))
    g['nearest_agc_deg']=sep.deg
    stats['farther_than_3deg_from_AGC']=summarize(g[g.nearest_agc_deg>3])
    controls,stats['comparison']=comparison(f,a,x,g,ref)
    print(json.dumps(stats['primary']),stats['comparison'])
    print(ref.round(3).to_string(index=False))
    compare(args,{'triplets.csv':g,'members.csv':rows,'parent_pool.csv':z,
                  'alfalfa.csv':near,'fast_near.csv':peers,'dr1_near.csv':dr1_matches,'comparisons.csv':ref,
                  'controls.csv':controls,'results.json':stats})

if __name__=='__main__':
    main()
