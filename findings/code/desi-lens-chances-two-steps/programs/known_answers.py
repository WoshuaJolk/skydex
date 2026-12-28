"""Three tests with a known answer. Writes data/known-answers.txt. A few minutes."""
import csv
import numpy as np
from scipy.ndimage import gaussian_filter
from astropy.cosmology import FlatLambdaCDM
import lens
from lens import *

log = open(DATA / 'known-answers.txt', 'w')


def say(*a):
    print(*a, flush=True)
    print(*a, file=log)


spr = spread()
say('1. LIGHT IN THE FIBER, against a picture of 601 x 601 pixels of 0.02 arcsec')
g = np.arange(-300, 301) * 0.02
X, Y = np.meshgrid(g, g)
R = np.hypot(X, Y) + 1e-9
for ring, blur in ((0, 1.1), (0.5, 1.1), (1.0, 0.9), (1.6, 1.1)):
    f = light(ring, fiber(blur), spr)
    for b in (0.0, 0.3, 0.8, 1.5, 2.5):
        im = disk()(np.hypot(X - ring * X / R - b, Y - ring * Y / R))
        p = gaussian_filter(im, blur / 2.35482 / 0.02, mode='constant', truncate=6)[R <= 0.75].sum() * 0.02**2
        mine = f[int(round(b / STEP))]
        say('  ring %.1f offset %.1f  picture %.5f  formula %.5f  ratio %.4f' % (ring, b, p, mine, mine / p))

say('\n2. INVENTED SKY: far galaxies thrown at random, seen through lens and fiber. Of those with the observed brightness,')
say('   which share really lies inside the ring? Beside it what four readings of the formula say.')
catch = fiber()
bare = light(0, catch, spr)


def count(rng, ring, bend, slope, seen, f):
    """Throws 80 million galaxies. How many have the observed brightness, and how many of these lie inside the ring?"""
    lo, hi, hit, inside = np.log(0.02 * seen / bend), np.log(14.0), 0, 0
    for _ in range(20):
        m = 4_000_000
        b, x = 3 * np.sqrt(rng.random(m)), np.exp(lo + (hi - lo) * rng.random(m))
        many = x**(slope + 1) * np.exp(-x) / max(1, np.exp(lo)**(slope + 1))
        keep = rng.random(m) < many
        b, s = b[keep], x[keep] * bend * np.interp(b[keep], OFFSETS, f)
        right = abs(np.log(s / seen)) < 0.05
        hit += right.sum()
        inside += (right & (b < ring)).sum()
    return hit, inside


rng, away = np.random.default_rng(1), []
for ring, bend, slope, seen in ((0.5, 15, -1.0, 8.0), (1.0, 15, -1.0, 10.0), (0.3, 20, -1.3, 20.0), (1.3, 12, -0.9, 6.0), (0.7, 20, -1.6, 30.0)):
    f = light(ring, catch, spr)
    hit, inside = count(rng, ring, bend, slope, seen, f)
    share = inside / hit
    error = np.sqrt(share * (1 - share) / hit)
    cur = schechter([bend], [slope])
    p = [chance(ring, h, seen, cur, 0, e) for h, e in ((f, 0), (f, 1), (f / bare, 0), (f / bare, 1))]
    away.append((share - p[0]) / error)
    say('  ring %.1f: counted %.5f +- %.5f of %d | repaired %.5f (%+.1f counting errors) | extra 1/f %.3f | ratio %.3f | ratio and extra 1/f %.3f'
        % (ring, share, error, hit, p[0], away[-1], *p[1:]))
say('  Mark in the plan: "The right recipe has to give this share within its counting error [...] for at least four settings."')
say('  Within one counting error: %d of 5. %s' % (sum(abs(a) <= 1 for a in away), 'Met.' if sum(abs(a) <= 1 for a in away) >= 4 else 'NOT MET to the letter.'))
ring, bend, slope, seen = 0.5, 15, -1.0, 8.0
f = light(ring, catch, spr)
hit, inside = np.sum([count(np.random.default_rng(seed), ring, bend, slope, seen, f) for seed in range(2, 7)], axis=0)
share, p = inside / hit, chance(ring, f, seen, schechter([bend], [slope]), 0)
error = np.sqrt(share * (1 - share) / hit)
say('  Done afterward: ring 0.5 five more times with new random numbers, all together: counted %.5f +- %.5f of %d | repaired %.5f (%+.1f counting errors)' % (share, error, hit, p, (share - p) / error))

say('\n3. BOLTON AND OTHERS 2004 expected 19 lenses among 49 pairs. The same readings with their inputs:')
rows = list(csv.DictReader(open(DATA / 'bolton-2004.csv')))
z, s, ring = (np.array([float(r[k]) for r in rows]) for k in ('z_far', 'line_strength', 'ring_arcsec'))
far = np.arange(0, 5 + STEP / 2, STEP)
spr = spread(0.5, far)
cosmo = FlatLambdaCDM(70, 0.3)
bend = 3.4e42 / (4 * np.pi * cosmo.luminosity_distance(z).to(u.cm).value**2 * 1e-17)
cur = schechter(bend, np.full(len(z), -1.3))
for blur in (1.2, 1.5, 1.8):
    catch = fiber(blur, 1.5)
    bare = light(0, catch, spr)
    f = [light(r, catch, spr) for r in ring]
    t = [sum(chance(ring[i], f[i] / d, s[i], cur, i, e, far) for i in range(len(z))) for d, e in ((1.0, 0), (1.0, 1), (bare, 0), (bare, 1))]
    say('  blur %.1f: repaired %.1f | extra 1/f %.1f | ratio %.1f | ratio and extra 1/f %.1f' % (blur, *t))
