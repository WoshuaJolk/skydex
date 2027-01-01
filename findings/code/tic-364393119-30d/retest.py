#!/usr/bin/env python3
"""TIC 364393119: the two tests on which the project eumemic rejected this signal, repeated with the same formulas and limits (those of LEO-Vetter, Kunimoto et al. 2025; written anew here).
  unique:     all dips together (sig_pri) must stand out from the scatter in the rest of the orbit, from the third strongest dip (sig_ter) and from the strongest brightening (sig_pos)
  consistent: the strengths of the single dips may scatter little around what one depth predicts (CHI of 7.8 or more)
Both are done twice: (a) in the way of that project: the light is smoothed with a running window (biweight, about 0.8 days) and two numbers describe the noise of all sectors together;
(b) with the noise model of analyze.py, which is fitted to every sector separately.
usage: python3 retest.py   (after analyze.py; writes retest.json; most of the time goes into the noise fits)"""
import json, os
from multiprocessing import Pool
import numpy as np
from scipy.special import erfcinv
from analyze import HERE, LENGTHS, crossings, filtered, sectors, sn, table

R = json.load(open(os.path.join(HERE, 'results.json'))); P, T = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000
LENGTH, WINDOW, NTCE = 5.158 / 24, .8, 20000                 # their length of the dip, their smoothing window (days), their number of trials
robust = lambda x: 1.4826 * np.median(np.abs(x - np.median(x))); wstd = lambda x, w: float(np.sqrt((w * (x - (w * x).sum() / w.sum())**2).sum() / w.sum()))

def smooth(A):
    """Light of one sector divided by a running biweight mean that leaves out the dips; returns time, light, error of every point."""
    t, f = A['btjd'], 1 + A['flux_ppm'] / 1e6; i = np.floor(t * 144).astype(int); far = np.abs((t - T + P / 2) % P - P / 2) > .75 * LENGTH; h = int(WINDOW * 72)
    g = np.full(i[-1] - i[0] + 1 + 2 * h, np.nan); g[i[far] - i[0] + h] = f[far]; V = np.lib.stride_tricks.sliding_window_view(g, 2 * h + 1)[i[far] - i[0]]; m = np.nanmedian(V, 1)
    for _ in range(10): s = np.nanmedian(np.abs(V - m[:, None]), 1); u = (V - m[:, None]) / (5 * s[:, None]); w = np.where(np.abs(u) < 1, (1 - u * u)**2, 0); w[np.isnan(V)] = 0; m = (w * np.nan_to_num(V)).sum(1) / w.sum(1)
    tf = t[far]; r = f / np.interp(t, tf, m) - 1; j = np.clip(np.searchsorted(tf, t), 1, len(tf) - 1); ok = tf[j] - tf[j - 1] < WINDOW; s = robust(r[ok & far]); ok &= r < 4 * s
    c = np.arange(t[0], t[-1] + .1, .1); e = np.array([robust(r[ok & (np.abs(t - x) < .5)]) if (ok & (np.abs(t - x) < .5)).sum() >= 20 else np.nan for x in c]); q = np.isfinite(e); return t[ok], r[ok], np.maximum(np.interp(t, c[q], e[q]), .5 * s)[ok]

def verdict(pri, ter, pos, fred, mes, O, E, length):
    FA1, FA2 = (float(np.sqrt(2) * erfcinv(length / P / n)) for n in (NTCE, 1)); chi2 = float(((O - E)**2 / E).sum()) / (len(O) - 1); v = dict(above_the_scatter=[pri / fred - FA1, .2], above_the_third_dip=[pri - ter - FA2, .8], above_the_brightenings=[pri - pos - FA2, .8], CHI=[mes / chi2**.5, 7.8])
    return dict(sig_pri=round(pri, 2), scatter_elsewhere=round(fred, 2), sig_ter=round(ter, 2), sig_pos=round(pos, 2), dips=len(O), strength=round(mes, 2), scatter_of_the_single_dips=round(float(np.sqrt(((O - E)**2).mean())), 2), tests={k: dict(value=round(a, 2), limit=b, passed=bool(a >= b)) for k, (a, b) in v.items()})

def elsewhere(ph, s, L):
    """Strongest dip at the clock, third strongest dip and strongest brightening elsewhere. ph: distance from the clock in days."""
    gap = lambda a: np.abs((ph - a + P / 2) % P - P / 2); k = gap(0) < L / 2; p0 = ph[k][np.argmax(s[k])]; a = gap(p0) >= 2 * L; p2 = ph[a][np.argmax(s[a])]; b = a & (gap(p2) >= 2 * L); c = (gap(p0) >= 3 * L) & (gap(p2) >= 3 * L); return float(s[k].max()), float(s[b].max()), float(-s[c].min()), a & (gap(p2) >= L)

def theirs():
    A = table('light_curve.csv'); A = A[A['covered'] > 3]; t, y, e = (np.concatenate(v) for v in zip(*[smooth(A[A['sector'] == s]) for s in sectors('light_curve.csv')])); w = 1 / e**2; ph = (t - T + P / 2) % P - P / 2; near = np.abs(ph) < LENGTH; z = (w * y)[~near].sum() / w[~near].sum(); n = np.round((t - T) / P).astype(int)
    def mean(x, c, W, half):                                                                                # weighted mean of the points within half a dip's length of every c
        o = np.argsort(x); S = [np.concatenate([[0], np.cumsum(v[o])]) for v in (W, W * y, (W > 0) * 1.)]; a, b = np.searchsorted(x[o], c - half), np.searchsorted(x[o], c + half, side='right'); return [v[b] - v[a] for v in S]
    sw, sy, k = mean(t, t, np.where(near, 0, w), LENGTH / 2); q = (sw > 0) & ~near; sigw = wstd(y[~near], w[~near]); red = max(wstd(sy[q] / sw[q], sw[q])**2 - sigw**2 * np.mean(1 / sw[q]) / np.mean(1 / w[~near]), 0)**.5
    c = np.arange(-P / 2, P / 2, 1 / 72); far = lambda v: np.concatenate([v] * 3); x3, y3, w3, n3 = np.concatenate([ph - P, ph, ph + P]), far(y), far(w), np.concatenate([n + 1, n, n - 1]); o = np.argsort(x3); a, b = np.searchsorted(x3[o], c - LENGTH / 2), np.searchsorted(x3[o], c + LENGTH / 2); S = [np.concatenate([[0], np.cumsum(v[o])]) for v in (w3, w3 * y3)]
    d = z - (S[1][b] - S[1][a]) / (S[0][b] - S[0][a]); N = np.array([len(np.unique(n3[o[i:j]])) for i, j in zip(a, b)]); er = np.sqrt(sigw**2 / (b - a) + red**2 / N); pri, ter, pos, out = elsewhere(c, d / er, LENGTH); inn = np.abs(ph) < LENGTH / 2; fred = float(np.sqrt(inn.sum()) * wstd(d[out], 1 / er[out]**2) / sigw)
    u = np.array([m for m in np.unique(n[inn]) if (inn & (n == m)).sum() >= 9]); D = np.array([z - np.average(y[inn & (n == m)], weights=w[inn & (n == m)]) for m in u]); E = np.array([np.sqrt(sigw**2 / (inn & (n == m)).sum() + red**2) for m in u]); dep = z - np.average(y[inn], weights=w[inn]); mes = float(dep / np.sqrt(sigw**2 / inn.sum() + red**2 / len(u)))
    return dict(depth_ppm=round(1e6 * dep), noise_per_10_minutes_ppm=round(1e6 * sigw), slow_noise_per_dip_ppm=round(1e6 * red), **verdict(pri, ter, pos, fred, mes, D / E, dep / E, LENGTH))

def ours(S):
    m = max(LENGTHS, key=lambda v: sn(crossings(S, P, T, v))); r = crossings(S, P, T, m); A = r[:, 2].sum() / r[:, 3].sum(); c = np.arange(-P / 2, P / 2, 1 / 72); s = np.array([sn(crossings(S, P, T + a, m)) for a in c]); pri, ter, pos, out = elsewhere(c, s, m / 144); return dict(depth_ppm=round(1e3 * A), **verdict(pri, ter, pos, float(s[out].std()), sn(r), r[:, 2] / r[:, 3]**.5, A * r[:, 3]**.5, m / 144))

def main(S=None):
    out = dict(their_way=theirs()); print('their way', out['their_way'], flush=True)
    if S is None:
        with Pool() as pool: S = pool.map(filtered, [('light_curve.csv', s) for s in sectors('light_curve.csv')], chunksize=1)
    out['our_noise_model'] = ours(S); print('our noise model', out['our_noise_model'], flush=True); json.dump(out, open(os.path.join(HERE, 'retest.json'), 'w'), indent=1)

if __name__ == '__main__': main()
