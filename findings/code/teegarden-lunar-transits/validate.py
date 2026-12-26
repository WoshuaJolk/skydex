"""Reproduce Teegarden's Star transits using the independent SPICE receiver solver.

Run after transits.py. Needs the same data/sample.csv, data/de440s.bsp, and
the smaller table from SETI Commons C-00064 (downloaded if absent).
Python 3.12, numpy, scipy, spiceypy 8.4. All dates in TDB.
"""
import argparse
import csv
from datetime import datetime, timedelta
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from scipy.optimize import brentq
import spiceypy as sp

C = sp.clight()
YEAR = sp.jyear()
DAY = 86400.
AU = 149597870.7
MAS = np.pi / 648_000_000
EPOCH = datetime(2000, 1, 1, 12)
R = {'SUN': 695700., 'EARTH': 6378.1, 'MOON': 1737.4}
BASE = Path(__file__).resolve().parent
DR3_HASH = '0ce7cf7a68a2ef6a34051b25f8c8771979b3e343ec82e3243d21b345f677ec76'
DR3_URL = f'https://seticommons.org/files/{DR3_HASH}/sample_compact.csv'
IDS = {'DR3': '35227046884571776', 'DR4': '35226776302030976'}


def source(data, release):
    if release == 'DR3':
        f = data / 'sample_compact.csv'
        raw = f.read_bytes() if f.exists() else urlopen(DR3_URL, timeout=45).read()
        if sha256(raw).hexdigest() != DR3_HASH:
            raise ValueError('Unexpected C-00064 file digest')
        if not f.exists():
            f.write_bytes(raw)
    else:
        f = data / 'sample.csv'
    with f.open(encoding='utf-8') as stream:
        row, = [r for r in csv.DictReader(stream) if r['source_id'] == IDS[release]]
    if release == 'DR3':
        # C-00064 lists a SIMBAD fallback (2014AJ....147...20N). DR3 RV is blank.
        row['rv'] = row['rv_simbad']
    return row


def kinematics(s):
    a, d = np.radians([float(s['ra']), float(s['dec'])])
    u = np.array([np.cos(a)*np.cos(d), np.sin(a)*np.cos(d), np.sin(d)])
    x = np.array([-np.sin(a), np.cos(a), 0.])
    y = np.cross(u, x)
    dist = AU / (float(s['parallax']) * MAS)
    rv = float(s['rv'])
    proper = (float(s['pmra'])*x + float(s['pmdec'])*y) * MAS
    v = rv*u + proper * dist/YEAR * (1+rv/C)
    # Straight-line physical position at the earlier stellar emission time.
    epoch = (float(s['ref_epoch'])-2000)*YEAR - dist/C
    return np.r_[dist*u, v], epoch, dist/C


def at(t, name, k):
    """At the same reception instant, evaluate two distinct emission epochs."""
    state, epoch, lag = k

    def ray(target):
        q, lt = sp.spkcvo(target, t, 'J2000', 'OBSERVER', 'CN', state, epoch,
                          'SSB', 'J2000')
        p, v = q[:3], q[3:]
        r = sp.vnorm(p)
        n = p/r
        ndot = (v - np.dot(v, n)*n)/r
        return n, ndot, r, np.arcsin(R[target]/r), t-lt

    a, da, _, rs, ts = ray('SUN')
    b, db, r, rb, tb = ray(name)
    sep = sp.vsep(a, b)
    # The derivative of half the squared chord distance vanishes at closest
    # angular approach. The exact angular limb contacts are solved separately.
    return dict(deriv=np.dot(a-b, da-db), miss_km=(sep-rs-rb)*r,
                inside_km=(rs-rb-sep)*r, body=tb, sun=ts, recv=t)


def solve(year, name, k):
    # The star's ecliptic longitude is 45.8 deg, so search early November.
    center = (datetime(year, 11, 8)-EPOCH).total_seconds() + k[2]
    t = center + brentq(lambda x: at(center+x, name, k)['deriv'],
                        -8*DAY, 8*DAY, xtol=0.00005)
    event = at(t, name, k)
    assert 470 < event['body'] - event['sun'] < 530  # near-side conjunction
    return event


def date(t):
    return (EPOCH + timedelta(seconds=float(t))).isoformat(timespec='seconds')


def contacts(event, name, k):
    t = event['recv']
    values = {}
    if event['miss_km'] >= 0:
        return values
    for i, j, field in [(1, 4, 'miss_km'), (2, 3, 'inside_km')]:
        if i == 2 and event['inside_km'] <= 0:
            continue
        def limb(x):
            return at(t+x, name, k)[field]
        first = brentq(limb, -DAY, 0., xtol=0.00005)
        last = brentq(limb, 0., DAY, xtol=0.00005)
        values[f'T{i}_recv'] = date(t+first)
        values[f'T{j}_recv'] = date(t+last)
        values[f'T{i}{j}_recv_min'] = (last-first)/60
    return values


def run(row, release, out):
    k = kinematics(row)
    rows = []
    for year in range(2000, 2051):
        for name in ['EARTH', 'MOON']:
            e = solve(year, name, k)
            r = dict(season=year, body=name, earth_or_moon_tdb=date(e['body']),
                     sun_tdb=date(e['sun']), receiver_tdb=date(e['recv']),
                     miss_km=e['miss_km'], inside_km=e['inside_km'])
            r.update(contacts(e, name, k))
            rows.append(r)
            if (name == 'MOON' and year in {2006, 2011, 2013}) or (
                    name == 'EARTH' and year == 2014):
                print(release, name, year, r)
    with (out / f'contacts_{release}.csv').open('w', newline='') as f:
        cols = list(dict.fromkeys(c for r in rows for c in r))
        writer = csv.DictWriter(f, cols, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    misses = {r['season'] for r in rows if r['body']=='EARTH' and r['miss_km']>0}
    for field, test in [('miss_km', lambda x: x<0), ('inside_km', lambda x: x>0)]:
        print(release, 'Earth misses, Moon', field,
              [r['season'] for r in rows if r['season'] in misses
               and r['body']=='MOON' and test(r[field])])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=BASE/'data')
    parser.add_argument('--out', type=Path, default=BASE/'results')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    sp.furnsh(str(args.data/'de440s.bsp'))
    try:
        d3, d4 = (source(args.data, r) for r in ('DR3', 'DR4'))
        # Verify the identity by propagating DR3 to DR4's apparent epoch.
        p, ep, _ = kinematics(d3)
        t = (float(d4['ref_epoch'])-2000)*YEAR
        x = p[:3]
        for _ in range(5):
            x = p[:3] + (t-sp.vnorm(x)/C-ep)*p[3:]
        delta = sp.vsep(x, kinematics(d4)[0][:3])/MAS
        print(f'Apparent position residual at DR4 epoch: {delta:.4f} mas')
        if delta > 100:
            raise ValueError('DR3 and DR4 positions disagree')
        run(d3, 'DR3', args.out)
        run(d4, 'DR4', args.out)
    finally:
        sp.kclear()


if __name__ == '__main__':
    main()
