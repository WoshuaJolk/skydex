"""measure_ogle.py FOLDER: the same test in OGLE's own light curves. FOLDER holds files named <OGLE id>.<series>.dat with series I4, V4 (OGLE-IV) and I3 (OGLE-III),
copied from phot_ogle4 and phot_ogle3 of the OGLE Collection of Variable Stars (not attached here). Writes ogle_results.csv.
measure_ogle.py FOLDER control: the test on ordinary pairs instead. Reads control_stretched.csv (names, OGLE periods and epochs), writes control_stretched_results.csv.
Loss: 1 - (mean flux within 0.025 cycle of mid-eclipse; 0.03 for V4 and I3, which have few points) / (light just beside the dip: median flux 0.12 to 0.25 cycle away, fainter side).
A cycle is HALF the period OGLE lists, for all stars. Even and odd cycles are the two eclipses that OGLE's period needs. These are means over a V-shaped dip, so the true loss at mid-eclipse is larger.
Error of the sum: scatter of the points in each dip / sqrt(their number), and the error of the level beside the dip (1.25 x scatter there / sqrt(number) x light left in both dips).
I3 was taken about 10 to 20 years before most of the OGLE-IV points, so one phase shift per star is first fitted to all points together (even and odd not told apart)."""
import numpy as np, pandas as pd, os, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'
def load(p):
    d = np.loadtxt(p, ndmin=2); d = d[(d[:, 1] < 24) & (d[:, 2] < .5)]; return d[:, 0] + (2450000 if d[0, 0] < 2400000 else 0), 10 ** (-.4 * (d[:, 1] - np.median(d[:, 1])))
def shift(c, F):
    b = (9e9, 0)
    for s in np.arange(-.12, .1201, .005):
        p = (c - s + .5) % 1 - .5; A = np.c_[np.ones(len(p)), np.exp(-.5 * (p / .046) ** 2)]; k, *_ = np.linalg.lstsq(A, F, rcond=None); b = min(b, (float(np.abs(F - A @ k).sum()), float(s)))
    return b[1]
def one(t, F, t0, half, core=.025, fit_shift=False):
    c = (t - t0) / half; s = shift(c, F) if fit_shift else 0; c = c - s; n = np.floor(c + .5); q = c - n; o = np.abs(q) > .15
    if o.sum() < 3: return None
    side = [F[(z * q > .12) & (z * q < .25)] for z in (-1, 1)]; ref, v = min([(np.median(v), v) for v in side if len(v) >= 3] or [(np.median(F[o]), F[o])], key=lambda x: x[0]); sr = 1.2533 * 1.4826 * np.median(np.abs(v / ref - 1)) / len(v) ** .5; F = F / ref; w = np.abs(q) < core; L = []
    for k in (0, 1):
        f = F[w & (n % 2 == k)]; L += [len(f), 1 - f.mean() if len(f) else np.nan, f.std(ddof=1) / len(f) ** .5 if len(f) > 1 else np.nan]
    return dict(n=len(F), shift=s, n_even=L[0], n_odd=L[3], loss_even=L[1], loss_odd=L[4], loss_sum=L[1] + L[4], loss_sum_err=np.sqrt(L[2] ** 2 + L[5] ** 2 + (sr * (2 - L[1] - L[4])) ** 2), brightest_mag=2.5 * np.log10(F.max() / np.median(F[o])))
def main():
    S = pd.read_csv(D + 'stars.csv'); R = []
    for r in S.itertuples():
        for b in ('I4', 'V4', 'I3'):
            p = os.path.join(sys.argv[1], f'{r.id}.{b}.dat')
            if not os.path.exists(p): continue
            x = one(*load(p), r.mid_eclipse_hjd_utc, r.period_d, .025 if b == 'I4' else .03, b == 'I3')
            if x: R.append(dict(id=r.id, group=r.group, series=b, **x))
    R = pd.DataFrame(R); R.round(4).to_csv(D + 'ogle_results.csv', index=False); pd.set_option('display.width', 220); pd.set_option('display.max_rows', 200); print(R[(R.series != 'V4') | R.loss_sum.notna()].drop(columns='group').round(3).to_string(index=False))
    x = R[(R.series == 'I4') & (R.group == 'candidate')]; z = (x.loss_sum - 1) / x.loss_sum_err; print(f'\nOGLE-IV I, candidates: {len(x)}, light sums {x.loss_sum.min():.2f} to {x.loss_sum.max():.2f}; above 1 by 2 sigma: {(z > 2).sum()}, by 3 sigma: {(z > 3).sum()} (not: {", ".join(x.id[z <= 3])}); even and odd differ by at most {(x.loss_even - x.loss_odd).abs().max():.2f}'); print('brightest single point above the usual level, mag:', x.set_index('id').brightest_mag.sort_values().tail(6).round(2).to_dict())
def control():
    K = pd.read_csv(D + 'control_stretched.csv', dtype={'gaia_dr4': str}); R = []
    for r in K.itertuples():
        x = one(*load(os.path.join(sys.argv[1], f'{r.id}.I4.dat')), r.primary_eclipse_hjd_utc, r.ogle_period_d / 2)
        if x and min(x['n_even'], x['n_odd']) >= 3: R.append(dict(id=r.id, set=r.set, ogle_type=r.ogle_type, gaia_table_sum=r.gaia_table_sum, **{k: x[k] for k in ('n', 'n_even', 'n_odd', 'loss_even', 'loss_odd', 'loss_sum', 'loss_sum_err')}))
    R = pd.DataFrame(R); R['sigma_above_1'] = (R.loss_sum - 1) / R.loss_sum_err; R.round(4).to_csv(D + 'control_stretched_results.csv', index=False); print(f'{len(K)} pairs listed, {len(R)} with 3 or more points in both dips')
    for k, x in R.groupby(['set', 'ogle_type']): u = x[x.sigma_above_1 > 3]; print(*k, f': {len(x)} pairs, median sum {x.loss_sum.median():.2f}, 99% below {x.loss_sum.quantile(.99):.2f}; above 1 by 3 sigma: {len(u)}', '' if u.empty else f'(largest {u.loss_sum.max():.2f}: {", ".join(u.sort_values("loss_sum", ascending=False).id.head(8))})')
if __name__ == '__main__': control() if sys.argv[2:] == ['control'] else main()
