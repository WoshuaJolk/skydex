"""Could the list have been made WITHOUT the extra 1/f, only with a picture of another size, blur or edge?

The idea and the first version of this scan come from the reader of this study, who wasn't involved in it.
This version has finer steps and other candidates. Writes data/scan.txt. A few minutes.

A picture of the far galaxy, bent by the lens, is blurred and added up, for 100 places between 0 and 3 arcseconds.
Two ways to treat the edge while blurring: the sky beyond the edge is dark, or the last row of pixels is repeated.
"""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from lens import *

rows, c = candidates()
P, ring, S = c['chance_listed'], c['ring_arcsec'], c['line_strength']
bend, slope = drake(c['z_far'])
STEPS, SIZE, bright = np.linspace(0, 3, 100), 0.05, disk()
WIDTHS = np.arange(31, 142, 2)                # pixels: 1.55 to 7.05 arcseconds in steps of 0.1
BLURS = [(0, 'none')] + [(b, e) for b in (0.8, 1.1, 1.4) for e in ('dark', 'repeated')]
log = open(DATA / 'scan.txt', 'w')


def say(*a):
    print(*a, flush=True)
    print(*a, file=log)


def weights(pixels, blur, edge):
    """How much each row (or column) of the picture counts in the sum after blurring"""
    if blur == 0:
        return np.ones(pixels)
    return gaussian_filter1d(np.eye(pixels), blur / 2.354820 / SIZE, axis=0, truncate=5,
                             mode='constant' if edge == 'dark' else 'nearest').sum(0)


def sums(ring, settings):
    """Share of the far galaxy's light in the picture, for each setting (pixels, blur, edge) and each of the 100 places"""
    half = max(s[0] for s in settings) // 2
    x, y = np.arange(-half, half + 1) * SIZE, np.arange(0, half + 1) * SIZE        # lower half = upper half
    X, Y = np.meshgrid(x, y)
    R = np.hypot(X, Y) + 1e-9
    X, Y = X * (1 - ring / R), Y * (1 - ring / R)
    im = bright(np.sqrt((X[None] - STEPS[:, None, None])**2 + Y[None]**2))
    out = []
    for pixels, blur, edge in settings:
        h, w = pixels // 2, weights(pixels, blur, edge)
        up = w[h:] * np.where(np.arange(h + 1) == 0, 1, 2)
        out.append(np.einsum('kij,i,j->k', im[:, :h + 1, half - h:half + h + 1], up, w, optimize=True) * SIZE**2)
    return np.maximum(np.array(out), 1e-290)


def chances(who, settings):
    """{(setting, kind of f, extra 1/f): chances of the candidates in who}"""
    bare = sums(0.0, settings)
    out = np.empty((len(settings), 2, 2, len(who)))
    for n, i in enumerate(who):
        F = sums(ring[i], settings)
        for k, f in enumerate((F / bare, F)):
            s = S[i] / f / bend[i]
            for extra in (0, 1):
                w = np.log(np.maximum(STEPS, 1e-300)) - extra * np.log(f) + (slope[i] + 1) * np.log(s) - s
                w = np.exp(w - w.max(axis=1, keepdims=True))
                w[:, 0] = 0
                out[:, k, extra, n] = w[:, STEPS < ring[i]].sum(1) / w.sum(1)
    return {(s, k, e): out[a, k, e] for a, s in enumerate(settings) for k in (0, 1) for e in (0, 1)}


def compare(p, who):
    d = p - P[who]
    lo, mid, hi = np.percentile(d, [16, 50, 84])
    return (hi - lo) / 2, mid, np.corrcoef(p, P[who])[0, 1], p.sum()


def line(key, r):
    (pixels, blur, edge), k, extra = key
    return ('  %.4f   %+.4f   %.4f   %7.1f   %.2f arcsec, blur %.1f, edge %-8s  f = %s'
            % (*r, pixels * SIZE, blur, edge, ('light with lens / without', 'share of the whole light')[k]))


who = np.sort(np.random.default_rng(2026).choice(len(P), 300, replace=False))
settings = [(int(n), b, e) for n in WIDTHS for b, e in BLURS]
result = {k: compare(p, who) for k, p in chances(who, settings).items()}
say('%d pictures of different width, blur and edge, two kinds of f, 300 random candidates (sum of the printed chances %.1f).' % (len(settings), P[who].sum()))
say('Ordered by scatter plus middle difference.\n  scatter  middle    correl.  sum       picture')
best = {}
for extra, name in ((1, 'WITH the extra 1/f, the five closest'), (0, 'WITHOUT it, the five closest')):
    order = sorted((k for k in result if k[2] == extra), key=lambda k: result[k][0] + abs(result[k][1]))
    say(name)
    for k in order[:5]:
        say(line(k, result[k]))
    best[extra] = order[0]
    if extra:
        for edge in ('dark', 'repeated'):
            best[edge] = next(k for k in order if k[0][1:] == (1.1, edge))

say('\nThe closest ones on all %d candidates (sum of the printed chances %.1f)' % (len(P), P.sum()))
everyone = np.arange(len(P))
todo = [('with the extra 1/f, blur 1.1, edge repeated', best['repeated']), ('with the extra 1/f, blur 1.1, edge dark', best['dark']), ('without it', best[0])]
if best[1] not in (best['repeated'], best['dark']):
    todo.insert(0, ('with the extra 1/f', best[1]))
full = chances(everyone, sorted({k[0] for _, k in todo}))
for name, k in todo:
    say(name)
    say(line(k, compare(full[k], everyone)))
