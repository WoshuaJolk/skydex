"""Gaia DR4 test of the halved periods. Reads stars.csv, gaia_epochs.csv, control_stars.csv, gaia_control_epochs.csv, gaia_second_entry_011103.csv; writes gaia_results.csv and gaia_control_results.csv.
The period and mid-eclipse time come from OGLE-IV I band; nothing is fitted to the Gaia points.
Everything is measured in cycles of HALF the period OGLE lists, for the new stars and for the ordinary pairs alike. Even and odd cycles are the two eclipses that OGLE's period needs.
Loss: 1 - (faintest Gaia flux within 0.035 cycle of mid-eclipse) / (light just beside the dip: median flux 0.12 to 0.25 cycle away, on the fainter side).
loss_sum_median: the same with the median point in the window instead of the faintest one.
Error of the sum: the star's own scatter outside eclipse applied to the light left in each eclipse, the Gaia error, and the error of the level beside the dip
(1.25 x scatter / sqrt(number of points beside the dip) x light left in both eclipses).
Scatter: 1.48 x the median absolute deviation outside eclipse after removing a smooth curve (points beyond 4 sigma left out of the fit)."""
import numpy as np, pandas as pd, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
def times(t):                      # Gaia barycentric TCB -> barycentric TDB -> UTC, to match OGLE's heliocentric UTC days within a few seconds
    t = t - 1.550519768e-8 * (t - 2443144.5); return t - 69.18 / 86400
def scatter(F, c, out):            # smooth curve in the full (listed) period, so that two unlike halves are allowed
    x = np.pi * c; A = np.c_[np.ones(len(x)), np.cos(x), np.sin(x), np.cos(2 * x), np.sin(2 * x)]; w = out.copy()
    for _ in range(3):
        k = np.linalg.lstsq(A[w], F[w], rcond=None)[0]; r = F / (A @ k) - 1; s = 1.4826 * np.median(np.abs(r[w])); w = out & (np.abs(r) < 4 * s)
    return s
def beside(F, p, out):             # light just beside the dip, and the number of points it rests on
    return min([(np.median(v), len(v)) for v in (F[(z * p > .12) & (z * p < .25)] for z in (-1, 1)) if len(v) >= 3] or [(np.median(F[out]), int(out.sum()))])
def one(g, half, t0, rng):
    c = (times(g.t_bjd_tcb.values) - t0) / half; n = np.floor(c + .5); p = c - n; F = g.g_flux.values; out = np.abs(p) > .15
    ref, m = beside(F, p, out); F = F / ref; e = g.g_flux_error.values / ref; s = scatter(F, c, out) if out.sum() >= 15 else np.nan; L = []
    for k in (0, 1):
        j = np.flatnonzero((np.abs(p) < .035) & (n % 2 == k)); i = j[np.argmin(F[j])] if len(j) else None
        L.append((len(j), 1 - F[i], np.hypot(F[i] * s, e[i]), 1 - np.median(F[j])) if i is not None else (0, np.nan, np.nan, np.nan))
    a, b = L; h = []; er = 1.2533 * s / m ** .5 * (2 - a[1] - b[1])
    for z in rng.uniform(.12, .88, 1000):
        q = np.abs((c + z + .5) % 1 - .5) < .035
        if q.any(): h.append(1 - F[q].min() > .5)
    return dict(n_gaia=len(F), n_even=a[0], n_odd=b[0], loss_even=a[1], loss_odd=b[1], loss_sum=a[1] + b[1], loss_sum_err=np.sqrt(a[2] ** 2 + b[2] ** 2 + er ** 2), loss_sum_median=a[3] + b[3], n_beside=m, n_outside=int(out.sum()), scatter_outside=s, gaia_error=np.median(e[out] / F[out]), outside_phase_over_half=np.mean(h) if h else np.nan)
def main():
    rng = np.random.default_rng(1); S = pd.read_csv(D + 'stars.csv', dtype={'gaia_dr4': str}); G = pd.read_csv(D + 'gaia_epochs.csv'); K = pd.read_csv(D + 'control_stars.csv', dtype={'gaia_dr4': str}); H = pd.read_csv(D + 'gaia_control_epochs.csv')
    R = pd.DataFrame([dict(id=r.id, group=r.group, **(one(g, r.period_d, r.mid_eclipse_hjd_utc, rng) if len(g := G[G.id == r.id]) else dict(n_gaia=0, n_even=0, n_odd=0))) for r in S.itertuples()]); R['sigma_above_1'] = (R.loss_sum - 1) / R.loss_sum_err
    Q = pd.DataFrame([dict(id=r.id, group=r.set, **one(H[H.id == r.id], r.ogle_period_d / 2, r.primary_eclipse_hjd_utc, rng)) for r in K.itertuples()]); Q['sigma_above_1'] = (Q.loss_sum - 1) / Q.loss_sum_err
    R.round(4).to_csv(D + 'gaia_results.csv', index=False); Q.round(4).to_csv(D + 'gaia_control_results.csv', index=False); pd.set_option('display.width', 260); pd.set_option('display.max_columns', 30); pd.set_option('display.max_rows', 200); print(pd.concat([R, Q]).round(3).to_string(index=False))
    pc = lambda v: f'{100 * v.min():.1f} to {100 * v.max():.1f}%, median {100 * v.median():.1f}%'
    for name in ('candidate', 'apart', 'known'):
        c = R[R.group == name]; b = c[c.loss_sum.notna()]; u = c[c.loss_sum.isna() & (c.n_even + c.n_odd > 0)]; f = c[c.n_outside >= 40]; print(f'\n{name}: {len(c)} stars; both eclipses caught: {len(b)}; one only: {len(u)}')
        if len(b): print(f'  light sum {b.loss_sum.min():.2f} to {b.loss_sum.max():.2f} (median point instead of the faintest: {b.loss_sum_median.min():.2f} to {b.loss_sum_median.max():.2f}); above 1 by 3 sigma: {(b.sigma_above_1 > 3).sum()}; not: {", ".join(f"{x.id[5:]} {x.sigma_above_1:.1f} sigma" for x in b[b.sigma_above_1 <= 3].itertuples())}; eclipses resting on one visit: {((b.n_even == 1) | (b.n_odd == 1)).sum()} stars')
        if len(u): print(f'  one eclipse only: loss {u[["loss_even", "loss_odd"]].max(axis=1).min():.2f} to {u[["loss_even", "loss_odd"]].max(axis=1).max():.2f} ({", ".join(u.id.str[5:])})')
        if len(f): print(f'  scatter outside eclipse ({len(f)} stars with 40 or more points there): {pc(f.scatter_outside)}; {(f.scatter_outside / f.gaia_error).min():.1f} to {(f.scatter_outside / f.gaia_error).max():.1f} times the Gaia error')
    v = R[(R.group == 'candidate') & (R.n_even + R.n_odd > 0)]; print(f'\nshare of 1,000 random phases OUTSIDE eclipse at which the same Gaia points drop by more than half: highest {v.outside_phase_over_half.max():.4f} ({len(v)} candidates)')
    for name, d in Q.groupby('group'): b = d[d.loss_sum.notna()]; print(f'{name}: {len(d)}; both eclipses caught: {len(b)}, light sum {b.loss_sum.min():.2f} to {b.loss_sum.max():.2f}, median {b.loss_sum.median():.2f}, above 1: {(b.loss_sum > 1).sum()}; scatter {pc(d.scatter_outside)}')
    # Gaia DR4 lists OGLE-GD-ECL-011103 twice. The visits of the second entry (5 or more CCDs; its one-CCD visits are fragments of visits of the first entry), on the same ephemeris:
    Z = pd.read_csv(D + 'gaia_second_entry_011103.csv'); a = S[S.id == 'OGLE-GD-ECL-011103'].iloc[0]; Z = Z[Z.n_ccd >= 5]; x = one(Z, a.period_d, a.mid_eclipse_hjd_utc, rng); f = G[G.id == a.id]; gap = np.abs(f.t_bjd_tcb.values[:, None] - Z.t_bjd_tcb.values[None]).min(axis=0) * 86400
    print(f'\nsecond Gaia entry at OGLE-GD-ECL-011103: {len(Z)} visits, median flux {Z.g_flux.median():.0f} (first entry {f.g_flux.median():.0f}); eclipses {x["loss_even"]:.2f} + {x["loss_odd"]:.2f} = {x["loss_sum"]:.2f} ({x["n_even"]} + {x["n_odd"]} visits); visits shared with the first entry: {(gap < 60).sum()}')
if __name__ == '__main__': main()
