"""Recomputes the numbers of this follow-up from the tables. Standard library only: python3 check.py"""
import csv, math
from collections import Counter
rd = lambda f: list(csv.DictReader(open(f)))
for g in rd('galaxies.csv'):
    ra, de = float(g['listed_ra']), float(g['listed_dec'])
    e = (float(g['galaxy_ra'])-ra)*math.cos(math.radians(de))*3600; n = (float(g['galaxy_dec'])-de)*3600; s = math.hypot(e, n)
    dv = f"{float(g['galaxy_cz_km_s'])-float(g['gas_cz_km_s']):+.0f} km/s" if g['galaxy_cz_km_s'] else 'no redshift'
    print(f"{g['cloud']:20s} {g['galaxy']}: {s:4.0f} arcsec (E {e:+.0f}, N {n:+.0f}), {s/206265*float(g['distance_mpc'])*1000:3.0f} kpc (entry: isolated by {g['isolation_in_entry_kpc']} kpc), galaxy minus gas {dv}, r {g['r_mag']}  {g['note']}")

C = rd('all_23_clouds.csv'); print('\nAll clouds checked:', len(C), dict(Counter(c['result'] for c in C)))
beams = sum(c['survey'] != 'WALLABY' and c['redshifts_in_the_area'] == 'yes' for c in C)
at_least = lambda k, m: 1-sum(math.exp(-m)*m**i/math.factorial(i) for i in range(k))
ring = lambda g, a, b: 2/(2+g)*(b**(2+g)-a**(2+g))/(b*b-a*a)   # mean of r^g over a ring
print(f'\nGalaxies expected by chance within 87 arcsec and 100 km/s of {beams} FASHI and ALFALFA clouds (3 clouds have one)')
R = rd('chance_rings.csv')
for lab in ('all sources', 'own position'):
    q = [(float(r['ring_from']), float(r['ring_to']), float(r['galaxies_per_87_arcsec_circle'])) for r in R if r['sources'] == lab]
    def fit(g):
        l = [math.log(d/ring(g, a, b)) for a, b, d in q]; m = sum(l)/3; return sum((x-m)**2 for x in l), g, math.exp(m)
    _, g, A = min(fit(-k/100) for k in range(1, 151)); lo, hi = beams*q[0][2], beams*A*ring(g, 0, 87)
    print(f'  {lab}: {lo:.1f} if the count stays as in the innermost ring (three or more: {100*at_least(3, lo):.1f}%), {hi:.1f} if it goes on rising inwards as distance^{g:.2f} (three or more: {100*at_least(3, hi):.0f}%)')

# width expected for the galaxy at J021718, from the baryonic Tully-Fisher relation M = 47 V^4 (gas x 1.33 + red light)
logM, r, ba = 8.842, 17.66, .69
for D in (54.4, 61.1):
    L = 10**(.4*(4.65-(r-5*math.log10(D*1e5)))); V = ((1.33*10**logM*(D/54.4)**2+L)/47)**.25
    print(f'\nJ021718 at {D} Mpc: width expected {2*V*math.sqrt(1-(ba*ba-.04)/.96):.0f} km/s for the tilt in the picture, {2*V:.0f} at most (edge-on); listed 173', end='')
print('\n\nHow far ordinary FASHI DR2 sources lie from the nearest galaxy at their velocity')
for l in csv.reader(open('galaxy_distances.csv')): print('  '+' '.join(f'{x:>13.13s}' for x in l))
