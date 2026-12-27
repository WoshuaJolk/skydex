"""Recomputes the numbers of this follow-up from the two tables. Standard library only: python3 check.py"""
import csv, math
g = list(csv.DictReader(open('galaxies.csv')))[0]
P = [(float(m['east_arcsec']), float(m['north_arcsec']), float(m['gas_percent_of_peak']), float(m['cz_km_s'] or 'nan')) for m in csv.DictReader(open('gas_map.csv'))]
ra, de = float(g['listed_ra']), float(g['listed_dec'])
e = (float(g['galaxy_ra'])-ra)*math.cos(math.radians(de))*3600; n = (float(g['galaxy_dec'])-de)*3600; s = math.hypot(e, n)
print(f"{g['galaxy']}: {s:.0f} arcsec from the listed position (E {e:.0f}, N {n:.0f}), {s/206265*float(g['distance_mpc'])*1000:.0f} kpc at {g['distance_mpc']} Mpc; entry: nearest neighbour {g['isolation_in_entry_kpc']} kpc")
print(f"optical velocity of the galaxy minus gas of the cloud: {float(g['galaxy_cz_km_s'])-float(g['gas_cz_km_s']):+.0f} km/s (Ogando et al. 2008), {2537-float(g['gas_cz_km_s']):+.0f} (6dFGS)")
t = sum(p[2] for p in P); ce, cn = sum(p[0]*p[2] for p in P)/t, sum(p[1]*p[2] for p in P)/t
print(f"later map: centre of all gas E {ce:.0f} N {cn:.0f}, {math.hypot(ce-e, cn-n):.0f} arcsec from the galaxy; at the listed position {min(P, key=lambda p: math.hypot(p[0], p[1]))[2]:.0f}% of the peak")
for lab, Q in (('west of the galaxy by more than 25 arcsec', [p for p in P if p[0] < e-25]), ('east of it by more than 25 arcsec', [p for p in P if p[0] > e+25])):
    v = [p for p in Q if p[3] == p[3]]; print(f"  {lab}: {100*sum(p[2] for p in Q)/t:.0f}% of the gas, mean velocity {sum(p[2]*p[3] for p in v)/sum(p[2] for p in v):.0f} km/s")
nn, ee, en = (sum(a*b*p[2] for a, b, p in zip(x, y, P)) for x, y in (([p[1]-cn for p in P],)*2, ([p[0]-ce for p in P],)*2, ([p[0]-ce for p in P], [p[1]-cn for p in P])))
pa = math.degrees(math.atan2(2*en, nn-ee)/2) % 180
print(f"long axis of the gas: position angle {pa:.1f} degrees, {pa-16:.0f} from the long axis of the stars (16 degrees, RC3)")
