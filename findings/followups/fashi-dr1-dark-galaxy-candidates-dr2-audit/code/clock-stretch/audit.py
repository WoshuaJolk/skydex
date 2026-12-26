"""Test whether a common fractional offset predicts two groups of DR1 positions.

python audit.py recomputes the catalogue results using a deposited NED snapshot.
python audit.py --update-ned also compares a fresh set of public NED cone queries.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path
import time
from urllib.parse import urlencode
from urllib.request import urlopen
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from scipy.stats import theilslopes
from astropy.coordinates import SkyCoord

HERE=Path(__file__).resolve().parent
C=299792.458
PARENT=('https://raw.githubusercontent.com/macrogrants/skydex/'
        '35eeee73cf3ae7e484a4dbbc27786f07853210ba/findings/code/'
        'fashi-dr1-dark-galaxy-candidates-dr2-audit/')
INPUTS={
    'dr1.csv':('https://zcp521.github.io/img/Table2-FASHI_extragalactic_HI_source_catalog.csv',
               'e0346a4bedba17630d52f364676417a0fb270777ec3bcf62d57b2efddc6712a6'),
    'dr2.csv':('https://nadc.china-vo.org/res/file_upload/download?id=1538184',
               '9c612acac23776b99630f72330f818ca01b6e76517d0107a7872b056b703db4a'),
    'alfa.csv':('https://egg.astro.cornell.edu/alfalfa/data/a100files/a100.code12.table2.190808.csv',
                'a029d2786d0c41098777f1c2a17d2a4c993d1654a5144618b7998a537d6bdcd6'),
    'fault_twins.csv':(PARENT+'fault_twins.csv',
                   '8211353dd4b83829ca9a4eece35e9e7411504281203f7f0d3ffe12ecf1596818'),
    'monaci_dgc_ids.csv':(PARENT+'monaci_dgc_ids.csv',
                   '0099c7612e6da6b056b562cc461932ad8ab2b461be97f4bea1474a9774841bf6')
}
# Published FASHI detections in Monaci et al. Appendix C, Table C1.
MONACI={'J004948.20-051152.6','J004059.93-051703.0','J003100.83-050931.6',
        'J003131.53-050914.9','J001644.63-051541.2'}

def download(url):
    for k in range(3):
        try:
            with urlopen(url,timeout=180) as h:
                return h.read(60_000_000)
        except (OSError,TimeoutError):
            if k==2: raise
            time.sleep(3+k*4)

def source(cache,name):
    file=cache/name
    url,want=INPUTS[name]
    if file.is_file():
        data=file.read_bytes()
    else:
        print('Downloading',name,flush=True)
        data=download(url)
    if hashlib.sha256(data).hexdigest()!=want:
        raise RuntimeError('Unexpected input version for '+name)
    if not file.is_file():
        cache.mkdir(parents=True,exist_ok=True)
        file.write_bytes(data)
    return file

def tree(ra,dec):
    return cKDTree(SkyCoord(ra,dec,unit='deg').cartesian.xyz.value.T)

def pairs(ra,dec,catalog,limit):
    c=tree(ra,dec)
    m=c.sparse_distance_matrix(catalog,2*np.sin(np.deg2rad(limit/7200)),output_type='coo_matrix')
    a=np.lexsort((m.col,m.row))
    return m.row[a],m.col[a],np.rad2deg(2*np.arcsin(m.data[a]/2))*3600

def nearby(ra,dec,catalog,limit=60.):
    return pairs(ra,dec,tree(catalog.ra,catalog.dec),limit)

def calibrate(twins,d,a):
    x=twins[(~twins.in_dr2)&twins.twin.str.startswith('AGC ')][['ID_FASHI','twin']].copy()
    x['AGCNr']=x.twin.str.slice(4).astype(int)
    x=x.merge(d[['ID_FASHI','Name','ra','dec','cz']],on='ID_FASHI').merge(
           a[['AGCNr','RAdeg_HI','DECdeg_HI','Vhelio']],on='AGCNr')
    x['q']=(x.Vhelio-x.cz)/(C+x.cz)
    y=x.groupby('AGCNr')[['ra','dec','cz','Vhelio','RAdeg_HI','DECdeg_HI','q']].mean()
    assert len(x)==13 and len(y)==12
    q=y.q.median()
    run=(y.ra-330).to_numpy()
    drift=(y.RAdeg_HI-y.ra).to_numpy()
    m,b,ml,mh=theilslopes(drift,run)
    ols=np.polyfit(run,drift,1)
    rng=np.random.default_rng(1629)
    samples=rng.choice(y.q.to_numpy(),size=(30000,len(y)),replace=True)
    boot=np.quantile(np.median(samples,axis=1),[.025,.975])
    stats=dict(north_prior_rows=len(x),distinct_agc=len(y),scale=round(float(q),10),
        spectral_bootstrap=[round(float(s),9) for s in boot],
        ra_slope_ols=round(float(ols[0]),8),ra_intercept_ols_deg=round(float(ols[1]),8),
        ra_slope_theilsen=[round(float(t),8) for t in [ml,m,mh]],
        ra_slope_through_anchor=round(float(run@drift/(run@run)),8))
    return q,x,stats

def samples(d,t,twins,monaci,q):
    i,j,_=pairs(d.ra,d.dec,tree(t.ra,t.dec),180.)
    returned=np.zeros(len(d),dtype=bool)
    returned[i[abs(d.cz.to_numpy()[i]-t.v_opt.to_numpy()[j])<=150]]=True
    z=d[~returned].reset_index(drop=True)
    assert len(z)==1551
    north=z.ra.between(330,360)&z.dec.between(34.3,35.5)
    south=z.ra.between(0,30)&z.dec.between(-5.6,-4.4)
    s=z[north|south].copy().reset_index(drop=True)
    s['strip']=np.where(s.ra>=330,'north','south')
    s['bhosale']=s.ID_FASHI.isin(twins.ID_FASHI[~twins.in_dr2])
    s['monaci_C1']=s.Name.isin(MONACI)
    s['previous']=s.bhosale|s.monaci_C1
    s['monaci_DGC']=s.ID_FASHI.isin(monaci.ID_FASHI)
    s['anchor']=np.where(s.ra>=330,330.,0.)
    s['ra_prediction']=s.ra+q*(s.ra-s.anchor)
    s['cz_prediction']=s.cz+q*(C+s.cz)
    s['east_prediction_arcmin']=(s.ra_prediction-s.ra)*np.cos(np.deg2rad(s.dec))*60
    assert s.monaci_C1.sum()==5 and s.previous.sum()==18
    return s,z[~(north|south)].reset_index(drop=True)

def radio_catalog(a,t):
    dr2=pd.DataFrame(dict(ra=t.ra,dec=t.dec,cz=t.v_opt,ref=t.name,source='DR2',
                   ident=t.fashi_id.astype(str),w=t.W_50,flux=t.S_bf/1000))
    alfa=pd.DataFrame(dict(ra=a.RAdeg_HI,dec=a.DECdeg_HI,cz=a.Vhelio,ref='AGC '+a.AGCNr.astype(str),
                   source='ALFALFA',ident=a.AGCNr.astype(str),w=a.W50,flux=a.HIflux))
    return pd.concat([dr2,alfa],ignore_index=True)

def ned_query(s):
    # A larger 0.03 degree cone retains nearby alternatives. No restriction to
    # the predicted velocity here, just the full local redshift range.
    base='https://ned.ipac.caltech.edu/tap/sync?'
    prefix=("SELECT prefname,ra,dec,prefphytype,z,zunc,z_bibcode,zflag FROM objdir "
            "WHERE z IS NOT NULL AND z BETWEEN 0.001 AND 0.12 AND ")
    for j in range(0,len(s),4):
        group=s.iloc[j:j+4]
        cones=[f"CONTAINS(POINT('J2000',ra,dec),CIRCLE('J2000',{r.ra_prediction:.6f},{r.dec:.6f},0.030))=1"
               for r in group.itertuples()]
        query=prefix+'('+' OR '.join(cones)+')'
        yield base+urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=query))

def snapshot(pieces):
    x=pd.concat(pieces).drop_duplicates().sort_values(['ra','dec','prefname'])
    return x.reset_index(drop=True).to_csv(index=False,float_format='%.10f')

def update(s):
    pieces=[]
    for url in ned_query(s):
        pieces.append(pd.read_csv(io.BytesIO(download(url))))
        time.sleep(2)
    if snapshot(pieces)!=(HERE/'ned.csv').read_text(encoding='utf8'):
        raise RuntimeError('NED changed. Review live results and use the dated snapshot for exact comparison.')
    print('Live NED snapshot agrees')

def ned_catalog():
    z=pd.read_csv(HERE/'ned.csv')
    z=z[(z.prefphytype=='G')&z.zflag.str.startswith('S')].reset_index(drop=True)
    return pd.DataFrame(dict(ra=z.ra,dec=z.dec,cz=z.z*C,ref=z.prefname,source='NED',
                      ident=z.z_bibcode,w=np.nan,flux=np.nan))

def matches(s,tab):
    i,j,r=nearby(s.ra_prediction,s.dec,tab,107.9)
    x=s.iloc[i].reset_index(drop=True)
    y=tab.iloc[j].reset_index(drop=True)
    result=pd.DataFrame(dict(idx=i,dr1=x.ID_FASHI,name=x.Name,previous=x.previous,strip=x.strip,
        ra_old=x.ra,dec_old=x.dec,cz_old=x.cz,dr1_w=x.W_50,dr1_fit_jy=x.S_bf/1000,
        predicted_ra=x.ra_prediction,predicted_cz=x.cz_prediction,source=y.source,
        reference=y.ref,refid=y.ident,ref_ra=y.ra,ref_dec=y.dec,ref_cz=y.cz,ref_w=y.w,
        ref_flux_jy=y.flux,sep_arcsec=r,dv_kms=y.cz-x.cz_prediction,
        east_arcmin=(y.ra-x.ra)*np.cos(np.deg2rad(x.dec))*60,
        north_arcmin=(y.dec-x.dec)*60,predicted_east_arcmin=x.east_prediction_arcmin))
    result['passes']=(r<=60)&(abs(result.dv_kms)<=100)
    return result

def preferred(tab):
    # Retain a single reference only for compact summaries and the plot.
    # Every accepted pair remains in alternatives.csv.
    return (tab[tab.passes].assign(is_ned=tab.source=='NED').sort_values(
        ['dr1','is_ned','sep_arcsec','source']).drop_duplicates('dr1').drop(columns='is_ned'))

def tally(tab,r=60,v=100):
    ok=tab[(tab.sep_arcsec<=r)&(abs(tab.dv_kms)<=v)]
    return dict(total=ok.dr1.nunique(),radio=ok.dr1[ok.source!='NED'].nunique(),
                ned=ok.dr1[ok.source=='NED'].nunique())

def control(s,elsewhere,radio,allpairs,q):
    new=s[~s.previous].reset_index(drop=True)
    tab=allpairs[~allpairs.previous]
    stats={}
    for r,v in [(30,100),(45,100),(60,50),(60,25),(60,100),(90,100)]:
        stats[f'{r}arcsec_{v}kms']=tally(tab,r,v)
    # Positions are unchanged here, so the NED snapshot covers every trial.
    # Shuffle whole predicted velocities within strip. Targets with multiple
    # references count at most once in each trial.
    rng=np.random.default_rng(3011)
    count=20000
    values=new.cz_prediction.to_numpy()
    lookup=pd.Index(new.ID_FASHI).get_indexer(tab.dr1)
    assert lookup.min()>=0
    scrambled=np.empty((count,len(new)),dtype=float)
    for name in ['north','south']:
        ids=np.flatnonzero(new.strip==name)
        template=np.tile(values[ids],(count,1))
        scrambled[:,ids]=rng.permuted(template,axis=1)
    def measure(x):
        radio=np.zeros(x.shape,dtype=bool)
        combined=np.zeros(x.shape,dtype=bool)
        for k,row in zip(lookup,tab.itertuples()):
            if row.sep_arcsec>60: continue
            ok=np.abs(row.ref_cz-x[:,k])<=100
            combined[:,k]|=ok
            if row.source!='NED': radio[:,k]|=ok
        return np.column_stack([radio.sum(1),combined.sum(1)])
    def brief(x):
        return {label:dict(max=int(n.max()),mean=round(float(n.mean()),5),
                 at_least_observed=int((n>=observed).sum()),n_trials=len(n))
                for label,n,observed in zip(['radio','total'],x.T,measure(values[None,:])[0])}
    stats['shuffle_within_strip']=brief(measure(scrambled))
    legal=np.zeros((len(new),len(new)),bool)
    for k,row in zip(lookup,tab.itertuples()):
        if row.sep_arcsec<=60:
            legal[k,:]|=(np.abs(values-row.ref_cz)<=100)&(new.strip.to_numpy()==new.strip[k])
    stats['within_strip_off_diagonal']=int(legal.sum()-np.trace(legal))
    stats['eligible_diagonal_per_strip']={name:int(np.diag(legal)[new.strip.to_numpy()==name].sum())
                                         for name in ['north','south']}
    offsets=np.r_[-np.arange(1,16),np.arange(1,16)]*200.
    stats['velocity_offsets']=brief(measure(values[None,:]+offsets[:,None]))
    stats['fixed_2000kms']=measure(new.cz.to_numpy()[None,:]+2000.)[0].tolist()
    # Alternative sky positions require complete coverage. Limit these to
    # DR2 and ALFALFA, excluding NED.
    rt=tree(radio.ra,radio.dec)
    def search(x,ra):
        i,j,_=pairs(ra,x.dec,rt,60)
        z=x.cz.to_numpy()
        ok=np.abs(radio.cz.to_numpy()[j]-(z[i]+q*(C+z[i])))<=100
        return int(len(np.unique(i[ok])))
    stats['outside_strips']=dict(lost=len(elsewhere),radio=search(
        elsewhere,elsewhere.ra+q*(elsewhere.ra%30)))
    stats['reverse_ra_radio']=search(new,new.ra-q*(new.ra-new.anchor))
    stats['no_ra_change_radio']=search(new,new.ra)
    stats['fixed_east_offsets_radio']={f'{m/4:.2f}': search(
        new,new.ra+(m/4)/(60*np.cos(np.deg2rad(new.dec)))) for m in range(41)}
    return stats

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,default=Path('clock-inputs'))
    parser.add_argument('--write',action='store_true',help='Replace derived outputs only')
    parser.add_argument('--update-ned',action='store_true',help='Compare live NED with the supplied snapshot')
    args=parser.parse_args()
    def load(name,**kw):
        return pd.read_csv(source(args.cache,name),**kw)
    d=load('dr1.csv',skiprows=[1])
    t=load('dr2.csv')
    a=load('alfa.csv')
    twins=load('fault_twins.csv')
    monaci=load('monaci_dgc_ids.csv')
    q,x,report=calibrate(twins,d,a)
    s,other=samples(d,t,twins,monaci,q)
    if args.update_ned: update(s)
    radio=radio_catalog(a,t)
    ned=ned_catalog()
    allpairs=pd.concat([matches(s,radio),matches(s,ned)],ignore_index=True)
    keep=preferred(allpairs)
    targets=keep[~keep.previous]
    report['targets']=dict(all=len(s),old=int(s.previous.sum()),monaci_DGC=int(s.monaci_DGC.sum()),
              new_north=int(((~s.previous)&(s.strip=='north')).sum()),
              new_south=int(((~s.previous)&(s.strip=='south')).sum()))
    report['controls']=control(s,other,radio,allpairs,q)
    report['east_over_6_arcmin']=int((targets.east_arcmin>6).sum())
    report['median_abs_dv']=round(float(targets.dv_kms.abs().median()),3)
    report['median_abs_dv_2000']=round(float((targets.ref_cz-targets.cz_old-2000).abs().median()),3)
    print(json.dumps(report,sort_keys=True,indent=2))
    columns=['ID_FASHI','Name','ra','dec','cz','W_50','S_bf','SNR','strip','bhosale','monaci_C1',
             'previous','monaci_DGC','anchor','ra_prediction','cz_prediction','east_prediction_arcmin']
    outputs={'calibration.csv':x,'predictions.csv':s[columns],'alternatives.csv':allpairs,
             'links.csv':targets,'results.json':report}
    for name,data in outputs.items():
        txt=(data.to_csv(index=False,float_format='%.7f') if isinstance(data,pd.DataFrame)
             else json.dumps(data,sort_keys=True,indent=2,allow_nan=False)+'\n')
        p=HERE/name
        if args.write: p.write_text(txt,encoding='utf8')
        elif p.read_text(encoding='utf8')!=txt: raise RuntimeError('Different result for '+name)
        else: print('Reproduced',name)

if __name__=='__main__':
    main()
