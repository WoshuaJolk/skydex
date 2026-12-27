"""Did any of the six candidates with many ZTF points brighten a second time? A copy of each star's own event (the fitted lens, at the height of the highest Gaia visit) is moved to every tenth day and fitted to the nightly means.
Usage: uv run --with numpy,pandas,scipy,astropy python check_repeat.py"""
import os, numpy as np, pandas as pd
from lensfit import lens, level
D = os.path.dirname(os.path.abspath(__file__)) + '/'
C = pd.read_csv(D + 'candidates.csv').set_index('source_id', drop=False); H = pd.read_csv(D + 'results.csv').set_index('source_id').highest_visit_mag; Z = pd.read_csv(D + 'ztf_nights.csv'); R = []
for s, x in Z.groupby('source_id'):
    r = C.loc[s]; top = 10**(.4*H[s]) - 1; fine = r.fit_t0_mjd + np.arange(-1500., 1500., 1.); shape = lens(r, fine); shape = shape/shape.max()
    own = lambda t: np.interp(t, fine, shape, 0, 0)*top                       # the event itself, in units of the quiet level
    T, F, E, S = [], [], [], []
    for i, (key, q) in enumerate(x.groupby(['series', 'band'])): f = 10**(-.4*(q.mag.values - q.mag.median())); T.append(q.mjd.values); F.append(f); E.append(np.hypot(q.mag_error.values, .01)*.921*f); S.append(np.full(len(q), i))
    T, F, E, S = map(np.concatenate, (T, F, E, S)); B = (S[:, None] == np.arange(S.max() + 1)).astype(float); first = own(T); seen = (first > .3*top).sum() >= 3; wide = np.ptp(fine[shape > .3]); Q = []
    for d in np.arange(np.ceil(T.min()/10)*10, T.max(), 10.) - r.fit_t0_mjd:
        copy = own(T - d); on = copy > .3*top
        if abs(d) < wide or on.sum() < 6 or (~on).sum() < 20: continue       # not on top of the event itself; six or more nights on the copy
        X = np.c_[copy, first, B] if seen else np.c_[copy, B]; c, z, V = level(X[:, X.any(0)], F, E); k = max(1, 1.4826*np.median(np.abs(z))); Q.append((d + r.fit_t0_mjd, c[0], k*V[0, 0]**.5))
    Q = np.array(Q); a, e = Q[:, 1], Q[:, 2]; red = 1.4826*np.median(np.abs(a - np.median(a)));      # slow noise: scatter of the fitted copy from date to date
    e2 = np.hypot(e, red); j = np.argmax(a/e2)
    R.append(dict(source_id=s, nights=len(T), dates=len(Q), excluded_5sigma=int((a + 5*e2 < 1).sum()), excluded_5sigma_random_noise_only=int((a + 5*e < 1).sum()), largest_copy=a[j], error=e2[j], when=2010 + (Q[j, 0] - 55197)/365.25, median_error=np.median(e2), slow_noise=red, width_days=wide))
R = pd.DataFrame(R).round(3); R.to_csv(D + 'repeat_test.csv', index=False); pd.set_option('display.width', 250, 'display.max_columns', 30); print(R.to_string(index=False))
