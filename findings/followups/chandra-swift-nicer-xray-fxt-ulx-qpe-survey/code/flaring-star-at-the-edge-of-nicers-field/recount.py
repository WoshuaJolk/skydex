"""recount.py : counts the numbers of the follow-up again from rates.csv and nicer-orbits.csv (plain Python, no packages) and checks chart.csv."""
import csv, math, os, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
S, N = read('rates.csv'), read('nicer-orbits.csv')
FLARE = 60740.43
AIM = (180.6479, 35.40398)        # where NICER pointed: header of its file 7716010103
PAGE = (180.64600, 35.40126)      # the place given on the page
KMQ = (180.65525, 35.39319)       # AT 2024kmq: Ho and others 2025
STAR = (180.68518, 35.33592)      # Gaia DR3 4029897827345367168, G = 11.06
FAINT = (180.67571, 35.36454)     # Gaia DR3 4029903977738535168, G = 14.64
ROSAT = (180.67937, 35.33694)     # 2RXS J120243.0+352012, Boller and others 2016
# Share of the light that NICER still gets, from its own calibration table of 2017-06-01 for 1.5 keV (extension XRC_VIGNETTE):
# mean over its mirror shells, with mirrors tipped by 0 to 60 arcseconds, and the range that holds 80 in 100 of the values.
SHARE = {'AT 2024kmq': (0.948, 0.884, 0.988), 'the star': (0.106, 0.038, 0.198)}
IN_CIRCLE = 0.85                  # share of a point's light within 30 arcseconds in Swift's pictures

def apart(p, q):
    "arcminutes between two places"
    return 60 * math.hypot((p[0] - q[0]) * math.cos(math.radians((p[1] + q[1]) / 2)), p[1] - q[1])
def toward(p, q):
    "direction from p to q, degrees from north through east"
    return math.degrees(math.atan2((q[0] - p[0]) * math.cos(math.radians(p[1])), q[1] - p[1])) % 360
num = lambda rows, name: [float(r[name]) for r in rows]

print('1. THE FLARE IN NICER, counts per second')
for r in N:
    t = float(r['seconds']); print('  MJD %s, %3.0f s: 0.35 to 1.2 keV %.2f, 1.2 to 2.5 keV %.2f, 5 to 10 keV %.2f, 12 to 15 keV %.2f' % (r['mjd_middle'], t, *(int(r[k]) / t for k in ('kev_0.35_1.2', 'kev_1.2_2.5', 'kev_5_10', 'kev_12_15'))))
quiet, flare = N[:6], N[6:]; long = sum(num(quiet, 'seconds'))
print('  six stretches before the flare together, 5 to 10 keV: %.2f; the two of the flare: %.2f' % (sum(num(quiet, 'kev_5_10')) / long, sum(num(flare, 'kev_5_10')) / sum(num(flare, 'seconds'))))

print('2. PLACES, arcminutes')
for name, p in (('the star', STAR), ('the fainter star', FAINT), ('AT 2024kmq', KMQ)): print('  %-16s %.2f from NICER\'s aim, %.2f from the page\'s place' % (name, apart(AIM, p), apart(PAGE, p)))
print('  the X-ray source of ROSAT lies %.0f arcseconds from the star' % (60 * apart(ROSAT, STAR)))
print('  aim shifted by %.2f from AT 2024kmq, toward %.0f degrees; straight away from the star would be %.0f' % (apart(AIM, KMQ), toward(KMQ, AIM), toward(STAR, KMQ)))

print('3. SWIFT, counts per 1,000 seconds, %d visits' % len(S))
for name in ('at2024kmq', 'bright_star', 'faint_star'): print('  %-11s %4d photons in the circle, %.1f expected from the sky, %.0f seconds' % (name, sum(num(S, name + '_counts')), sum(num(S, name + '_sky')), sum(num(S, 'seconds'))))
star = num(S, 'bright_star_per_1000s'); usual = statistics.median(star)
for r in sorted(S, key=lambda r: -float(r['bright_star_per_1000s']))[:3]: print('  the star: %s +- %s on MJD %s' % (r['bright_star_per_1000s'], r['bright_star_error'], r['mjd_start']))
print('  the star: middle value %.1f, from 10 to 30 on %d of %d days' % (usual, sum(9.95 <= x <= 30 for x in star), len(star)))
near = [[r for r in S if float(r['mjd_start']) < FLARE][-1], [r for r in S if float(r['mjd_start']) > FLARE][0]]   # the last visit before and the first after
for r in near: print('  AT 2024kmq: %s +- %s, %.1f days from the flare' % (r['at2024kmq_per_1000s'], r['at2024kmq_error'], float(r['mjd_start']) - FLARE))
best = max(S, key=lambda r: float(r['at2024kmq_per_1000s'])); print('  AT 2024kmq, brightest: %s +- %s on MJD %s' % (best['at2024kmq_per_1000s'], best['at2024kmq_error'], best['mjd_start']))
c, sky, t = (sum(num(near, k)) for k in ('at2024kmq_counts', 'at2024kmq_sky', 'seconds')); faint, error = 1000 * (c - sky) / t, 1000 * math.sqrt(c + 1) / t
print('  both visits together: %.1f +- %.1f' % (faint, error))

print('4. HOW BIG THE FLARE WAS, first orbit, as Swift would count it in its circle')
light = IN_CIRCLE * (float(flare[0]['as_swift_per_1000s']) - sum(float(r['as_swift_per_1000s']) * float(r['seconds']) for r in quiet) / long)
for name, base, top in (('AT 2024kmq', faint, float(best['at2024kmq_per_1000s'])), ('the star', usual, max(star))):
    m, low, high = SHARE[name]; print('  %s: %.0f (%.0f to %.0f) = %.0f times its light of %.1f (%.0f to %.0f), %.0f times its brightest visit (%.0f to %.0f)' % (name, light / m, light / high, light / low, light / m / base, base, light / high / base, light / low / base, light / m / top, light / high / top, light / low / top))
print('  AT 2024kmq, with the error of its light in the two visits: %.0f to %.0f times' % (light / SHARE['AT 2024kmq'][0] / (faint + error), light / SHARE['AT 2024kmq'][0] / (faint - error)))

print('5. KNOWN ANSWER: AT 2024kmq in the first four visits against Ho and others 2025 (their table 2, 3.86e-11 erg per square centimeter for each count)')
for r, flux, e in zip(S, (6.28, 2.72, 1.60, 10.36), (1.23, 0.89, 0.81, 2.60)): print('  %s: ours %s +- %s, theirs %.1f +- %.1f' % (r['obsid'], r['at2024kmq_per_1000s'], r['at2024kmq_error'], flux / .0386 / 10, e / .0386 / 10))

print('6. CHART')
want = [('%.2f' % (float(r['mjd_start']) - FLARE), name, r[k + '_per_1000s'], r[k + '_error']) for k, name in (('at2024kmq', 'AT 2024kmq'), ('bright_star', 'The flaring star')) for r in S]
print('  chart.csv holds the same values as rates.csv:', want == [tuple(r.values()) for r in read('chart.csv')])
