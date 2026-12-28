"""Check the M51 field measurements using Python 3 and its standard library."""
from datetime import datetime
from pathlib import Path
from math import cos, sin, radians, asin, sqrt, degrees
import csv

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / (name + '.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    log = read('coverage')
    assert len({s['plate'] for s in log}) == len(log) == 3980
    nearby = [s for s in read('within25') if float(s['sep']) <= 8]
    hits = [s for s in read('lightcurve') if s['apass_mag']]
    assert [r['plate'] for r in nearby] == [r['plate'] for r in hits]
    a, b = hits
    elapsed = (datetime.fromisoformat(b['utc'].replace('Z', '+00:00')) -
               datetime.fromisoformat(a['utc'].replace('Z', '+00:00'))).total_seconds()/86400
    x, y, u, v = [radians(float(s[k])) for s in hits for k in ('ra_deg', 'dec_deg')]
    chord = sin((v-y)/2)**2 + cos(v)*cos(y)*sin((u-x)/2)**2
    print('Time separation in days', round(elapsed, 4))
    print('Angular separation in arcseconds', round(7200*degrees(asin(sqrt(chord))), 3))
    for s, n in zip(hits, nearby):
        assert s['apass_mag'] == n['magcal_magdep']
        print(s['plate'], 'magnitude', s['apass_mag'], 'local error', s['local_error'],
              'margin to local limit', round(float(s['local_limit']) - float(s['apass_mag']), 3))
    for col in ('apass_mag', 'atlas_mag'):
        print(col, 'magnitude difference', round(float(a[col])-float(b[col]), 3))
    scores = []
    for r in read('ross'):
        x = (float(r['mean_excess'])-float(r['nearby_median']))/float(r['scatter'])
        assert abs(x-float(r['scaled'])) < .001
        scores.append((round(x, 3), r['plate']))
    assert len(scores) == 44
    print('Top three of 44 aperture scores', sorted(scores, reverse=True)[:3])


if __name__ == '__main__':
    main()
