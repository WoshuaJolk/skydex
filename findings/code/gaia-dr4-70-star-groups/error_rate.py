# Copyright (c) 2026 Mars Projects LLC.
"""How many of the groups are probably wrong? Uses only color_scores.csv (same folder).
Every crowd that passed all other tests has a score z: how well its stars follow one track of color and brightness. These scores are a mixture of two kinds: places without a crowd, and real clusters.
The share of real ones is found by maximum likelihood, twice: real clusters shown by well-known rich ones thinned to the size and richness of the crowds (the careful reading), and by older listed clusters of like score (the kind reading).
From the share follows each group's own chance to be wrong; their mean is the error rate. Ranges are 68%, from 1,000 random redraws of all samples. usage: python error_rate.py"""
import collections, csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); H = .55; GRID = np.linspace(0, 1, 201); DRAWS = 1000
def load():
    S = collections.defaultdict(list)
    for r in csv.DictReader(x for x in open(os.path.join(HERE, 'color_scores.csv'), encoding='utf-8') if not x.startswith('#')): S[r['sample']].append(float(r['z']))
    return {k: np.array(v) for k, v in S.items()}
def density(x): return lambda z: np.exp(-.5 * ((np.asarray(z)[:, None] - x[None]) / H) ** 2).mean(1) / (H * np.sqrt(2 * np.pi)) + 1e-4
def share(z, empty, real): e, r = empty(z), real(z); return float(GRID[np.log(np.outer(GRID, r) + np.outer(1 - GRID, e)).sum(1).argmax()])
def wrong(z, s, empty, real): e, r = (1 - s) * empty(z), s * real(z); return e / (e + r)
def run():
    S = load(); mine, other, blank = S['group of the entry'], S['other crowd that passed the other tests'], S['place without a crowd']; out = dict(n=len(mine), crowds=len(mine) + len(other), blank=len(blank)); lim = float(np.quantile(blank, .95)); out.update(limit=lim, blank_pass=float((blank > lim).mean()), above=int((mine > lim).sum()))
    for key, name in (('careful', 'certain cluster, thinned'), ('kind', 'older listed cluster of like score')):
        real = S[name]; rng = np.random.default_rng(73); e, r = density(blank), density(real); s = share(np.r_[mine, other], e, r); w = wrong(mine, s, e, r); B = []
        for _ in range(DRAWS):
            pick = lambda x: x[rng.integers(0, len(x), len(x))]; m, o = pick(mine), pick(other); e, r = density(pick(blank)), density(pick(real)); q = share(np.r_[m, o], e, r); B.append((q, wrong(m, q, e, r).mean()))
        B = np.array(B); out[key] = dict(clusters=len(real), share=s, share_range=np.percentile(B[:, 0], [16, 84]).tolist(), wrong=float(w.mean()), wrong_range=np.percentile(B[:, 1], [16, 84]).tolist(), number=float(w.sum()), passes=float((real > lim).mean()))
    return out
if __name__ == '__main__':
    sys.stdout.reconfigure(newline='\n'); o = run(); print('places without a crowd: %d; 5%% of them score above z = %.2f' % (o['blank'], o['limit'])); print('groups of the entry: %d, of these %d above that limit; crowds that passed all other tests, these included: %d' % (o['n'], o['above'], o['crowds']))
    for k, t in (('careful', 'careful reading (well-known clusters, thinned: %d)'), ('kind', 'kind reading (older listed clusters of like score: %d)')):
        d = o[k]; print('%s: %.0f%% of them score above the limit' % (t % d['clusters'], 100 * d['passes'])); print('    share of real clusters among all crowds before the color test: %.0f%% (%.0f to %.0f)' % (100 * d['share'], *(100 * x for x in d['share_range']))); print('    wrong among the groups of the entry: %.1f%% (%.1f to %.1f), that is %.1f of %d' % (100 * d['wrong'], *(100 * x for x in d['wrong_range']), d['number'], o['n']))
