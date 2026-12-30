"""Check the derived tables with Python 3. Use --scan for the example searches."""
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / (name + '.csv')).open(encoding='utf8') as stream:
        return list(csv.DictReader(stream))


def require(ok, key):
    if not ok:
        raise ValueError(key)


def check():
    catalog = {r['source_id']: r for r in read('catalog')}
    ztf, tess, joint = map(read, ['ztf', 'tess', 'joint'])
    require(len(catalog) == len(read('catalog')) == 117, 'catalog')
    require(all(r['source_id'] in catalog for r in ztf + tess + joint), 'id')
    require(len(ztf) == len({(r['source_id'], r['band']) for r in ztf}) == 171, 'ZTF')
    require(len(joint) == len({r['source_id'] for r in joint}) == 14, 'joint')
    require(len(tess) == 414, 'TESS')
    # Two explicitly reviewed conflicts: long-baseline timing and displaced maxima.
    holds = {'3040936763687300352', '6745222606247201408'}
    counts = Counter()
    for sid, row in catalog.items():
        trial = 1440 / float(row['trial_min'])
        span = float(row['original_span_d'])
        z = [r for r in ztf if r['source_id'] == sid]
        t = [r for r in tess if r['source_id'] == sid and r['eligible'] == '1']
        j = [r for r in joint if r['source_id'] == sid]
        require(len(z) == int(row['ztf_bands']), sid)
        require(len({r['sector'] for r in t}) == int(row['tess_sectors']), sid)
        single = combined = hit = repeated = False
        sectors = set()
        for r in z + t:
            is_z = 'band' in r
            baseline = float(r['span'])
            offset = abs(trial - 1440 / float(r['blind_min'])) * (
                min(span, baseline) if is_z else baseline)
            require(abs(offset - float(r['off'])) < 1e-6, sid)
            match = offset <= 1 and (is_z or float(r['snr']) >= 4)
            require(match == (r['match'] == '1'), sid)
            hit |= match
            stable = match and float(r['fap']) < .001 and r['clip'] == '1'
            if is_z:
                good = stable and int(r['nights']) >= 10
                require(good == (r['robust'] == '1'), sid)
                single |= good
            elif stable and r['method'] == 'pixel':
                if (0 <= float(r['peak_pixel_distance']) <= 1
                        and 0 <= float(r['amplitude_distance']) <= 1.35):
                    sectors.add(r['sector'])
                    repeated |= r['halves'] == '2'
        require(bool(j) == (len(z) >= 2 and not single), sid)
        if j and float(j[0]['delta']) <= 1:
            hit = True
            combined = (j[0]['clip'] == '1' and
                        max(float(j[0][k]) for k in ['grid_p', 'zg_p', 'zr_p']) < .001)
        phot = repeated or len(sectors) >= 2
        outcome = 'unresolved' if hit else 'no_match' if z or t else 'no_series'
        if sid not in holds:
            if single or combined:
                outcome = 'both' if phot else 'ZTF' if single else 'joint_ZTF'
            elif phot:
                outcome = 'TESS'
        require(outcome == row['outcome'], (sid, outcome, row['outcome']))
        counts[outcome] += 1
    require(counts == dict(ZTF=47, joint_ZTF=3, both=7, TESS=7,
                           unresolved=12, no_match=34, no_series=7), counts)
    print(dict(counts))
    print('TESS field-sector pairs', len({(r['source_id'], r['sector']) for r in tess}))


def scan():
    import numpy as np
    from astropy.timeseries import LombScargle
    from scipy.optimize import minimize_scalar
    for name in ['zg', 'zr', 'pixel']:
        rows = [r for r in read('example') if r['series'] == name]
        t = np.array([float(r['days']) for r in rows])
        v = np.array([float(r['value']) for r in rows])
        pixel = name == 'pixel'
        err = None if pixel else np.array([float(r['error']) for r in rows])
        model = LombScargle(t, v, err)
        lo, hi = (4, .495 / np.median(np.diff(t))) if pixel else (.03, 80)
        grid, power = model.autopower(minimum_frequency=lo, maximum_frequency=hi,
                                      samples_per_peak=7, method='fast')
        peak = grid[np.nanargmax(power)]
        width = .25 / np.ptp(t)
        f = minimize_scalar(lambda x: -model.power(x), bounds=(peak-width, peak+width),
                            method='bounded', options={'xatol': 1e-10}).x
        print(name, round(1440 / f, 7), 'min')
        require(abs(f - 1440 / 52.22986718873224) * np.ptp(t) <= 1, name)


if __name__ == '__main__':
    check()
    if '--scan' in sys.argv:
        scan()
