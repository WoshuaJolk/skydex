"""Three of the five invented skies of known_answers.py again, with many more matching galaxies.

Program and results are from the reader of this study, who wasn't involved in it. Done after our own count had missed
the mark of the plan. Here only written out more readably; the random numbers are the same.
Same settings and same brightness, but galaxies too faint to be seen with the observed brightness aren't thrown.
Writes data/skies-again.txt. A few minutes.
"""
import numpy as np
from lens import *

STARTS = range(101, 109)                      # eight starts of the random numbers, 50 million galaxies per start and setting
SETTINGS = ((0.5, 15, -1.0, 8.0), (0.3, 20, -1.3, 20.0), (0.7, 20, -1.6, 30.0))      # ring, bend and slope of the curve, observed brightness
log = open(DATA / 'skies-again.txt', 'w')


def say(*a):
    print(*a, flush=True)
    print(*a, file=log)


say('Three invented skies again, by the reader of this study. Share of the matching galaxies that lies inside the ring.')
spr, catch = spread(), fiber()
sums = {s: [0, 0] for s in SETTINGS}
for start in STARTS:
    rng = np.random.default_rng(start)
    for setting in SETTINGS:
        ring, bend, slope, seen = setting
        f = light(ring, catch, spr)
        lo, hi = np.log(seen / bend / f.max()) - 0.06, np.log(14.0)
        hit = inside = 0
        for _ in range(25):
            m = 2_000_000
            b = 3 * np.sqrt(rng.random(m))
            x = np.exp(lo + (hi - lo) * rng.random(m))
            top = max(np.exp(lo)**(slope + 1), 1) if slope < -1 else 1
            keep = rng.random(m) < x**(slope + 1) * np.exp(-x) / top
            b, x = b[keep], x[keep]
            right = abs(np.log(x * bend * np.interp(b, OFFSETS, f) / seen)) < 0.05
            hit += right.sum()
            inside += (right & (b < ring)).sum()
        sums[setting][0] += hit
        sums[setting][1] += inside
        share = inside / hit
        say('  start %d  ring %.1f  counted %.5f +- %.5f of %d' % (start, ring, share, np.sqrt(share * (1 - share) / hit), hit))
say('All eight together')
for (ring, bend, slope, seen), (hit, inside) in sums.items():
    share, p = inside / hit, chance(ring, light(ring, catch, spr), seen, schechter([bend], [slope]), 0)
    error = np.sqrt(share * (1 - share) / hit)
    say('  ring %.1f  counted %.5f +- %.5f of %d | repaired formula %.5f (%+.1f counting errors)' % (ring, share, error, hit, p, (share - p) / error))
