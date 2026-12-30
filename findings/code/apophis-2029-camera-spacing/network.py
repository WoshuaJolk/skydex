"""Idealised one-dimensional probability of sampling chords, with the orbit as the only source of error."""

import json, numpy as np, pandas as pd
from scipy.special import ndtr


def probability(n, pitch, b, sigma):
    x = (np.arange(n) - (n - 1) / 2) * pitch
    edges = np.unique(np.r_[x - b, x + b])
    coverage = (abs((edges[1:] + edges[:-1])[:, None] / 2 - x) < b).sum(1)
    mass = np.diff(ndtr(edges / sigma))
    return [mass[coverage >= k].sum() for k in [1, 3]]
