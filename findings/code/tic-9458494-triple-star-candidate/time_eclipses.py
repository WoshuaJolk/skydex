#!/usr/bin/env python3
"""
Standalone check of the eclipse timing of TIC 9458494 (or any eclipsing star).

Written to be read top to bottom like a notebook. It uses only numpy, scipy,
astropy and (optionally) matplotlib, and the public TESScut service at MAST.
It shares no code with the analysis behind the paper.

What it does, in plain words
  1. Downloads a small 11x11-pixel "postage stamp" movie of the star for each
     TESS sector (one sector = about 27 days of images).
  2. Adds up the light in the few pixels around the star for every image
     (aperture photometry) and subtracts the sky background.
  3. Removes slow drifts and the 0.35-day flicker of a neighbouring star
     (a contact binary 42 arcsec away that leaks into the same pixels).
  4. For every eclipse, slides a symmetric dip-shaped template in time and
     records where it fits best: that is the measured mid-eclipse time.
  5. Compares each measured time with a constant-period clock
     ("O-C" = observed minus calculated, in minutes) and prints the mean
     per sector.

What you should see for TIC 9458494 (defaults)
  sector 5 and 32 close to zero, sector 98 a few minutes LATE (positive),
  sector 109 about 6 to 8 minutes EARLY (negative), sector 110 about 3 minutes
  early. Sector 98 minus sector 109 should be 10 to 15 minutes. A star with a
  constant period gives sector means within a few minutes of zero (try the
  comparison star below).

Usage (run from any folder; data are downloaded into a "data" folder next to this script)
  python3 time_eclipses.py                      # TIC 9458494, sectors 5 32 98 109 110
  python3 time_eclipses.py --no-cb              # same without removing the neighbour
  python3 time_eclipses.py --ra 76.66171089 --dec -8.92530994 --period 6.528276 \
      --t0 3291.85636 --dur 0.1805 --sectors 5 32 98 109 --no-cb --name TIC43727232
                                                # a comparison star (constant period)
The script is tuned for TIC 9458494. In crowded fields it can pick the wrong star; if the printed
eclipse depth of a comparison star changes a lot from sector to sector, do not trust that run.

Times are BTJD = BJD_TDB - 2457000, exactly as given in the TESScut files.
No barycentric correction is applied here: the files already contain it.
"""
import argparse, io, json, os, sys, urllib.request, zipfile
import numpy as np
from astropy.io import fits
from astropy.timeseries import LombScargle
from scipy.interpolate import BSpline

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument('--ra', type=float, default=73.779993)         # TIC 9458494, degrees
p.add_argument('--dec', type=float, default=-11.282444)
p.add_argument('--period', type=float, default=6.0452442)     # days, reference clock (paper, Section 3.2)
p.add_argument('--t0', type=float, default=4022.626774)       # BTJD of a mid-eclipse (cycle 0)
p.add_argument('--dur', type=float, default=0.1454)           # full eclipse duration, days (3.49 h)
p.add_argument('--sectors', type=int, nargs='+', default=[5, 32, 98, 109, 110])
p.add_argument('--radius', type=float, default=1.6)           # aperture radius, pixels
p.add_argument('--no-cb', action='store_true', help='do not remove the neighbour\'s 0.35 d signal')
p.add_argument('--name', default='TIC9458494')
p.add_argument('--data', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data'))
p.add_argument('--plot', action='store_true')
a = p.parse_args()
os.makedirs(a.data, exist_ok=True)
MIN = 1440.0


# ---------------------------------------------------------------- 1. download
def cutout(sector):
    """Return (time, flux cube, background-flag) for one sector from TESScut."""
    path = os.path.join(a.data, f'{a.name}_s{sector:04d}_11x11.fits')
    if not os.path.exists(path):
        url = ('https://mast.stsci.edu/tesscut/api/v0.1/astrocut?'
               f'ra={a.ra}&dec={a.dec}&y=11&x=11&sector={sector}')
        print(f'  downloading sector {sector} ...', flush=True)
        raw = urllib.request.urlopen(url, timeout=600).read()
        z = zipfile.ZipFile(io.BytesIO(raw))
        open(path, 'wb').write(z.read(z.namelist()[0]))
    d = fits.open(path)[1].data
    ok = (d['QUALITY'] == 0) & np.isfinite(d['TIME']) & np.isfinite(d['FLUX']).all(axis=(1, 2))
    return d['TIME'][ok].astype(float), d['FLUX'][ok].astype(float)


# -------------------------------------------------------------- 2. photometry
def photometry(t, cube):
    med = np.median(cube, axis=0)
    yy, xx = np.mgrid[:11, :11]
    near = np.hypot(yy - 5, xx - 5) <= 2.0
    y0, x0 = np.unravel_index(np.argmax(np.where(near, med, -np.inf)), med.shape)
    w = np.hypot(yy - y0, xx - x0) <= 1.5                       # centroid of the star
    sky0 = np.percentile(med, 20)
    cy = ((med - sky0) * yy)[w].sum() / (med - sky0)[w].sum()
    cx = ((med - sky0) * xx)[w].sum() / (med - sky0)[w].sum()
    r = np.hypot(yy - cy, xx - cx)
    ap = r <= a.radius
    far = r > 3.5
    skypix = far & (med <= np.percentile(med[far], 40))         # faintest far pixels
    sky = np.median(cube[:, skypix], axis=1)
    f = (cube[:, ap] - sky[:, None]).sum(axis=1)
    good = np.abs(sky - np.median(sky)) < 6 * 1.4826 * np.median(np.abs(sky - np.median(sky))) + 30
    return t[good], f[good] / np.median(f[good])


# ------------------------------------------------ 3. trend + neighbour removal
def in_eclipse(t, pad):
    ph = ((t - a.t0) / a.period + 0.5) % 1 - 0.5
    return np.abs(ph) * a.period < a.dur / 2 + pad


def find_cb_period(t, f):
    """Strongest short period in the out-of-eclipse light (the neighbour)."""
    m = ~in_eclipse(t, 0.04)
    y = f[m] - np.median(f[m])
    fr = np.linspace(1 / 0.6, 1 / 0.12, 60000)
    pw = LombScargle(t[m], y).power(fr)
    return 2.0 / fr[np.argmax(pw)]      # a contact binary's light repeats twice per orbit


def detrend(t, f, pcb):
    """Divide out a smooth trend and subtract harmonics of the neighbour, per data segment."""
    out = np.full_like(f, np.nan)
    edges = np.r_[0, np.where(np.diff(t) > 0.5)[0] + 1, len(t)]
    for i, j in zip(edges[:-1], edges[1:]):
        ts, fs = t[i:j], f[i:j]
        if j - i < 50 or ts[-1] - ts[0] < 1.5:
            continue
        nk = max(1, int((ts[-1] - ts[0]) / 1.2))
        kn = np.r_[[ts[0]] * 4, np.linspace(ts[0], ts[-1], nk + 1)[1:-1], [ts[-1]] * 4]
        A = [BSpline.design_matrix(ts, kn, 3).toarray()]
        nharm = 0 if pcb is None else 6
        for h in range(1, nharm + 1):
            A += [np.cos(2 * np.pi * h * ts / pcb)[:, None], np.sin(2 * np.pi * h * ts / pcb)[:, None]]
        A = np.hstack(A)
        nb = A.shape[1] - 2 * nharm
        use = ~in_eclipse(ts, 0.035)
        for _ in range(4):
            c = np.linalg.lstsq(A[use], fs[use], rcond=None)[0]
            res = fs - A @ c
            s = 1.4826 * np.median(np.abs(res[use]))
            use = ~in_eclipse(ts, 0.035) & (np.abs(res) < 4 * s)
        trend = A[:, :nb] @ c[:nb]
        out[i:j] = (fs - A[:, nb:] @ c[nb:]) / trend
    return out


# ------------------------------------------------------------------ 4. timing
def trapezoid(x):
    """Crude symmetric first-guess shape: 1 at the centre, 0 outside the eclipse."""
    h = a.dur / 2
    return np.clip((h - np.abs(x)) / (0.45 * h), 0, 1)


def smear(shape, cadence):
    """Average a shape over the exposure time (30, 10 or 3.3 minutes)."""
    off = np.linspace(-cadence / 2, cadence / 2, 7)
    return lambda x: np.mean([shape(x + o) for o in off], axis=0)


def time_one(t, f, tc0, shape):
    """Scan the template in time; return best mid-time, 1-sigma error, depth, reduced chi2."""
    w = np.abs(t - tc0) < 0.30
    tt, ff = t[w], f[w]
    inside = np.abs(tt - tc0) < a.dur / 2
    if inside.sum() < 6 or (tt[inside] < tc0).sum() < 3 or (tt[inside] > tc0).sum() < 3:
        return None
    span = tt[inside].max() - tt[inside].min()
    gaps = np.diff(tt[inside]).max()
    if span < 0.8 * a.dur or gaps > 0.25 * a.dur:
        return None                                              # eclipse not well covered
    if (tt < tc0 - a.dur / 2).sum() < 5 or (tt > tc0 + a.dur / 2).sum() < 5:
        return None                                              # no baseline on one side
    grid = tc0 + np.arange(-45, 45.01, 0.25) / MIN
    chi = np.empty(len(grid)); dep = np.empty(len(grid))
    for k, tc in enumerate(grid):
        A = np.c_[np.ones_like(tt), tt - tc0, -shape(tt - tc)]
        c, *_ = np.linalg.lstsq(A, ff, rcond=None)
        chi[k] = ((ff - A @ c) ** 2).sum(); dep[k] = c[2]
    k = int(np.argmin(chi))
    if k < 2 or k > len(grid) - 3:
        return None
    sig2 = chi[k] / (len(tt) - 4)
    # parabola through the chi2 curve around the minimum; error where chi2 rises by sig2
    sel = slice(max(0, k - 12), min(len(grid), k + 13))
    c2, c1, c0 = np.polyfit((grid[sel] - grid[k]) * MIN, chi[sel] / sig2, 2)
    if c2 <= 0:
        return None
    return grid[k] + (-c1 / (2 * c2)) / MIN, 1 / np.sqrt(c2), dep[k], sig2


SPAN = {}          # first and last usable time stamp of each sector (BTJD)


def run_sector(sec, shape_fn, pcb):
    t, cube = cutout(sec)
    t, f = photometry(t, cube)
    f = detrend(t, f, pcb)
    m = np.isfinite(f)
    t, f = t[m], f[m]
    cad = np.median(np.diff(t))
    shape = smear(shape_fn, cad)
    rows = []
    for E in range(int(np.floor((t[0] - a.t0) / a.period)), int(np.ceil((t[-1] - a.t0) / a.period)) + 1):
        tc0 = a.t0 + E * a.period
        r = time_one(t, f, tc0, shape)
        if r:
            rows.append((sec, E, r[0], r[1], r[2], np.sqrt(r[3])))
    SPAN[str(sec)] = [float(t[0]), float(t[-1])]
    return t, f, rows


def main():
    print(f'{a.name}: reference clock T = {a.t0} + {a.period} E (BTJD)')
    pcb = None
    if not a.no_cb:
        # measure the neighbour's period from the best-sampled sector available
        s = max(a.sectors)
        t, cube = cutout(s); t, f = photometry(t, cube)
        pcb = find_cb_period(t, f)
        print(f'neighbour period measured from sector {s}: {pcb:.5f} d (expected about 0.353 d)')
    # pass 1: trapezoid template
    data = {s: run_sector(s, trapezoid, pcb) for s in a.sectors}
    # pass 2: build a symmetric template from the data themselves (fast-cadence sectors)
    xs, ys = [], []
    for s, (t, f, rows) in data.items():
        if np.median(np.diff(t)) * MIN > 5:
            continue
        for (_, E, tc, e, d, _) in rows:
            w = np.abs(t - tc) < 0.2
            base = np.median(f[w & (np.abs(t - tc) > a.dur / 2 + 0.01)])
            xs.append(np.abs(t[w] - tc)); ys.append(1 - f[w] / base)
    if xs:
        xs, ys = np.concatenate(xs), np.concatenate(ys)
        b = np.arange(0, 0.2, 4 / MIN)
        prof = np.array([np.median(ys[(xs >= lo) & (xs < lo + 4 / MIN)]) for lo in b])
        prof = prof - np.median(prof[b > a.dur / 2 + 0.015]); prof /= prof[0]
        prof[b > a.dur / 2 + 0.01] = 0
        template = lambda x: np.interp(np.abs(x), b + 2 / MIN, prof, left=prof[0], right=0.0)
        data = {s: run_sector(s, template, pcb) for s in a.sectors}
    rows = [r for s in a.sectors for r in data[s][2]]
    if not rows:
        sys.exit('no eclipses timed')
    R = np.array(rows)
    oc = (R[:, 2] - (a.t0 + R[:, 1] * a.period)) * MIN
    print('\nsector epoch   T_mid(BTJD)   err(min)  O-C(min)  depth')
    for r, o in zip(R, oc):
        print(f'{int(r[0]):5d} {int(r[1]):6d} {r[2]:13.5f} {r[3]:8.2f} {o:9.2f}  {r[4]:.4f}')
    print('\nsector  n   mean O-C (min)   error   scatter')
    summary = {}
    for s in a.sectors:
        m = R[:, 0] == s
        if m.sum() == 0:
            print(f'{s:5d}   0   (no eclipse could be timed)'); continue
        wgt = 1 / R[m, 3] ** 2
        mean = (oc[m] * wgt).sum() / wgt.sum()
        err = 1 / np.sqrt(wgt.sum())
        sc = oc[m].std(ddof=1) if m.sum() > 1 else float('nan')
        if m.sum() > 1:
            err = max(err, sc / np.sqrt(m.sum()))                # do not trust errors below the scatter
        summary[str(s)] = dict(n=int(m.sum()), mean_min=float(mean), err_min=float(err), scatter_min=float(sc))
        print(f'{s:5d} {m.sum():3d} {mean:12.2f} {err:10.2f} {sc:9.2f}')
    # Test of a constant period that does not rely on the per-eclipse error bars (they are often too
    # small because of star spots and leftover neighbour light): fit a straight line to the SECTOR MEANS,
    # whose errors already include the scatter seen inside each sector.
    ss = [s for s in a.sectors if str(s) in summary]
    xm = np.array([R[R[:, 0] == s, 1].mean() for s in ss]); ym = np.array([summary[str(s)]['mean_min'] for s in ss])
    em = np.array([summary[str(s)]['err_min'] for s in ss])
    A = np.c_[np.ones(len(ss)), xm]; w = 1 / em ** 2
    c = np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (w * ym))
    chi2 = float((w * (ym - A @ c) ** 2).sum()); dof = len(ss) - 2
    worst = float(np.abs(ym - A @ c).max())
    print(f'\nconstant-period test on the {len(ss)} sector means: chi2 = {chi2:.1f} for {dof} degrees of freedom; '
          f'largest departure {worst:.1f} min')
    if dof > 0:
        verdict = ('a constant period FITS these sector means' if chi2 < 3 * dof + 4 else
                   'a constant period does NOT fit these sector means')
        print(f'  -> {verdict} (rule of thumb: chi2 up to about {3 * dof + 4} is unremarkable for {dof} degrees of freedom)')
    if '98' in summary and '109' in summary:
        d = summary['98']['mean_min'] - summary['109']['mean_min']
        e = np.hypot(summary['98']['err_min'], summary['109']['err_min'])
        print(f'sector 98 minus sector 109: {d:.1f} +- {e:.1f} min')
        summary['s98_minus_s109'] = [float(d), float(e)]
    out = dict(name=a.name, ra=a.ra, dec=a.dec, period_ref=a.period, t0_ref=a.t0, cb_period=pcb,
               aperture_px=a.radius, sectors=summary, sector_span_btjd=SPAN, sector_mean_chi2=chi2, sector_mean_dof=dof,
               times=[dict(sector=int(r[0]), epoch=int(r[1]), t_mid=float(r[2]), err_min=float(r[3]),
                           oc_min=float(o), depth=float(r[4])) for r, o in zip(R, oc)])
    tag = '' if not a.no_cb else '_nocb'
    json.dump(out, open(os.path.join(os.path.dirname(a.data.rstrip('/')), f'result_{a.name}{tag}.json'), 'w'), indent=1)
    if a.plot:
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.errorbar(R[:, 2], oc, R[:, 3], fmt='o', ms=4, color='k')
        ax.axhline(0, color='0.6'); ax.set_xlabel('BTJD (BJD_TDB - 2457000)'); ax.set_ylabel('O - C (minutes)')
        ax.set_title(f'{a.name}: eclipse times against a constant period')
        fig.tight_layout(); fig.savefig(os.path.join(os.path.dirname(a.data.rstrip("/")), f'oc_{a.name}{tag}.png'), dpi=130)


if __name__ == '__main__':
    main()
