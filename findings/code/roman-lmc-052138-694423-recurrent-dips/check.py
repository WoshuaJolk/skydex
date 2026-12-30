"""Verify the recurrent dimming of Roman WFI13-048223 from the bundled measured tables."""
from pathlib import Path
import argparse
import csv
import json
import os

for key in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'OMP_NUM_THREADS'):
    os.environ[key] = '1'

import numpy as np
from scipy.optimize import minimize

HERE = Path(__file__).resolve().parent
T0 = 61374.40687719901        # BMJD TDB, selected trial
P0 = 9.84814333040154         # hours, selected trial
EXP = 66.41188 / 3600         # hours
BOUNDS = [(-0.55, 0.55), (-0.80, 0.80), (0.36, 2.40), (0.04, 0.495)]


def read(name):
    with (HERE / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def design(rows, waves=2, quadratic=False):
    """Fitted baselines. Waves have the original search frequency and its harmonics."""
    time = np.array([24 * (float(r['bmjd_tdb']) - T0) for r in rows])
    tag = np.array(['L' if r['visit'] == 'X' else r['visit'] for r in rows])
    band = np.array([v + r['product'].split('_')[3] for v, r in zip(tag, rows)])
    det = np.array([r['product'].split('_')[2] for r in rows])
    basis = [band == b for b in np.unique(band)]
    for code in np.unique(tag):
        m = tag == code
        dt = (time - np.median(time[m])) * m / np.ptp(time[m])
        basis.append(dt)
        if quadratic:
            basis.append(dt**2)
        if code == 'Q':
            basis.extend(m & (det == d) for d in np.unique(det[m])[1:])
    for i in range(1, waves + 1):
        phase = (2 * np.pi * i / P0) * time
        basis.extend([np.cos(phase), np.sin(phase)])
    return time, np.column_stack(basis).astype(float)


def signal(t, pars, shift=0):
    """Exposure-averaged trapezoid and analytic derivatives, folded on the trial."""
    epoch, drift, duration, ramp = pars
    period = P0 + drift / 50
    cycle = np.rint((t - epoch) / period - shift) + shift
    x = t - epoch - cycle * period
    outer = duration / 2
    inner = outer - ramp * duration
    width = ramp * duration
    z = x[:, None] + [outer, inner, -inner, -outer]
    # Boxcar average of the positive part of z and its derivative.
    g = np.clip(z / EXP + 0.5, 0, 1)
    f = np.maximum(0, z - EXP / 2) + (EXP / 2) * g**2
    a, b, c, d = f.T
    h = (a - b - c + d) / width
    a, b, c, d = g.T
    slope = (a - b - c + d) / width
    da, db = a - d, c - b
    d_duration = (0.5 * da + (0.5 - ramp) * db - h * ramp) / width
    d_ramp = (-duration * db - h * duration) / width
    deriv = np.column_stack((-slope, -slope * cycle / 50, d_duration, d_ramp))
    outside = abs(x) >= outer + EXP / 2
    h[outside] = 0
    deriv[outside] = 0
    return h, deriv, cycle, x


def projector(basis, w):
    u, s, _ = np.linalg.svd(w[:, None] * basis, full_matrices=False)
    q = u[:, s > s[0] * 1e-10]

    def orthogonal(a):
        z = a * w
        return z - q @ (q.T @ z)

    return orthogonal


def solve(time, y, proj, w, start):
    z = proj(y)

    def score(v):
        h, g, _, _ = signal(time, v)
        u = proj(h)
        amp = max(0., z @ u / max(1e-12, u @ u))
        delta = z - amp * u
        return -0.5 * amp * (u @ z), -amp * (g.T @ (delta * w))

    out = minimize(score, start, jac=True, bounds=BOUNDS, method='L-BFGS-B',
                   options={'ftol': 1e-10, 'gtol': 1e-6, 'maxiter': 160, 'maxls': 60})
    if not out.success:
        out = minimize(score, out.x, jac=True, bounds=BOUNDS, method='SLSQP',
                       options={'ftol': 1e-9, 'maxiter': 160})
    if not out.success:
        raise ValueError(str(out.message))
    h = signal(time, out.x)[0]
    u = proj(h)
    depth = u @ z / (u @ u)
    return out.x, depth, (z - depth * u) / w, float(-2 * out.fun)


def describe(pars, depth):
    return dict(bmjd_tdb=T0 + pars[0] / 24, spacing_h=P0 + pars[1] / 50,
                duration_min=60 * pars[2], ramp_fraction=pars[3], loss_pct=depth)


def coefficients(y, X, t, w):
    """Conservative conditional scales, allowing correlations within time blocks."""
    left = np.linalg.pinv(w[:, None] * X)
    beta = left @ (w * y)
    residual = w * (y - X @ beta)
    se = np.linalg.norm(left, axis=1) * max(1, 1.4826 * np.median(abs(residual - np.median(residual))))
    for step in (0.25, 0.6, 1.0):
        for offset in (0., 0.5):
            groups = np.unique(np.floor(t / step + offset), return_inverse=True)[1]
            totals = np.array([np.bincount(groups, weights=r * residual) for r in left])
            se = np.maximum(se, np.linalg.norm(totals, axis=1))
    return beta, se


def test(rows, channel='average', waves=2, quadratic=False, draws=0, details=False):
    t, X = design(rows, waves, quadratic)
    val = lambda k: np.array([float(r[k]) if r[k] else np.nan for r in rows])
    y = 0.5 * (val('aperture') + val('profile')) if channel == 'average' else val(channel)
    err = np.clip(val('scatter'), 0.85, 7.0)
    w = 1 / err
    for n in range(3):
        proj = projector(X, w)
        starts = [[0., 0., 1.24, 0.27], [0.12, 0.12, 1.1, 0.18],
                  [-0.12, -0.14, 1.4, 0.40], [0., 0.04, 1.5, 0.48]] if n == 0 else [p]
        p, dep, resid, _ = max((solve(t, y, proj, w, v) for v in starts), key=lambda r: r[3])
        if n < 2:
            w = 1 / (err * np.maximum(1, abs(resid) / (4 * err)))
    result = dict(N=len(y), **describe(p, dep))
    if not details:
        return result
    h, _, cy, offset = signal(t, p)
    prediction = y - resid
    baseline = prediction - dep * h
    between = signal(t, p, 0.5)[0]
    alternating = h * np.where(cy % 2 == 0, 0.5, -0.5)
    beta, se = coefficients(y, np.column_stack((X, h, between, alternating)), t, w)
    result['midway_pct'] = [beta[-2], se[-2]]
    result['even_minus_odd_pct'] = [beta[-1], se[-1]]
    active = np.unique(cy[h > 0]).astype(int)
    events = np.column_stack([h * (cy == k) for k in active])
    beta, se = coefficients(y, np.column_stack((X, events)), t, w)
    result['events'] = []
    mjd = val('mjd_utc')
    for i, k in enumerate(active):
        in_event = events[:, i] > 0
        j = i - len(active)
        mid_bary = result['bmjd_tdb'] + k * result['spacing_h'] / 24
        stamps = val('bmjd_tdb')
        mid_utc = float(mid_bary - np.interp(mid_bary, stamps, stamps - mjd))
        result['events'].append(dict(cycle=int(k), mid_mjd_utc=mid_utc,
                                     used=int(in_event.sum()), half_depth_samples=int((events[:, i] >= 0.5).sum()),
                                     loss_pct=beta[j], se_pct=se[j]))
    # Test the resolved catalog neighbor at exactly the target windows. The
    # broad trend of that star is not necessarily at the target frequency.
    near = (val('near_profile') + val('near_aperture')) * 0.5
    available = np.isfinite(near)
    noedge = t < (p[0] + 0.5 * result['spacing_h'])
    for mask, key in [(available, 'all'), (available & noedge, 'before_last')]:
        add = np.column_stack((X, near, h))[mask]
        beta, se = coefficients(y[mask], add, t[mask], w[mask])
        result['with_neighbor_' + key] = [int(mask.sum()), beta[-1], se[-1]]
    if draws:
        rng = np.random.default_rng(499233)
        draws_data = []
        for j in range(draws):
            length = (0.25, 0.50, 0.90)[j % 3]
            group = np.unique(np.floor(t / length + rng.uniform()), return_inverse=True)[1]
            signs = rng.choice([-1., 1.], group.max() + 1)[group]
            q, d, _, _ = solve(t, prediction + resid * signs, proj, w, p)
            draws_data.append(describe(q, d))
        result['draws'] = draws
        result['central68'] = {key: np.percentile([s[key] for s in draws_data], [16, 84]).tolist()
                               for key in draws_data[0]}
    return result, (offset, baseline - y, -h * dep, w**2), (p, t, X, w, y)


def chart(values):
    """Binned brightness from measured in-band fluxes with the fitted baseline removed."""
    x, observed, fit, weight = values
    data = []
    for group in np.unique(np.floor(x / 0.15)):
        idx = np.floor(x / 0.15) == group
        w = weight[idx]
        obs = observed[idx]
        avg = lambda a: np.average(a[idx], weights=w)
        # Typical independent noise in the bin, inflated by the within-bin scatter if larger.
        inflation = np.sqrt(np.sum(w * (obs - avg(observed))**2) / max(1, idx.sum() - 1))
        error = max(1.0, inflation) / np.sqrt(w.sum())
        data.append(dict(hours=f'{avg(x):.5f}', observed=f'{avg(observed):.5f}',
                         error=f'{error:.5f}', fitted=f'{avg(fit):.5f}', count=int(idx.sum())))
    return data


def pointing(rows, pars):
    """Fixed-shape sensitivity to guide choices, jitter and detector position."""
    guide = {r['product']: r for r in read('guide.csv')}
    hdr = [guide[r['product']] for r in rows]
    text = lambda key: np.array([r[key] for r in hdr])
    major = text('major_mas').astype(float)
    minor = text('minor_mas').astype(float)
    usable = (text('engineering') == 'OK') & (text('status') == 'GUIDESTAR')
    quality = usable & (major > 0) & (minor > 0) & (major <= 15)
    output = dict(total=len(rows), pmap=np.unique(text('pmap')).tolist(),
                  zero_major=int((major == 0).sum()), non_guide=int((~usable).sum()))
    output['restricted'] = test([r for r, use in zip(rows, quality) if use])
    for tag in ('L', 'E', 'Q'):
        keep = np.array([r['visit'] == tag for r in rows])
        sub = [r for r, k in zip(rows, keep) if k]
        t, X = design(sub)
        h = signal(t, pars)[0]
        y = np.array([0.5 * (float(r['profile']) + float(r['aperture'])) for r in sub])
        w = 1 / np.clip(np.array([float(r['scatter']) for r in sub]), 0.85, 7.0)
        stars = text('guide')[keep]
        cov = [major[keep], minor[keep], major[keep] == 0, minor[keep] == 0]
        cov.extend(stars == g for g in np.unique(stars)[1:])
        if tag != 'Q':
            for key in ('x', 'y'):
                coord = text(key)[keep].astype(float)
                cov.extend([coord - coord.mean(), np.sin(2 * np.pi * coord), np.cos(2 * np.pi * coord)])
        s = np.column_stack(cov)
        extra = np.column_stack((X, s))
        output[tag] = dict(n=len(t), guides=len(np.unique(stars)),
                           shared_guides=len(set(stars[h > 0.5]) & set(stars[h == 0])))
        for name, design_matrix, mask in [('original', X, np.ones(len(t), dtype=bool)),
                                          ('guide_terms', extra, np.ones(len(t), dtype=bool)),
                                          ('guide_terms_restricted', extra, quality[keep])]:
            B, hw, ww = design_matrix[mask], h[mask], w[mask]
            projection = projector(B, ww)(hw)
            power = float(projection @ projection)
            if power < 1e-6:
                output[tag][name] = None
                continue
            depth, se = coefficients(y[mask], np.column_stack((B, hw)), t[mask], ww)
            output[tag][name] = dict(n=int(mask.sum()), loss_pct=depth[-1], se_pct=se[-1],
                                      residual_weight=power)
    return output


def images():
    """Compare matched exposures after per-pair normalization by the field stars."""
    field = read('field.csv')
    rows = read('images.csv')
    if len(rows) != 48 or len({r['product'] for r in rows}) != 48:
        raise ValueError('Repeated or missing image')
    for a, b in zip(rows[::2], rows[1::2]):
        if (a['dip'], a['pair'], a['role'], b['role']) != (b['dip'], b['pair'], 'in', 'out'):
            raise ValueError('Unmatched image')
    star = np.array([r['guide'] for r in rows])
    same = star[::2] == star[1::2]
    dip = np.array([int(r['dip']) for r in rows[::2]])
    output = dict(pairs=len(dip), same_guide=int(same.sum()),
                  flagged25=sum(int(r['masked25']) for r in rows))

    def summarize(x):
        z = x[np.isfinite(x)]
        return dict(n=len(z), dim=int((z > 0).sum()), loss_pct=z.mean(), se_pct=z.std(ddof=1) / np.sqrt(len(z)))

    def ratio(key):
        values = np.array([float(r[key]) if r[key] else np.nan for r in rows])
        return values[::2] / values[1::2]

    for k in ('ap_', 'alt_'):
        peers = np.column_stack([ratio(k + f['key']) for f in field[3:]])
        scale = np.nanmedian(peers, axis=1)
        if np.min(np.isfinite(peers).sum(axis=1)) < 40:
            raise ValueError('Insufficient controls')
        loss = 100 * (1 - ratio(k + 'target') / scale)
        output[k + 'target'] = summarize(loss)
        if k == 'alt_':
            continue
        output['same_guide_only'] = summarize(loss[same])
        output['core135'] = summarize(100 * (1 - ratio('core135') / scale))
        close = 100 * (1 - ratio(k + 'close') / scale)
        scope = 100 * (1 - ratio(k + 'scope') / scale)
        output['target_by_dip'] = [summarize(loss[dip == d]) for d in (1, 2, 3)]
        output['scope_by_dip'] = [summarize(scope[dip == d]) for d in (1, 2, 3)]
        output['overlapping_close_aperture'] = summarize(close)
        output['target_first_two'] = summarize(loss[dip < 3])
        # Each control receives the median normalization of all the others.
        ref = []
        for j, value in enumerate(peers.T):
            if np.isfinite(value).sum() >= 20:
                zero = np.nanmedian(np.delete(peers, j, axis=1), axis=1)
                ref.append(np.nanmean(100 * (1 - value / zero)))
        output['peers'] = dict(eligible=len(ref), deeper=int((np.asarray(ref) >= np.mean(loss)).sum()),
                               maximum_pct=max(ref))
    fitted = []
    for row in rows:
        a, b, c, u, v = [float(row[k]) for k in ('g11', 'g12', 'g22', 'b1', 'b2')]
        if min(a, c, a * c - b * b) <= 0:
            raise ValueError('Degenerate profile overlap')
        fitted.append(np.linalg.solve([[a, b], [b, c]], [u, v]))
    for key, flux in zip(('component_primary', 'component_NE'), np.array(fitted).T):
        output[key] = summarize(100 * (flux[1::2] - flux[::2]) / np.mean(flux[1::2]))
    return output


def evaluate(draws=384):
    allrows = read('light.csv')
    rows = [r for r in allrows if int(r['flags']) == 0]
    if len(allrows) != 1346 or len(rows) != 1333 or len({r['product'] for r in allrows}) != len(allrows):
        raise ValueError('Unexpected input or flag counts')
    main, folded, fit = test(rows, draws=draws, details=True)
    output = dict(main=main)
    for channel in ('profile', 'aperture'):
        output[channel] = test(rows, channel=channel)
    output['listed_only'] = test([r for r in rows if r['visit'] != 'X'])
    output['listed_F146_series'] = test([r for r in rows if r['visit'] in ('E', 'L')])
    output['including_disagreements'] = test([r for r in allrows if int(r['flags']) in (0, 512)])
    output['without_edge_visit'] = test([r for r in rows if r['visit'] != 'E'])
    output['quadratic'] = test(rows, quadratic=True)
    output['no_waves'] = test(rows, waves=0)
    output['three_waves'] = test(rows, waves=3)
    output['pointing'] = pointing(rows, fit[0])
    output['images'] = images()
    return output, chart(folded)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--draws', type=int, default=384, help='Sign-flip refits, set to zero for a quick check')
    cli.add_argument('--chart', type=Path, help='Write the measured chart table here')
    args = cli.parse_args()
    if not 0 <= args.draws <= 10000:
        cli.error('Choose between 0 and 10000 draws')
    results, points = evaluate(args.draws)
    if args.chart:
        with args.chart.open('w', encoding='utf8', newline='') as f:
            stream = csv.DictWriter(f, fieldnames=list(points[0]), lineterminator='\n')
            stream.writeheader()
            stream.writerows(points)
    print(json.dumps(results, indent=2, allow_nan=False))


if __name__ == '__main__':
    main()
