"""Offline audit from the submitted row-level tables. No network or file writes."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parent
def read(name):
    return pd.read_csv(ROOT/(name+'.csv'),dtype={'specObjID':str})
def dv(z,r):
    return 299792.458*(z-r)/(1+r)
def sep(a,b,r,d):
    t=np.pi/180
    v=np.sin(t*(d-b)/2)**2+np.cos(t*b)*np.cos(t*d)*np.sin(t*(r-a)/2)**2
    return np.arcsin(np.sqrt(v))*7200/t
def report(label,x):
    print(f'{label:38s} {x.flag.sum():4d} / {len(x):4d}  {100*x.flag.mean():5.1f}%')
def controls(k,n,blocks):
    # Reassign radio frequencies while retaining the measured DESI fields.
    k=k.sort_values(['freq','ID_FASHI']).reset_index(drop=True)
    idx=pd.Index(k.ID_FASHI).get_indexer(n.ID_FASHI)
    assert idx.min()>=0
    z=n.z.to_numpy()
    v=1420.405752/k.freq.to_numpy()-1
    rng=np.random.default_rng(20261229)
    groups=np.array_split(np.arange(len(k)),blocks)
    counts=[]
    for trial in range(1000):
        # Random cycles exclude fixed points.
        shuffled=np.empty_like(v)
        for group in groups:
            order=rng.permutation(group)
            shuffled[order]=v[np.roll(order,1)]
        ok=np.abs(dv(z,shuffled[idx]))<=100
        counts.append(len(np.unique(idx[ok])))
    return round(float(np.mean(counts)),2),np.percentile(counts,[2.5,97.5]).tolist(),max(counts)

def offsets(x):
    edges=[0,10,20,30,40,50,60,75,90,120,150,180]
    rows=[]
    recovered=read('dr2').ID_FASHI
    for lo,hi in zip(edges,edges[1:]):
        g=x[(x.gap>lo)&(x.gap<=hi)]
        s=g[g.no_sdss]
        t=s[s.ID_FASHI.isin(recovered)]
        rows.append([lo,hi,g.gap.median()]+[v for u in (g,s,t) for v in (len(u),u.flag.sum(),100*u.flag.mean())])
    return pd.DataFrame(rows,columns='lo hi median_arcsec n conflicts percent no_sdss_n no_sdss_conflicts no_sdss_percent strict_n strict_conflicts strict_percent'.split()).round(3)

def main():
    x=read('catalog')
    assert x.ID_FASHI.is_unique and len(x)==1886
    assert np.allclose(sep(x.ra,x.dec,x.sra,x.sdec),x.gap,rtol=0,atol=.001)
    assert (x.off<=3).all() and (x.deltachi2>=40).all()
    assert not (x.dec.between(-5.6,-4.4)|x.dec.between(34.6,35.2)).any()
    x['z_hi']=1420.405752/x.freq-1
    delta=dv(x.z,x.z_hi)
    assert np.allclose(delta,x.dv,rtol=0,atol=.001)
    assert (x.flag.eq(1)==(delta.abs()>np.maximum(500,2*x.W_50))).all()
    k=x[x.flag==1]
    assert len(k)==591 and k.targetid.nunique()==588
    report('Full DESI selection',x)
    print('Positive offsets, |offset| > 2000, unique optical IDs, unique DESI targets:',
          (delta[k.index]>0).sum(),(delta.abs()>2000).sum(),x.objid.nunique(),x.targetid.nunique())
    report('Score > 0.99',x[x.Probability_SDSS>.99])
    ss=read('sdss_check').merge(x,on='ID_FASHI',validate='1:1')
    assert len(ss)==len(read('sdss_check')) and (ss.ss_offset<=1).all()
    ss_flag=dv(ss.zs,ss.z_hi).abs()>np.maximum(500,2*ss.W_50)
    assert ss_flag.equals(ss.ss_flag)
    print('SDSS overlap, DESI flags, SDSS flags, flags agreeing within 100 km/s:',
          len(ss),ss.flag.sum(),ss_flag.sum(),((dv(ss.zs,ss.z).abs()<=100)&ss.flag.eq(1)).sum())
    x['no_sdss']=~x.ID_FASHI.isin(ss.ID_FASHI)
    for label,t in [('All',x),('Without SDSS galaxy spectrum',x[x.no_sdss])]:
        report(label,t)
        report(label+' <=20"',t[t.gap<=20])
        report(label+' >30"',t[t.gap>30])
        report(label+' >90"',t[t.gap>90])
    bins=offsets(x)
    np.testing.assert_allclose(bins.to_numpy(),read('offsets').to_numpy(),atol=1e-7)
    print(bins.to_string(index=False))
    print(read('sensitivity').to_string(index=False))
    n=read('neighbors').merge(k[['ID_FASHI','ra','dec','freq','z_hi']],on='ID_FASHI',validate='m:1')
    assert len(n)==len(read('neighbors')) and not n.duplicated(['ID_FASHI','targetid']).any()
    assert np.allclose(sep(n.ra,n.dec,n.mean_fiber_ra,n.mean_fiber_dec),n.sep,atol=.001)
    assert n.sep.max()<=90
    assert n.near_hi.eq(1).equals(dv(n.z,n.z_hi).abs()<=100)
    assert n.near_oh.eq(1).equals(dv(n.z,1667.359/n.freq-1).abs()<=600)
    a=n[n.near_hi==1]
    h=n[n.near_oh==1]
    print('H I candidates: rows, targets, fields, single-target fields:',
          len(a),a.targetid.nunique(),a.ID_FASHI.nunique(),(a.groupby('ID_FASHI').size()==1).sum())
    print('Possible OH coincidences: fields, also H I:',h.ID_FASHI.nunique(),len(set(a.ID_FASHI)&set(h.ID_FASHI)))
    for blocks in [1,12]:print('Radio reassignments, blocks, mean, central 95%, max:',blocks,controls(k,n,blocks))
    ag=read('alfalfa')
    alt=a.merge(ag,on='ID_FASHI')
    alt['distance']=sep(alt.mean_fiber_ra,alt.mean_fiber_dec,alt.RAdeg_OC,alt.DECdeg_OC)
    print('ALFALFA pairs, conflicts, alternative within 3 arcsec:',len(ag),ag.ID_FASHI.isin(k.ID_FASHI).sum(),alt[alt.distance<=3].ID_FASHI.nunique())
    print(alt[alt.distance<=3][['ID_FASHI','AGCNr','targetid','sep','dv','distance','dist']].to_string(index=False))
    d=read('dr2')
    assert d.ID_FASHI.is_unique and d.arcsec.max()<=180 and d.delta.abs().max()<=100
    report('With DR2 match',x[x.ID_FASHI.isin(d.ID_FASHI)])
    report('Without DR2 match',x[~x.ID_FASHI.isin(d.ID_FASHI)])
    tight=x[x.no_sdss & x.ID_FASHI.isin(d.ID_FASHI)]
    report('DR2 and no clean SDSS spectrum',tight)
    report('Same, within 20 arcsec',tight[tight.gap<=20])
    report('Same, beyond 90 arcsec',tight[tight.gap>90])
    print('Candidate fields with DR2 match:',a[a.ID_FASHI.isin(d.ID_FASHI)].ID_FASHI.nunique())
    line=read('lines')
    assert set(line.ID_FASHI)==set(k.ID_FASHI) and line.ID_FASHI.is_unique
    shift=line.filter(regex='^shift_')
    high=line.ha100.ge(5)
    print('H-alpha 5 or higher, usable, shifted windows 5 or higher, usable:',
          high.sum(),line.ha100.count(),shift.ge(5).sum().sum(),shift.count().sum())
    print('Of these, H-beta or [O III] >=3:',(high&(line.hb.ge(3)|line.oiii.ge(3))).sum())
    print('Candidate fields also with H-alpha excess:',line[high].ID_FASHI.isin(a.ID_FASHI).sum())
    print('All internal row and chart checks passed.')
if __name__=='__main__':main()
