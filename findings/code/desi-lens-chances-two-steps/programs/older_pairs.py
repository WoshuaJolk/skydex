"""Pairs found the same way in SDSS spectra that Hubble has photographed (Bolton and others 2008). Writes data/older-pairs.txt.

That table has no line strengths. They are drawn from the 49 pairs of Bolton and others 2004, 20 times. SDSS fiber: radius 1.5.
"""
import csv
import numpy as np
from lens import *

rows = [r for r in csv.DictReader(open(DATA / 'older-pairs.csv')) if r['speed_km_s']]
strengths = [float(r['line_strength']) for r in csv.DictReader(open(DATA / 'bolton-2004.csv'))]
z1, z2, v = (np.array([float(r[k]) for r in rows]) for k in ('z_near', 'z_far', 'speed_km_s'))
grade = np.array([r['hubble_grade'] for r in rows])
ring, n, rng, spr = ring_size(v, z1, z2), len(rows), np.random.default_rng(4), spread()
log = open(DATA / 'older-pairs.txt', 'w')


def say(*a):
    print(*a, flush=True)
    print(*a, file=log)


say('%d pairs with a measured speed. Hubble: %d sure lenses (A), %d possible (B), %d not or unclear (X)' % (n, *[(grade == k).sum() for k in 'ABX']))
say('Line strengths drawn, not measured. Sum of the chances, and mean chance of the pairs graded A, B, X')
for blur in (1.2, 1.5, 1.8):
    catch = fiber(blur, 1.5)
    bare = light(0, catch, spr)
    f = [light(r, catch, spr) for r in ring]
    for name, cur in (('Drake 2013 (used in the paper)', drake(z2)), ('Comparat 2016', comparat(z2)), ('Hogg 1998 as in Bolton 2004', hogg(z2))):
        cur, out = schechter(*cur), []
        for d, e in ((1.0, 0), (bare, 1)):
            p = np.mean([[chance(ring[i], f[i] / d, s, cur, i, e) for i, s in enumerate(rng.choice(strengths, n))] for _ in range(20)], axis=0)
            out += [p.sum(), *[p[grade == k].mean() for k in 'ABX']]
        say('  blur %.1f  %-31s repaired %3.0f (%.2f %.2f %.2f) | as printed, with fiber %3.0f (%.2f %.2f %.2f)' % (blur, name, *out))
