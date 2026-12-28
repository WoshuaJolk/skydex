"""How the sum of the repaired chances moves if the inputs are changed. Writes data/inputs.txt. About a minute."""
import numpy as np
from lens import *

rows, c = candidates()
n, S, z = len(rows), c['line_strength'], c['z_far']
ring, guessed = c['ring_arcsec'], ~np.isfinite(c['speed_km_s'])
log = open(DATA / 'inputs.txt', 'w')
SPREAD = {}
head = 'Sum of the repaired chances of all 4,110 candidates. It says what the formula gives, not how many lenses are real.'
print(head)
print(head, file=log)


def total(name, ring=ring, curve=None, blur=1.1, radius=0.75, half_light=0.35, catch=None):
    curve = curve or schechter(*drake(z))
    catch = fiber(blur, radius) if catch is None else catch
    spr = SPREAD.setdefault(half_light, spread(half_light)) if half_light not in SPREAD else SPREAD[half_light]
    p = [chance(ring[i], light(ring[i], catch, spr), S[i] * catch[0], curve, i) for i in range(n)]
    line = '%6.0f  %s' % (sum(p), name)
    print(line, flush=True)
    print(line, file=log)


speed = lambda v: np.where(guessed, ring * (v / 250)**2, ring)     # 1,811 galaxies without a measured speed have 250 km/s
total('repaired, inputs of the paper')
for d in (-0.3, 0.3):
    total('curve of background galaxies: brightness %+.1f dex' % d, curve=schechter(*drake(z, shift=d)))
for d in (-0.4, 0.4):
    total('curve: slope at the faint end %+.1f' % d, curve=schechter(*drake(z, slope=d)))
total('curve of Comparat 2016, Schechter', curve=schechter(*comparat(z)))
total('curve of Comparat 2016, Saunders', curve=saunders(z))
total('curve of Hogg 1998 as in Bolton 2004', curve=schechter(*hogg(z)))
for v in (150, 200, 300):
    total('%d km/s where the speed is not measured' % v, ring=speed(v))
for q in (0.9, 1.1):
    total('all speeds x %.1f' % q, ring=ring * q**2)
for b in (0.8, 1.4):
    total('blur %.1f' % b, blur=b)
total('blur 1.1 with wide wings (Moffat)', catch=fiber_moffat(1.1))
for r in (0.7, 0.8):
    total('fiber radius %.2f' % r, radius=r)
for r in (0.2, 0.5):
    total('size of the far galaxy %.1f' % r, half_light=r)
low = speed(200) * 0.81
total('UNFAVORABLE together: Saunders, wide wings, speeds x 0.9, 200 km/s if not measured', ring=low, curve=saunders(z), catch=fiber_moffat(1.1))
total('FAVORABLE together: brightness -0.1 dex, blur 0.9, speeds x 1.1', ring=ring * 1.21, curve=schechter(*drake(z, shift=-0.1)), blur=0.9)
total('OLDER CURVE (Hogg) with the unfavorable inputs', ring=low, curve=schechter(*hogg(z)), catch=fiber_moffat(1.1))
total('OLDER CURVE (Hogg), speeds x 1.1', ring=ring * 1.21, curve=schechter(*hogg(z)))
