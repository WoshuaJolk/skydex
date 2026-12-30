"""Two trials with invented stars; no real light is used. Needs numpy and scipy.   usage: python3 invented_stars.py wander | fade
wander: 51 stars whose dust only wanders, without a direction. How often does their skew lie as far from zero as the paper's -0.38?
        One line for each of twenty mixtures; the columns stand in README.md.
fade:   all stars fade alike. How often would a test find it that takes each star once? The table is in README.md."""
import sys
import numpy as np
from scipy.stats import binom, norm, rankdata

PAPER = 0.376


def wander(r, n, share, amp, err, tau, visits=23):
    "n stars, a share of them restless; amp: usual size of the changes; err: error of a visit; tau: memory in visits"
    per = []
    for _ in range(n):
        a = amp * np.exp(r.normal() * 0.7) if r.random() < share else amp * 0.1
        e = err * np.exp(r.normal() * 0.4)
        q = np.exp(-1 / tau) if tau < 1e3 else 1.0
        x = np.zeros(visits)
        x[0] = r.normal() if q < 1 else 0.0
        for k in range(1, visits):
            x[k] = q * x[k - 1] + r.normal() * (np.sqrt(1 - q * q) if q < 1 else 1 / np.sqrt(visits / 2))
        y = x * a + r.normal(size=visits) * e
        d = (y[None, :] - y[:, None])[np.triu_indices(visits, 1)]
        s = np.sqrt(2) * e
        per.append(((d > 3 * s).sum(), (d < -3 * s).sum()))
    per = np.array(per)
    T = per.sum(0)
    out = [2 * (T[0] - u - (T[1] - w)) / max(T.sum() - u - w, 1) for u, w in per]
    return T[0], T[1], 2 * (T[0] - T[1]) / max(T.sum(), 1), min(out), max(out)


LATE = 2014.2 + np.arange(21) * 0.5
FULL = np.r_[2010.2, 2010.7, LATE]


def needed(n, a=0.01):
    k = np.arange(n // 2, n + 1)
    return int(k[2 * binom.sf(k - 1, n, 0.5) < a][0])


def draw(r, T, n, t, share, amp, tau, fade, err):
    "slopes per year and the scatter around them, for T sets of n stars"
    u = t - t.mean()
    L = np.linalg.cholesky(np.exp(-abs(t[:, None] - t) / tau) + 1e-9 * np.eye(len(t)))
    a = np.where(r.random((T, n)) < share, amp * np.exp(0.7 * r.normal(size=(T, n))), 0.1 * amp)
    e = err * np.exp(0.4 * r.normal(size=(T, n)))
    x = (r.normal(size=(T, n, len(t))) @ L.T) * a[..., None] + r.normal(size=(T, n, len(t))) * e[..., None] - fade / 10 * u
    s = (x * u).sum(-1) / (u * u).sum()
    return s, (x - x.mean(-1, keepdims=True) - s[..., None] * u).std(-1)


def found(r, n, t, share, amp, tau, fade, err, T=4000):
    "share of sets in which three tests see the fade: count of falling stars, ranks (Wilcoxon), weighted mean slope"
    s, sd = draw(r, T, n, t, share, amp, tau, fade, err)
    rk = (rankdata(abs(s), axis=1) * (s < 0)).sum(1)
    q = (s / (sd**2 + 0.03**2))[:800]
    g = r.choice((-1, 1), size=(999, n))
    p = (1 + (abs(q @ g.T) >= abs(q.sum(1))[:, None]).sum(1)) / 1000
    z = abs(rk - n * (n + 1) / 4) / np.sqrt(n * (n + 1) * (2 * n + 1) / 24)
    return 100 * np.mean((s < 0).sum(1) >= needed(n)), 100 * np.mean(z > norm.isf(0.005)), 100 * np.mean(p < 0.01)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
    if what == "wander":
        print("restless_share,usual_change,visit_error,memory_in_visits,pairs_beyond_3_errors,spread_of_skew,share_as_far_as_the_paper,leave_one_out_width")
        for err in (0.05, 0.07):
            for share, amp, tau in ((0.35, 0.15, 1), (0.35, 0.15, 4), (0.35, 0.2, 10), (0.35, 0.2, 1e4), (0.6, 0.12, 1), (0.6, 0.12, 4), (0.6, 0.12, 10), (1, 0.1, 2), (1, 0.1, 4), (1, 0.1, 10)):
                r = np.random.default_rng(7)
                O = np.array([wander(r, 51, share, amp, err, tau) for _ in range(1500)])
                print("%.2f,%.2f,%.2f,%g,%d,%.2f,%.2f,%.2f" % (share, amp, err, tau, np.median(O[:, 0] + O[:, 1]), O[:, 2].std(), np.mean(abs(O[:, 2]) >= PAPER), np.median(O[:, 4] - O[:, 3])), flush=True)
    if what == "fade":
        print("visits,stars,restless_share,fade_in_ten_years,found_by_count,found_by_ranks,found_by_weights")
        for t in (FULL, LATE):
            for n in (51, 41):
                for share, amp, tau in ((0.35, 0.2, 10), (0.6, 0.12, 10)):
                    for f in (0, 0.05, 0.08):
                        print("%d,%d,%.2f,%.2f,%.0f,%.0f,%.0f" % ((len(t), n, share, f) + found(np.random.default_rng(11), n, t, share, amp, tau, f, 0.07)), flush=True)
