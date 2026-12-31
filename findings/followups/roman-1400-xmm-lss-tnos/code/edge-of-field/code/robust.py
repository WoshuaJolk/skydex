"""Does the 8 au lower bound survive the loss of any one detection, or any one epoch? A subset with fewer than 4 detections or a single epoch cannot be fitted and counts as not surviving."""
import numpy as np
from freedist import distance_range


def lows(t, x, y, s, ep):
    t, x, y, s, ep = map(np.asarray, (t, x, y, s, ep)); n = len(t)
    f = lambda k: distance_range(t[k], x[k], y[k], s[k])["lo"] if k.sum() >= 4 and len(np.unique(ep[k])) >= 2 else 0.0
    return dict(one=min(f(np.arange(n) != i) for i in range(n)), epoch=min(f(ep != e) for e in np.unique(ep)))
