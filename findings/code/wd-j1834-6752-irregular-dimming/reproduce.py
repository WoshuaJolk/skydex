"""Verify the J1834 field checks and timing tests offline."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path(__file__).parent
def read(name):
    return pd.read_csv(ROOT/(name+'.csv'),dtype={'source_id':str,'gaia_dr4_source_id':str,
                                                'transit_id':str,'id':str})

def field_checks(brightness):
    """Measure J1834 comparison stars at the seven Gaia dips and in DECam g."""
    field=read('j1834_gaia_field')
    t=field.mean_af_time+55197.0
    # Convert mean AF observation times to the clock of the visit summary.
    tdb=t-1.550519768e-8*(t+2400000.5-2443144.5003725)-6.55e-5/86400
    target=field.source_id=='6433161479496767488'
    level=field.median_af_flux/field.groupby('source_id').median_af_flux.transform('median')
    counts=[]
    minima=[]
    for r in brightness[(brightness['filter']=='G') & brightness.dip].itertuples():
        ix=field.index[target & ((tdb-r.mjd_barycentric).abs()*86400<2)]
        if len(ix)!=1: raise ValueError('Ambiguous Gaia match for '+r.date)
        valid=(~target)&((t-t[ix[0]]).abs()*86400<90)&np.isfinite(level)
        neighbors=level[valid].groupby(field.source_id[valid]).min()
        counts.append(len(neighbors))
        minima.append(neighbors.min())
        print('Gaia',r.date,'G',r.level,'comparison stars',len(neighbors),
              'minimum ratio',round(neighbors.min(),5))
    print('Gaia count range, total comparisons, minimum normalized flux',
          min(counts),max(counts),sum(counts),round(min(minima),5))

    d=read('j1834_decam_field')
    obj='189473_5019'
    subset=brightness[(brightness['filter']=='g') & brightness.mjd_barycentric.between(57567,57569)]
    print('June 2016 g levels and hours between visits',list(subset.level),
          (np.diff(subset.mjd_barycentric)*24).round(3))
    starts=d.groupby('exposure').mjd.first().sort_values()
    visits=starts[starts.between(57567,57569)].index
    for col in ['mag_auto','mag_aper4','mag_aper2']:
        mags=d[(d[col]<30)&(d['flags']<4)].pivot(index='objectid',columns='exposure',values=col)
        refs=mags.drop(index=obj).dropna()
        base=refs.median(axis=1)
        for _ in range(4):
            offset=refs.sub(base,axis=0).median()
            base=refs.sub(offset,axis=1).median(axis=1)
        comparable=(base-mags.loc[obj].median()).abs()<.7
        deviations=refs.sub(offset,axis=1).sub(base,axis=0).loc[comparable,visits]
        own=mags.loc[obj]-offset
        own=(own-own.median()).loc[visits]
        extreme=deviations.abs().ge(own.abs(),axis=1).sum()
        print(col,'comparison stars',len(deviations),'levels',list((10**(-.4*own)).round(4)),
              'comparisons at least as extreme',list(extreme))

def review_checks(raw,star):
    """Verify the pointing flags, nearby star and separate survey comparison."""
    visits=read('gaia_visit_audit').set_index('transit_id').loc[raw.transit_id]
    g=raw.set_index('transit_id').g_flux
    np.testing.assert_allclose(g/g.median(),visits.G_relative,atol=0.000001)
    flags=(visits.astrometry_flags_unsigned.astype('int64') & 0x8000)!=0
    assert flags.equals(visits.attitude_flag)
    keep=g[~flags]
    low=g/g.median()<.9
    n_low=int((keep/keep.median()<.9).sum())
    print('Gaia attitude flag, affected visits and number below 90%:',len(g[flags]),int(low[flags].sum()))
    print('After excluding all flagged visits, remaining and low:',len(keep),n_low,
          'minimum relative G',round(float(keep.min()/keep.median()),5))
    assert len(keep)==star.gaia_visits_unflagged and n_low==star.low_gaia_visits_unflagged
    print('Detector readings below 90% and finite readings in the seven visits:',
          visits[low].detectors_below_90pct.sum(),visits[low].finite_detectors.sum())

    field=read('j1834_gaia_field').groupby('source_id').median_af_flux.median()
    ratio=field.drop(star.gaia_dr4_source_id)/field.loc[star.gaia_dr4_source_id]
    print('Gaia comparison stars, minimum and maximum brightness ratios:',
          len(ratio),round(ratio.min(),3),round(ratio.max(),3))
    pair=read('gaia_pair')
    own=pair[pair.source_id==star.gaia_dr4_source_id].set_index('transit_id')
    neighbor=pair[pair.source_id=='6433161479496767616']
    norm=neighbor.median_af_flux.median()
    levels=[]
    for transit in visits[low].index:
        offset=(neighbor.mean_af_time-own.loc[transit,'mean_af_time'])*86400
        ix=neighbor.index[offset.abs()<90].item()
        level=neighbor.loc[ix,'median_af_flux']/norm
        np.testing.assert_allclose([level,offset.loc[ix]],visits.loc[transit,
            ['neighbor_relative','neighbor_dt_sec']].to_numpy(dtype=float),atol=0.000001)
        levels.append(level)
    print('Closest brighter neighbor, range during dips:',round(min(levels),5),round(max(levels),5))
    sample=read('gaia_comparison_sample').set_index('source_id')
    assert sample.index.is_unique
    ref=sample.loc[star.gaia_dr4_source_id]
    assert ref.n==len(g) and ref.lo==low.sum()
    np.testing.assert_allclose(ref.minimum,g.min()/g.median(),atol=0.000001)
    other=sample.drop(star.gaia_dr4_source_id)
    assert other.n.between(121,181).all()
    assert (2.5*np.log10(other.flux/ref.flux)).abs().max()<=.25
    many=other.lo>=ref.lo
    deep=other.minimum<=ref.minimum
    print('Other stars, at least as many lows, at least as deep, both:',
          len(other),many.sum(),deep.sum(),(many&deep).sum())

def unflagged_decam():
    """Exclude the flag-2 exposure and use the two 2017 frames as the reference."""
    d=read('j1834_decam_field')
    sid='189473_5019'
    target=d[(d.objectid==sid)&(d['flags']==0)]
    assert len(target)==4
    good=d[d.exposure.isin(target.exposure)&(d['flags']==0)]
    for col in ['mag_auto','mag_aper2','mag_aper4']:
        a=good[good[col]<30].pivot(index='objectid',columns='mjd',values=col).dropna()
        a=a.sort_index(axis=1)
        baseline=a.iloc[:,2:].mean(axis=1)
        diff=a.iloc[:,:2].sub(baseline,axis=0)
        refs=diff[(baseline-baseline.loc[sid]).abs()<=.7].drop(sid)
        center=refs.median()
        delta=diff.loc[sid]-center
        extreme=(refs-center).abs().ge(delta.abs(),axis=1).sum()
        print('Flag zero only',col,len(refs),'controls, flux fractions',list((10**(-.4*delta)).round(4)),
              'controls at least as extreme',list(extreme))

def run():
    star = read('catalog').iloc[0]
    sid = star.gaia_dr4_source_id
    b = read('wd_j1834-6752_brightness')
    g = b[b['filter']=='G'].sort_values('mjd_barycentric')
    raw = read('gaia_epochs').sort_values('g_obs_time')
    assert raw.source_id.eq(sid).all() and raw.transit_id.is_unique
    flux = raw.g_flux / raw.g_flux.median()
    np.testing.assert_allclose(flux, g.level, atol=.00051)
    low = flux < .90
    assert np.array_equal(low.to_numpy(),g.dip.to_numpy())
    field = 1+((raw.transit_id.astype('int64').to_numpy() >> 15) & 3)
    print('Gaia visits and number below 90%', len(g), int(low.sum()))
    print('Field of view 2, all visits and low visits', int((field==2).sum()), int((field[low]==2).sum()))
    print('Next faintest relative G flux', round(float(flux[~low].min()),4))
    print('Brightest red channel during low visits, relative to median',
          round(float(raw.loc[low,'rp_flux'].max()/raw.rp_flux.median()),3))
    selected = read('first_pass')
    assert set(selected.transit_id).issubset(set(raw.transit_id[low]))
    print('First-pass G threshold and accepted after color rule',len(selected),int(selected.accepted.sum()))
    field_checks(b)
    review_checks(raw,star)
    unflagged_decam()
    phot = read('decam')
    green = phot[phot['filter']=='g'].sort_values('mjd')
    print('DECam g flags for June 2016', green['flags'].iloc[:3].tolist())
    trials = read('blind_trials')
    assert trials.source_id.eq(sid).all() and sorted(trials['round'])==list(range(100))
    real = trials[trials['round']==0].iloc[0]
    print('Nominal blind peak (min), score',real.best_period_d*1440,real.best_score)
    print('Controls passing at any period',int((trials[trials['round']>0].best_score>=8).sum()),'of 99')
    print('Control trials at least as strong as the observed peak',int((trials.loc[trials['round']>0,'best_score']>=real.best_score).sum()))
    t = g.loc[g.dip,'mjd_barycentric'].to_numpy()
    phase = np.sort(((t-t.min())/real.best_period_d)%1)
    arc = 1 - np.diff(np.r_[phase,phase[0]+1]).max()
    print('Minimum fraction of a cycle covering the seven dips at that peak',round(float(arc),6))
    print('Gaia classifier frequencies per day')
    print(read('gaia_classifier').to_string(index=False))

if __name__=='__main__':
    run()
