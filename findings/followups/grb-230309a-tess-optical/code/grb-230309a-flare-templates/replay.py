"""Compare TESS light curves. Standalone replay or full verification from public files."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd

D = Path(__file__).resolve().parent
CONV = 2631.8836657594e6 * 10**(-.4 * 20.501)
CAPS = [0, 10, 20, 30, 40, 60, 90, 120, 200]  # 0 denotes unrestricted
BINS = np.arange(-6, 14)


def fit(timing, profiles, amp):
    y, cov = timing[:, 1], timing[:, 2:]
    w = np.linalg.inv(np.linalg.cholesky(cov))
    wy = w @ y
    n = len(amp)
    cost = np.full((n, len(CAPS)), np.inf)
    model = np.zeros((n, len(CAPS), len(y)))
    for off in range(-40, 241, 10):
        mid = 120 * BINS + off
        start = 200 * np.arange(-2, 7)[:, None]
        overlap = (np.minimum(start + 200, mid + 60) - np.maximum(start, mid - 60)).clip(0) / 200
        assert np.allclose(overlap.sum(axis=1), 1)
        use = (overlap > 0).any(axis=0)
        idx = np.flatnonzero(np.isfinite(profiles[:, use]).all(axis=1))
        data = profiles[idx][:, use] @ overlap[:, use].T
        m = data @ w.T
        power = (m**2).sum(axis=1)
        free = np.maximum(m @ wy / power, 0.)
        for j, cap in enumerate(CAPS):
            scale = np.minimum(free, cap * amp[idx] / CONV) if cap else free
            score = ((m * scale[:, None] - wy)**2).sum(axis=1)
            better = score < cost[idx, j]
            k = idx[better]
            cost[k, j] = score[better]
            model[k, j] = data[better] * scale[better, None]
    return cost, model


def blocks(scores, a):
    rows = []
    for i in range(0, len(scores), 1000):
        for j, cap in enumerate(CAPS):
            s = scores[i:i+1000, j]
            ok = a[i:i+1000] < 100
            rows.append([i, cap, np.isfinite(s).sum(), *(sum(s < x) for x in (10, 20, 30, 50)),
                         s.min(), s[ok].min()])
    return pd.DataFrame(rows, columns='start cap n n10 n20 n30 n50 best best_lt100'.split())


def load_raw(raw):
    cat = pd.read_csv(raw / 'tab.raw')
    mat = np.full((len(cat), len(BINS)), np.nan)
    with (raw / 'ti.raw').open() as f, (raw / 'fl.raw').open() as g:
        for i, (x, y) in enumerate(zip(f, g, strict=True)):
            t = np.fromstring(x, sep=' ') * cat.timescale.iat[i] / 2
            k = np.rint(t).astype(int)
            sel = (k >= BINS[0]) & (k <= BINS[-1]) & (abs(t-k) < .012)
            mat[i, k[sel]-BINS[0]] = np.fromstring(y, sep=' ')[sel]
    assert i+1 == len(cat) == 121895
    return cat, mat


def sector(parent):
    s = pd.concat([pd.read_csv(parent / f'sector-{j}.csv') for j in [1, 2, 3]], ignore_index=True)
    v, t = s.prf.to_numpy(), s.dt.to_numpy()
    c = np.flatnonzero(s.k == 0)[0]
    k = np.arange(-2, 7)
    y = v[c+k] - v[c-12:c].mean()
    j = np.arange(12, len(s)-6)
    good = s.valid.to_numpy().astype(bool)[j[:, None] + np.arange(-12, 7)].all(axis=1)
    j = j[good & (abs(j-c) > 400) & (abs(t[j+6] - t[j-12] - 3600) < 1)]
    z = v[j[:, None]+k] - v[j[:, None]+np.arange(-12, 0)].mean(axis=1)[:, None]
    cov = np.cov(z.T)
    cov = .9 * cov + .1 * np.diag(np.diag(cov))
    rates = pd.read_csv(parent / 'rates.csv').iloc[:7]
    np.testing.assert_allclose(y[2:], rates.rate, atol=.001)
    cov[np.arange(2, 9), np.arange(2, 9)] = rates.scatter.to_numpy()**2
    return np.column_stack((k, y, cov))


def verify(timing, raw, parent):
    from archive import check
    check(raw)
    np.testing.assert_allclose(timing, sector(parent), atol=1e-10)
    cat, mat = load_raw(raw)
    scores, _ = fit(timing, mat, cat.amplitude.to_numpy())
    np.testing.assert_allclose(blocks(scores, cat.amplitude.to_numpy()), pd.read_csv(D/'blocks.csv'))
    print("Full profile and parent photometry checks passed")


def audit():
    timing = pd.read_csv(D/'timing.csv').to_numpy()
    cat = pd.read_csv(D/'profiles.csv')
    a = cat.amplitude.to_numpy()
    score, model = fit(timing, cat[[str(i) for i in BINS]].to_numpy(), a)
    summary = pd.read_csv(D/'blocks.csv').groupby('cap').agg(
        {**dict.fromkeys(['n','n10','n20','n30','n50'], 'sum'), 'best':'min', 'best_lt100':'min'})
    np.testing.assert_allclose(score.min(axis=0), summary.best)
    np.testing.assert_allclose(score[a < 100].min(axis=0), summary.best_lt100)
    assert list(summary.loc[0, ['n','n10','n30']]) == [120732,174,3572]
    assert (summary.loc[[20,30,40,60], 'n30'] == 0).all()
    assert summary.loc[20, 'n50'] == 3
    print('Counts from all blocks and refitted minima. Cap 0 means unrestricted.')
    print(summary.round(3).to_string())
    f = timing[2:,1] * CONV
    err = np.sqrt(timing[2:,4:].sum()) * CONV
    print('First excess in microJy and ratio at 20 microJy', round(f[0],2), round(f[0]/20,2))
    print('Equivalent duration in retained samples (min)',round(f.sum()*158.4/1200,2),'+/-',round(err*158.4/1200,2))
    np.testing.assert_allclose([f[0], f.sum()*158.4/1200], [1580.28,573.43],atol=.01)
    field = pd.read_csv(D/'field.csv')
    print('6 arcsec aperture, microJy', field[field.radius==6].raw_uJy.to_list())
    dt = pd.read_csv(D/'neowise.csv').mjd - 60012 - 45138.743/86400
    print('NEOWISE distinct timestamps and closest on either side (days)',len(dt),dt[dt<0].max(),dt[dt>0].min())
    assert len(dt)==1908
    np.testing.assert_allclose([dt[dt<0].max(),dt[dt>0].min()],[-8.303,185.303], atol=.001)
    return timing, score, model, summary


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--raw', type=Path)
    p.add_argument('--parent', type=Path, default=D.parents[3]/'code'/'grb-230309a-tess-optical')
    args = p.parse_args()
    data = audit()
    if args.raw:
        verify(data[0], args.raw, args.parent)
