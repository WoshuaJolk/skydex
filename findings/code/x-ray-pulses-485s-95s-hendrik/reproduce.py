#!/usr/bin/env python3
"""Re-measure the X-ray periods from public event files (HEASARC mirror on AWS).

usage: python3 reproduce.py [target ...]     writes measurements.csv and profiles.csv next to this script
needs: numpy, scipy, astropy, requests
Statistic: Z^2_n of the source photons minus the scaled Fourier sum of the surrounding ring, divided by
the Poisson noise of both. Times are moved to the Solar System barycentre with the Earth's position
(built-in ephemeris, satellite orbit neglected: < 0.03 s). For pure noise Z^2_n follows chi^2 with 2n d.o.f."""
import csv, gzip, io, os, re, sys
import numpy as np, requests
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy.stats import chi2

S3 = 'https://nasa-heasarc.s3.amazonaws.com/'
HERE = os.path.dirname(os.path.abspath(__file__))
# target: position, reference period, search window (s), harmonics, observations (mission, id, source radius, ring; arcsec)
CX = '19448 20111 7157 7158 27235 27234 27233 26680 29255 27237 29254 29428 29437 27238 29429 27236 29465'.split()
T = {
    '2CXO J174806.6-290728': dict(ra=267.02757, de=-29.12473, P=484.833, win=(465, 508), n=1, obs=
        [('suzaku', '507016010', 90, (200, 400))] +
        [('xmm', o, 17, (45, 110)) for o in ('0302882701', '0505870301', '0511000501', '0511000601')] +
        [('chandra', o, 0, 0) for o in CX]),
    'XMMU J005341.7-725310': dict(ra=13.42413, de=-72.88613, P=95.27, win=(92, 98), n=2, obs=
        [('suzaku', '500011010', 90, (200, 330)), ('xmm', '0157960201', 22, (45, 110))]),
}


def listing(prefix):
    r = requests.get(S3, params={'list-type': '2', 'prefix': prefix, 'max-keys': 1000}, timeout=60)
    r.raise_for_status()
    return re.findall(r'<Key>([^<]*)<', r.text)


def files(mission, o):
    if mission == 'xmm':
        return [k for k in listing(f'xmm/data/rev0/{o}/PPS/') if re.search(r'(PI|MI)EVLI0000', k)]
    if mission == 'chandra':
        return [k for k in listing(f'chandra/data/byobsid/{o[-1]}/{o}/primary/') if 'evt2' in k]
    return [k for k in listing(f'suzaku/data/obs/{o[0]}/{o}/xis/event_cl/') if re.search(r'xi\d_0_[35]x[35]n\d+\w_cl\.evt', k)]


def load(key, ra, de):
    """time, energy (eV), distance from the target (arcsec), quality mask, header"""
    r = requests.get(S3 + key, timeout=300)
    r.raise_for_status()
    b = r.content
    h = fits.open(io.BytesIO(gzip.decompress(b) if b[:2] == b'\x1f\x8b' else b))
    e = h['EVENTS']
    H, D = e.header, e.data
    c = {H[k].upper(): k[5:] for k in H if re.match(r'TTYPE\d+$', k)}
    x, y = c['X'], c['Y']
    w = WCS(naxis=2)
    w.wcs.crpix = [H['TCRPX' + x], H['TCRPX' + y]]
    w.wcs.cdelt = [H['TCDLT' + x], H['TCDLT' + y]]
    w.wcs.crval = [H['TCRVL' + x], H['TCRVL' + y]]
    w.wcs.ctype = ['RA---TAN', 'DEC--TAN']
    X, Y = w.all_world2pix(ra, de, 1)
    dist = np.hypot(D['X'] - X, D['Y'] - Y) * abs(H['TCDLT' + x]) * 3600
    t = D['TIME'].astype(float)
    if 'xmm/' in key:
        E, ok = D['PI'] * 1., D['PATTERN'] <= (4 if 'PIEVLI' in key else 12)
    elif 'chandra/' in key:
        E, ok = D['energy'] * 1., np.ones(len(t), bool)
    else:
        E, ok = D['PI'] * 3.65, np.ones(len(t), bool)
    return t, E, dist, ok, H


def bary(t, H, ra, de):
    ref = H['MJDREF'] if 'MJDREF' in H else H['MJDREFI'] + H['MJDREFF']
    g = np.linspace(t.min(), t.max() + 1, 60)
    p = get_body_barycentric('earth', Time(ref + g / 86400, format='mjd', scale='tt'), ephemeris='builtin').xyz.to_value('km')
    u = SkyCoord(ra, de, unit='deg').cartesian.xyz.value
    return t + np.interp(t, g, u @ p / 299792.458) + ref * 86400


def quiet(t, E):
    """True outside background flares: 50-s bins of the 7-12 keV rate of the whole detector"""
    b = np.arange(t.min(), t.max() + 50, 50)
    c = np.histogram(t[(E > 7000) & (E < 12000)], b)[0]
    good = c < max(2 * np.percentile(c[c > 0], 25), 5) if (c > 0).any() else np.ones(len(c), bool)
    return good[np.clip(np.digitize(t, b) - 1, 0, len(good) - 1)]


def z2(ts, tb, al, P, n):
    out = np.zeros(len(P))
    t0 = ts.mean()
    for k in range(1, n + 1):
        for i, p in enumerate(P):
            f = 2j * np.pi * k / p
            out[i] += 2 * abs(np.exp(-f * (ts - t0)).sum() - al * np.exp(-f * (tb - t0)).sum()) ** 2 / (len(ts) + al * al * len(tb))
    return out


def main():
    rows, prof = [], []
    for name in sys.argv[1:] or T:
        q = T[name]
        P0, stack, joint = q['P'], {}, []
        for mission, o, R, ring in q['obs']:
            S, B, al = [], [], 0
            for key in files(mission, o):
                t, E, d, ok, H = load(key, q['ra'], q['de'])
                if mission == 'chandra':  # point-spread function grows off axis
                    off = 60 * np.hypot((H['RA_PNT'] - q['ra']) * np.cos(np.radians(q['de'])), H['DEC_PNT'] - q['de'])
                    R = max(2.5, 1 + .12 * off * off if off < 6 else .14 * off * off)
                    ring = (2 * R + 3, 2 * R + 30)
                ok = ok & (E > (500 if mission != 'xmm' or q['P'] < 200 else 800)) & (E < (8000 if mission == 'chandra' else 10000))
                if mission == 'xmm' and q['P'] > 200:
                    ok = ok & quiet(t, E)
                s, r = ok & (d < R), ok & (d > ring[0]) & (d < ring[1])
                if s.sum() < 5:
                    continue
                al = R * R / (ring[1] ** 2 - ring[0] ** 2)
                S.append(bary(t[s], H, q['ra'], q['de']))
                B.append(bary(t[r], H, q['ra'], q['de']) if r.any() else np.array([]))
                ref = H['MJDREF'] if 'MJDREF' in H else H['MJDREFI'] + H['MJDREFF']
                date = Time(ref + t.min() / 86400, format='mjd').iso[:10]  # first photon
            if not S:
                print(name, mission, o, 'no usable photons')
                continue
            ts, tb = np.concatenate(S), np.concatenate(B)
            span = np.ptp(ts)
            P = 1 / np.arange(1 / q['win'][1], 1 / q['win'][0], .05 / span)
            Z = z2(ts, tb, al, P, q['n'])
            i = Z.argmax()
            trials = max(1, span * (1 / q['win'][0] - 1 / q['win'][1]))
            chance = min(1, np.exp(chi2.logsf(Z[i], 2 * q['n'])) * trials)
            half, dbl = [z2(ts, tb, al, np.array([P[i] * v]), 1)[0] for v in (.5, 2)]
            net = len(ts) - al * len(tb)
            joint.append((mission, z2(ts, tb, al, np.arange(*q['win'], .05), q['n'])))
            rows.append([name, mission, o, date, len(ts), round(al * len(tb), 1), round(span), round(P[i], 3), round(Z[i], 1),
                         q['n'], f'{chance:.1e}', round(half, 1), round(dbl, 1)])
            print(*rows[-1])
            a = np.exp(-2j * np.pi * ts / P0).sum() - al * np.exp(-2j * np.pi * tb / P0).sum()
            ph = (ts / P0 + np.angle(a) / 2 / np.pi) % 1  # brightest at phase 0
            g = stack.setdefault(f'{mission} {date[:4]}' if mission == 'chandra' else f'{mission} {o}', [np.zeros(10), 0, 0])
            g[0] += np.histogram(ph, 10, (0, 1))[0]
            g[1] += al * len(tb)
            g[2] += net
        ch = [z for m, z in joint if m == 'chandra']
        if ch:  # all Chandra observations at one common period, phases free
            Z, G = sum(ch), np.arange(*q['win'], .05)
            i = Z.argmax()
            rows.append([name, 'chandra', 'all %d summed' % len(ch), '', '', '', '', round(G[i], 2), round(Z[i], 1), q['n'],
                         f'{min(1, 10 ** (chi2.logsf(Z[i], 2 * q["n"] * len(ch)) / np.log(10) + 1.5)):.1e}', '', ''])
            print(*rows[-1])
        for lab, (h, b, net) in stack.items():
            for k in range(10):
                prof.append([name, lab, round(.05 + k / 10, 2), round((h[k] - b / 10) / net * 10, 3), round(np.sqrt(h[k]) / net * 10, 3)])
    for f, head, data in (('measurements.csv', 'source,mission,obsid,date,photons,background,span_s,best_period_s,Z2,harmonics,chance_in_window,Z2_half_period,Z2_double_period', rows),
                          ('profiles.csv', 'source,data,phase,relative_brightness,error', prof)):
        with open(os.path.join(HERE, f), 'w', newline='') as fh:
            w = csv.writer(fh)
            w.writerow(head.split(','))
            w.writerows(data)


if __name__ == '__main__':
    main()
