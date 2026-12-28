"""Is there a fast signal in the TESS 2018 light of (6562) Takoyaki once the dips are cut out?
Searches periods from 2.05 to 12 hours, then repeats the search on data shuffled in 3-hour blocks.
Needs numpy only. Usage: python3 check_spin.py"""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LAP, N = 31.1914, 1000
rows = list(csv.DictReader(open(os.path.join(HERE, 'tess_2018.csv'))))
t, x, m = (np.array([float(r[k]) for r in rows]) for k in ('JD', 'hours_from_mid_deep_dip', 'relative_mag'))
t = (t - t[0]) * 24
keep = (abs(x) > 2.6) & (abs(x - LAP / 2) > 2.6)      # cut both dips out
t, m = t[keep], m[keep]
for _ in range(4):                                    # remove slow changes and drop wild points
    u = (t - t.mean()) / np.ptp(t)
    B = np.column_stack([u ** i for i in range(4)] + [f(2 * np.pi * h * t / LAP) for h in (1, 2, 3, 4) for f in (np.sin, np.cos)])
    r = m - B @ np.linalg.lstsq(B, m, rcond=None)[0]
    ok = abs(r - np.median(r)) < 4 * 1.4826 * np.median(abs(r - np.median(r)))
    t, m = t[ok], m[ok]
r, B = r[ok], B[ok]
Q = np.linalg.qr(B)[0]
rng = np.random.default_rng(1)
block = np.floor(t / 3).astype(int)
groups = [np.where(block == b)[0] for b in np.unique(block)]
Y = np.array([r] + [r[np.concatenate([groups[i] for i in rng.permutation(len(groups))])] for _ in range(N)]).T
Y = Y - Q @ (Q.T @ Y)
total = (Y ** 2).sum(0)
freq = np.arange(1 / 12, 1 / 2.05, 1 / 1440)
power = []
for f in freq:                                        # two humps per period
    X = np.column_stack([g(2 * np.pi * h * f * t) for h in (1, 2) for g in (np.sin, np.cos)])
    power.append(((np.linalg.qr(X - Q @ (Q.T @ X))[0].T @ Y) ** 2).sum(0) / total)
power = np.array(power)
i = power[:, 0].argmax()
best = power[:, 1:].max(0)
print('%d measurements outside the dips' % len(t))
print('strongest period %.3f h (search step 0.004 h), explaining %.0f%% of the leftover variation' % (1 / freq[i], 100 * power[i, 0]))
print('best of %d shuffles explains %.0f%%; shuffles as strong as the real signal: %d' % (N, 100 * best.max(), (best >= power[i, 0]).sum()))
