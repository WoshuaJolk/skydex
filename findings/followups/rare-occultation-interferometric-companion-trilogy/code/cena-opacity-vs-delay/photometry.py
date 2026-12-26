"""Independent W1 and DECam checks for system A. No network by default.

For an optional NSC DR2 re-query use python3 photometry.py --fetch.
For optional native-pixel W1 re-extraction see remeasure.py. The cached
inputs let the audit run offline even when the TAP service is busy.
"""
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode
import sys
import io
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OBJ = '165387_24762'
NEIGHBOUR = '165387_24761'
SQL = ("SELECT TOP 40000 measid,objectid,exposure,ccdnum,mjd,ra,dec,"
       "mag_auto,magerr_auto,mag_aper1,mag_aper2,mag_aper4,fwhm,flags,class_star "
       "FROM nsc_dr2.meas WHERE ra between 201.125 and 201.171 AND "
       "dec between -42.868 AND -42.834 AND filter='i'")


def select_nsc(d):
    if len(d)>=40000 or 'mag_auto' not in d:
        raise ValueError('Incomplete NSC result')
    q = d[(d['flags']<=3)&(d.magerr_auto<.2)&d.mag_auto.between(14,23)]
    # Detections in 2013/2014 and 2018 define the baseline. No controls
    # selected on their January 2017 brightness.
    b = q[(q.mjd<57000)|(q.mjd>58200)]
    v = b.groupby('objectid').agg(med=('mag_auto','median'),sd=('mag_auto','std'),
                                  n=('mag_auto','size'),star=('class_star','median'),
                                  flag=('flags','median'))
    sel = v[v.med.between(16,20.5)&(v.n>15)&(v.sd<.04)&(v.star>.75)&(v.flag==0)]
    return d[d.objectid.isin(list(sel.index)+[OBJ,NEIGHBOUR])].sort_values(['mjd','measid'])


def fetch_nsc():
    url = 'https://datalab.noirlab.edu/tap/sync?'
    params = dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=SQL)
    with urlopen(url+urlencode(params),timeout=120) as res:
        d = pd.read_csv(io.BytesIO(res.read()))
    return select_nsc(d)


def decam(d=None):
    if d is None:
        d = pd.read_csv(HERE/'decam.csv')
    d = d[(d['flags']<=3)&(d.magerr_auto<.2)&d.mag_auto.between(14,23)].copy()
    # Exclude anomalous aperture values (including missing-value placeholders).
    baseline = (d.mjd<57000)|(d.mjd>58200)
    jan = (d.mjd>57756)&(d.mjd<57762)
    bright = d[baseline&(d.objectid==OBJ)]
    faint = d[jan&(d.objectid==OBJ)].copy()
    ctrl = d[~d.objectid.isin([OBJ,NEIGHBOUR])]
    print('DECam i: target, control stars, bright frames, faint frames, dates')
    print(OBJ,ctrl.objectid.nunique(),len(bright),len(faint),faint.mjd.astype(int).unique())
    print('Bright and faint medians',bright.mag_auto.median(),faint.mag_auto.median())
    off = np.hypot((faint.ra-201.14814)*np.cos(np.deg2rad(42.851009)),faint.dec+42.851009)*3600
    print('Maximum offset (arcsec), nonzero flags', max(off), int((faint['flags']!=0).sum()))
    for col in ['mag_auto','mag_aper2','mag_aper4']:
        mask = ctrl[col].between(10,28)
        c = ctrl[mask]
        ref = c[(c.mjd<57000)|(c.mjd>58200)].groupby('objectid')[col].median()
        dm = c[col]-c.objectid.map(ref)
        per = dm.groupby(c.exposure)
        corr = per.median()
        b = bright[col]-bright.exposure.map(corr)
        f = faint[col]-faint.exposure.map(corr)
        ratios = 10**(-.4*(f-b.median()))
        print(col, 'N comparison stars', per.count().reindex(faint.exposure).to_list(),
              'median relative flux', np.median(ratios),'three nightly medians',
              ratios.groupby(faint.mjd.astype(int)).median().round(5).to_list())
        if col=='mag_auto':
            print('Max frame correction',np.max(np.abs(faint.exposure.map(corr))))
            print('Individual fluxes', ratios.round(5).to_list())
            print('Unflagged only',ratios[faint['flags']==0].to_list())
            faint['ratio'] = ratios
            faint['ratio_error'] = ratios*faint.magerr_auto*np.log(10)*.4
    return faint


def wise(df=None):
    if df is None:
        df = pd.read_csv(HERE/'w1.csv')
    frames = df[(df.cal>=4)&df.flux.notna()].copy()
    # WISE visits are separated by about six months. Group with boundaries
    # verified from the frame times. Use January visits far from the eclipses.
    frames['visit'] = (frames.mjd.astype(int)+20)//100
    ctrl = [s for s in frames.columns if s.startswith('c') and s[1:].isdigit()]
    baseline = [552,567,570,574,585,588,592,603]  # 2010,14,15,16,19,20,21,24
    cols = ['flux','near']+ctrl
    v = frames.groupby('visit')[cols].median()
    ref = v.loc[baseline].median()
    ratios = v.loc[556]/ref
    print('WISE W1: total, usable, Jan 2011, field controls', len(df),len(frames),
          (frames.visit==556).sum(),len(ctrl))
    print('Jan 2011 target, neighbour, min field ratios',
          ratios.flux, ratios.near, ratios[ctrl].min())
    print('Target ratios in July 2016 / January 2022',v.loc[576,'flux']/ref.flux,v.loc[596,'flux']/ref.flux)
    print('Reference medians', v.loc[baseline,'flux'].round(2).to_list())
    # A single extreme negative control outlier changes its arithmetic mean.
    # Report both the median-based result and a frame-quality cross-check.
    clean = frames[frames.qual==10].groupby('visit')[cols].median()
    rq = clean.loc[556]/clean.loc[baseline].median()
    print('Frames with qual_frame=10 only, target/neighbor/min control',
          rq.flux,rq.near,rq[ctrl].min())
    a = frames[frames.visit==556]
    groups = a.groupby(a.mjd<55588).flux
    print('Early vs late means divided by reference, SEM (frames only)')
    print(groups.agg(['mean','sem'])/ref.flux)
    # Resample the eight reference visits as units plus the January
    # 2011 scans as units. Overlapping exposures from a scan stay together.
    # This is sampling scatter, not an absolute deblending uncertainty.
    rng = np.random.default_rng(73135)
    idx = a.key.str[:6].to_numpy()
    unique = np.unique(idx)
    samples = a.flux.to_numpy()
    trial = []
    for _ in range(2000):
        ids = np.concatenate([np.flatnonzero(idx==u) for u in rng.choice(unique,size=len(unique))])
        trial.append(np.median(samples[ids])/np.median(rng.choice(v.loc[baseline,'flux'],size=8)))
    print('Scan/visit bootstrap ratio p16,p50,p84',np.percentile(trial,[16,50,84]))
    return frames, ref


if __name__=='__main__':
    decam(fetch_nsc() if '--fetch' in sys.argv else None)
    wise()
