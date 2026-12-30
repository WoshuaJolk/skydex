"""The one rule, applied to a table of visits (time, G, BP, RP, errors of BP and RP; magnitudes)."""
import numpy as np


def line(x, y, e, rng, nb=200):
    """Weighted straight line with extra scatter and 4-sigma clipping. Returns slope and error
    (the largest of the formal error and two resampling errors)."""
    k = np.ones(len(x), bool)
    e = np.where(np.isfinite(e), e, np.nanmedian(e) if np.isfinite(e).any() else 0.01)
    e = np.maximum(e, 0.002)
    s0 = 0.0

    def fit(x, y, w):
        W = w.sum(-1)
        mx, my = (w * x).sum(-1) / W, (w * y).sum(-1) / W
        dx = x - mx[..., None]
        sxx = (w * dx ** 2).sum(-1)
        return (w * dx * (y - my[..., None])).sum(-1) / np.where(sxx > 0, sxx, np.nan), my, mx, sxx

    for _ in range(12):
        w = 1 / (e[k] ** 2 + s0 ** 2)
        s, my, mx, sxx = fit(x[k], y[k], w)
        r = y - (my + s * (x - mx))
        dof = max(k.sum() - 2, 1)
        c2 = lambda q: np.sum(r[k] ** 2 / (e[k] ** 2 + q * q)) / dof
        s1 = 0.0
        if c2(0) > 1:
            a, b = 0, 1.0
            for _ in range(30):
                m = (a + b) / 2
                a, b = (m, b) if c2(m) > 1 else (a, m)
            s1 = (a + b) / 2
        k2 = np.abs(r) < 4 * np.sqrt(e ** 2 + s1 ** 2)
        if k2.sum() < 5:
            k2 = k
        if abs(s1 - s0) < 1e-5 and (k2 == k).all():
            break
        s0, k = s1, k2
    w = 1 / (e[k] ** 2 + s0 ** 2)
    s, my, mx, sxx = fit(x[k], y[k], w)
    err = [1 / np.sqrt(sxx) if sxx > 0 else np.nan]
    n = k.sum()
    j = rng.integers(0, n, (nb, n))
    sb = fit(x[k][j], y[k][j], w[j])[0]
    sb = sb[np.isfinite(sb)]
    if len(sb) > 50:
        err += [1.4826 * np.median(abs(sb - np.median(sb))), np.std(np.clip(sb, *np.percentile(sb, [1, 99])))]
    return float(s), float(np.nanmax(err))


def judge(V, seed=1):
    """V: rows of (time, G, BP, RP, error BP, error RP). Returns numbers and True if the star passes."""
    V = V[np.isfinite(V[:, 1:4]).all(1)]
    if len(V) < 10:
        return dict(n=len(V), redder=False)
    rng = np.random.default_rng(seed)
    g, b, r, eb, er = V[:, 1], V[:, 2], V[:, 3], V[:, 4], V[:, 5]
    x = g - np.median(g)
    A = float(np.percentile(g, 97) - np.percentile(g, 3))          # brightness range
    s, es = line(x, b - r, np.hypot(eb, er), rng)                  # BP-RP against G
    k, ek = line(x, r, er, rng)                                    # RP against G
    ok = (A >= 0.04 and s <= -0.04 and abs(s) * A >= 0.01 and abs(s) >= 5 * es   # redder when brighter
          and k - 1 >= 1.64 * ek)                                  # RP changes more than G: not a colourless change plus steady foreign light
    return dict(n=len(V), A=A, s=s, es=es, kR=k, ekR=ek, redder=bool(ok))
