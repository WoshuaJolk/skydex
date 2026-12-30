"""limit.py: the 95% upper limit on the share f of stars that are eclipsing systems of the planted kind, for any count k.
P(at most k found | f) = sum over j<=k of the coefficient of z^j in prod_t (1 - f e_t + f e_t z)^N_t >= 0.0125, with e_t the lower bound of the recovery
(the 0.0125/4 quantile of Beta(r, m - r + 1)). Needs numpy and scipy."""
import json, sys, csv
import numpy as np
from scipy.stats import beta, binom
from scipy.optimize import brentq
T = ["<18.5", "18.5-19", "19-19.5", "19.5-20"]
R = {"<18.5": (261, 401), "18.5-19": (154, 253), "19-19.5": (300, 562), "19.5-20": (398, 980)}
N = {"<18.5": 21082, "18.5-19": 15324, "19-19.5": 29325, "19.5-20": 48856}
E = {t: float(beta.ppf(0.0125 / 4, r, m - r + 1)) for t, (r, m) in R.items()}
def upper(k, N=N, E=E):
    def cdf(f):
        p = np.zeros(k + 1); p[0] = 1.0
        for t in T: p = np.convolve(p, binom.pmf(np.arange(k + 1), N[t], f * E[t]))[: k + 1]
        return p.sum()
    return brentq(lambda f: cdf(f) - 0.0125, 1e-7, 0.05, xtol=1e-12)
if __name__ == "__main__":
    M = sum(N.values()); w = csv.writer(sys.stdout, lineterminator="\n"); w.writerow(["k", "limit_percent", "one_in", "limit_with_63_known_systems_percent"])
    for k in [int(x) for x in sys.argv[1:]] or [146]: f = upper(k); w.writerow([k, round(100 * f, 4), round(1 / f), round(100 * (f * M + 63) / (M + 63), 4)])
