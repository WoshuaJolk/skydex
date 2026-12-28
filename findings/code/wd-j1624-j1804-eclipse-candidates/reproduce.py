"""Print the evidence used in the entry. No network access.
Pass --refit to repeat the seven fits and their uncertainty estimates.
See README.md for the larger archive reruns and the scope of each test.
"""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from infrared import run as infrared

ROOT=Path(__file__).parent
def read(name):
    return pd.read_csv(ROOT/(name+'.csv'),dtype={'source_id':str,'gaia_dr4_source_id':str,
                                                'transit_id':str,'id':str})
def summary(label,values,n):
    original=values[0]
    v=np.asarray(values[1:])
    print(f'{label}: observed {original}/{n}. Shifted {v.sum()}/{n*len(v)} '
          f'({100*v.mean()/n:.3f}%), mean {v.mean():.3f} per round, '
          f'range {v.min()} to {v.max()}, >= observed {(v>=original).sum()}/{len(v)}.')

def archival_images():
    """Report like-filter flux ratios and exposure timing for the two Figure 3 stars."""
    images=read('archive_images')
    references=images.set_index(images.dp_id.str[-3:]).flux_07
    ratio=images.flux_07/images.reference_suffix.astype(str).str.zfill(3).map(references)
    np.testing.assert_allclose(ratio,images.ratio_07,atol=1e-8)
    start=images.mjd_start_utc
    print('Supplementary Figure 3 and associated exposures (0.7 arcsec aperture)')
    print(images[['star','panel','dp_id','start_min','end_min','ratio_07']].to_string(index=False))
    a=images[(images.star=='J1353')&(start.astype(int)==57069)].sort_values('mjd_start_utc')
    print('J1353 minutes between starts and flux ratios',
          round(np.diff(a.mjd_start_utc)[0]*1440,3),list(a.ratio_07.round(4)))
    width=read('catalog').set_index('star').at['WD J1624-5024','length_min']
    inside=images[(images.star=='J1624') & (images.start_min<width/2) & (images.end_min>-width/2)]
    print('J1624 exposures and dates near eclipse',len(inside),inside.mjd_start_utc.astype(int).nunique())

def run():
    cat=read('search_sample')
    primary=read('catalog')
    pd.testing.assert_frame_equal(primary,cat.set_index('star').loc[primary.star].reset_index(), check_dtype=False)
    print('Current candidates')
    print(primary[['star','role','period_d']].to_string(index=False))
    cat['tag']=cat.star.str.split().str[-1].str[:5]
    periods=cat[cat.period_d.notna()].copy()
    print('Parent and usable stars',read('gaia_counts').iloc[0].to_dict())
    n=int(read('gaia_counts').scored[0])
    for name in ['gaia_uniform','gaia_null']:
        g=read(name)
        summary(name,g.any_accepted.to_numpy(),n)
        summary(name+' >=7 supported visits',g.at_least_seven.to_numpy(),n)
    known=read('benchmark')
    first=read('gaia_union')
    flagged=set(first.loc[first.accepted>0,'source_id'])
    assert set(known.source_id[known.original_selection=='first pass'])==flagged.intersection(known.source_id)
    print('Prior eclipsers',len(known),known.original_selection.value_counts().to_dict())
    hits=known.original_selection!='-'
    print('Originally flagged',int(hits.sum()),'of',len(known),f'({hits.mean():.1%})')
    archival_images()
    rows=read('blind_trials')
    byround=rows.groupby('round',sort=True)
    assert not rows.duplicated(['source_id','round']).any()
    assert set(byround.size())=={59} and len(byround)==100
    picked=[set(x.source_id[x.best_score>=8]) for _,x in byround]
    matching=read('gaia_followup')
    both=[len(picked[d.round] & set(str(d.gaia_selected_ids).split())) for d in matching.itertuples()]
    blind=rows[rows['round']==0].set_index('source_id')
    print('Blind targets and sectors',len(blind),blind.sectors.sum())
    summary('Blind',list(map(len,picked)),len(blind))
    summary('Both rules on this fixed cohort',both,len(blind))
    trials=rows[rows['round']>0]
    freq=trials[trials.best_score>=8].groupby('source_id').size().nlargest(4)
    print('Largest four contributions to blind null',freq.to_list(),sum(freq))
    print('Derived fits in days, minutes and fractional depth')
    fit=read('refits')
    if '--refit' in sys.argv:
        from refit import one
        seeds=pd.read_csv(ROOT/'seeds.csv',float_precision='round_trip')
        fit=pd.DataFrame([one(r) for _,r in seeds.iterrows()],columns=fit.columns)
    print('Measurements retained',fit.kept.sum())
    for k in ['period_d','period_err_d','mid_eclipse_bjd_tdb','mid_eclipse_err_d','length_min','length_err_min','model_gaia_depth_fraction']:
        places=10 if 'period' in k else 6 if 'eclipse' in k else 2
        np.testing.assert_allclose(fit.set_index('star').loc[periods.tag,k],periods[k],rtol=0,atol=.501*10**(-places))
    print(fit.iloc[:,:8].to_csv(index=False))
    print('Period range in minutes',min(fit.period_d)*1440,max(fit.period_d)*1440)
    gaia=read('gaia_visits')
    g=gaia.merge(periods,on='star',validate='many_to_one')
    phase=((g.bjd_tdb-g.mid_eclipse_bjd_tdb+g.period_d/2)%g.period_d-g.period_d/2)*1440
    faint=g.median_ccd_ratio<.85
    print('Gaia visits, faint, stars, maximum absolute offset (min)',len(g),sum(faint),
          g.star[faint].nunique(),abs(phase[faint]).max())
    tess=read('tess_checks')
    print('TESS observations by role',tess['sample'].value_counts().to_dict())
    orig=tess[tess['sample']=='fit'].groupby('star')
    signal=orig[['ratio','half_phase_ratio']].sum().div(np.sqrt(orig.size()),axis=0)
    print('At prediction and half phase above 5',(signal>=5).sum().to_dict())
    print('J2013 S105',tess[(tess.star.str.contains('J2013'))&(tess.sector==105)][['deficit_e_s','se_e_s']].values)
    extra=read('extra_tests').set_index('star')
    assert extra.sectors.sum()==(tess['sample']=='extra').sum()
    raw=(1+extra.exceedances)/(1+extra.draws)
    holm=(raw.sort_values()*np.arange(len(raw),0,-1)).cummax().clip(upper=1)
    np.testing.assert_allclose(extra.p_holm,holm.loc[extra.index])
    info=[]
    for r in cat.itertuples():
        sid=r.gaia_dr4_source_id
        b=blind.loc[sid]
        test=[float(p) for p in str(b.passing_periods_d).split()]
        match=any(abs(p/r.period_d-1)<.0015 for p in test) if pd.notna(r.period_d) else None
        info.append((r.tag,int(first.loc[first.source_id==sid,'accepted'].sum()),b.best_period_d,
                     round(b.best_score,3),match,sum(sid in p for p in picked[1:]),extra.p_holm.get(r.star)))
    audit=pd.DataFrame(info,columns='star gaia_supported best_d score period_match null_hits_99 extra_holm'.split())
    print(audit.to_string(index=False))
    print('Period matches',audit.period_match.sum(),'extra adjusted p<0.05',sum(extra.p_holm<.05))
    print('Overlap',sum((audit.period_match==True)&(audit.extra_holm<.05)))
    common=read('phase_shifts').sort_values('phase_fraction')
    np.testing.assert_allclose(common.at_least_observed/common.grid, common.phase_fraction)
    adjusted=(common.phase_fraction*np.arange(len(common),0,-1)).cummax().clip(upper=1)
    np.testing.assert_allclose(adjusted,common.holm_fraction)
    np.testing.assert_allclose(common.signed_score,extra.loc[common.star,'signed_score'],atol=1e-5)
    print('Original seven tests, daily shifts and common phase shifts')
    paired=extra[['p_holm']].join(common.set_index('star')[['holm_fraction']],validate='one_to_one')
    print(paired.to_string())
    print('Below 0.05 in both timing checks',int((paired.max(axis=1)<.05).sum()))
    print('Infrared comparisons')
    print(infrared(ROOT).round(2).to_string(index=False))
    print('Nearby sources and prior checks')
    print(read('prior_checks')[['star','nearest_brighter_dr4_as','vsx_10as_2026_12_24','nearest_toi_as','nearest_ctoi_as']].to_string(index=False))

if __name__=='__main__':
    run()
