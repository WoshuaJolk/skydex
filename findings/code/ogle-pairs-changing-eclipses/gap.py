"""Does the gap between the two eclipses change? usage: uv run --with numpy python gap.py   (downloads the seven stars of the results table from OGLE; some minutes)

gap.csv: from the middle of dip 1 to the middle of dip 2, as a share of the orbit, for groups of years. In each group an eclipse is a rounded box with its own depth and middle; width and roundness are the same in all years.
mean_year: mean date of the points in and near the eclipses. Errors: 200 random redraws of the nights."""
import csv
import numpy as np
from depth_test import download, wrap, year
from extra_checks import STARS, loss
ERAS = {'114214': [(2010, 2014), (2014, 2019)], '223737': [(2005, 2009), (2009, 2012), (2012, 2014), (2014, 2018)], '248114': [(2012, 2015), (2015, 2021)], '183782': [(2001, 2007), (2010, 2014)],
        '226535': [(1997, 2004), (2004, 2010), (2010, 2012), (2012, 2014), (2014, 2017)], '280867': [(2003, 2010), (2010, 2014), (2014, 2018)], '141689': [(2001, 2010), (2010, 2016), (2016, 2022)]}


def middles(x, D, w, night, era, n, h, rng, redraws=200):
    G = np.arange(-1.2, 1.2001, .04) * h; best = (-1,)
    for wide in (.6, .75, .9, 1.05, 1.25, 1.5):
        for p in (2, 3, 5):
            S = np.exp(-.7 * np.abs((x[:, None] - G) / (wide * h)) ** p); a = w[:, None] * S * D[:, None]; b = w[:, None] * S * S
            A = np.array([np.bincount(night, a[:, k] * (era == e), night.max() + 1) for e in range(n) for k in range(len(G))]).reshape(n, len(G), -1)
            B = np.array([np.bincount(night, b[:, k] * (era == e), night.max() + 1) for e in range(n) for k in range(len(G))]).reshape(n, len(G), -1)
            q = np.clip(A.sum(2), 0, None) ** 2 / np.maximum(B.sum(2), 1e-9); g = q.max(1).sum()
            if g > best[0]: best = (g, A, B)
    _, A, B = best

    def top(z):
        q = np.clip(np.tensordot(A, z, 1), 0, None) ** 2 / np.maximum(np.tensordot(B, z, 1), 1e-9); r = []
        for e in range(n):
            j = int(q[e].argmax()); d = 0
            if 0 < j < len(G) - 1: u, v, o = q[e, j - 1:j + 2]; d = .5 * (u - o) / (u - 2 * v + o) if u - 2 * v + o < 0 else 0
            r.append(G[j] + d * (G[1] - G[0]))
        return np.array(r)
    m = A.shape[2]; own = [np.unique(night[era == e]) for e in range(n)]; R = []
    for _ in range(redraws):
        z = np.zeros(m)
        for u in own: z += np.bincount(rng.choice(u, len(u)), minlength=m)
        R.append(top(z))
    return top(np.ones(m)), np.std(R, 0), [len(u) for u in own]


if __name__ == '__main__':
    rows = []; rng = np.random.default_rng(1)
    for s, P, c1, c2, h, _ in STARS:
        t, m, g = download('OGLE-BLG-ECL-' + s); ph = t / P % 1; y = year(t); D, E = loss(t, m, g, (np.abs(wrap(ph - c1)) > 1.8 * h) & (np.abs(wrap(ph - c2)) > 1.8 * h)); V = ERAS[s]; r = []; Y = []
        era = np.full(len(t), -1)
        for k, (a, b) in enumerate(V): era[(y >= a) & (y < b)] = k
        for c in (c1, c2):
            x = wrap(ph - c); i = (np.abs(x) < 2.6 * h) & (era >= 0) & np.isfinite(D); Y.append([y[i & (era == e)].mean() for e in range(len(V))]); r.append(middles(x[i], D[i], 1 / E[i] ** 2, np.unique(np.round(t[i] / P - c), return_inverse=True)[1], era[i], len(V), h, rng))
        for k, (a, b) in enumerate(V): rows.append(['OGLE-BLG-ECL-' + s, a, b - 1, f'{np.mean(Y, 0)[k]:.1f}', f'{(c2 + r[1][0][k] - c1 - r[0][0][k]) % 1:.4f}', f'{np.hypot(r[0][1][k], r[1][1][k]):.4f}', r[0][2][k], r[1][2][k]]); print(*rows[-1], flush=True)
    with open('gap.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow('star first_year last_year mean_year gap_in_orbits error nights_dip_1 nights_dip_2'.split()); w.writerows(rows)
