"""Recomputes the numbers of this follow-up from the two tables. Standard library only: python3 check.py"""
import csv, math
G = list(csv.DictReader(open('galaxies.csv'))); M = list(csv.DictReader(open('gas_maps.csv')))
for g in G:
    ra, de = float(g['listed_ra']), float(g['listed_dec'])
    e = (float(g['galaxy_ra'])-ra)*math.cos(math.radians(de))*3600; n = (float(g['galaxy_dec'])-de)*3600; s = math.hypot(e, n)
    P = [(float(m['east_arcsec']), float(m['north_arcsec']), float(m['gas_percent_of_peak'])) for m in M if m['cloud'] == g['cloud']]
    near = max((p for p in P if math.hypot(p[0]-e, p[1]-n) < 30), key=lambda p: p[2])
    print(f"{g['cloud']} {g['galaxy']}: {s:.0f} arcsec (E {e:+.0f}, N {n:+.0f}), {s/206265*float(g['distance_mpc'])*1000:.0f} kpc (entry: nothing nearer than {float(g['isolation_in_entry_kpc']):.0f}), galaxy minus gas {float(g['galaxy_cz_km_s'])-float(g['gas_cz_km_s']):+.0f} km/s, r {g['r_mag']}; "
          f"strongest gas within 30 arcsec: {near[2]:.0f}% of the peak, {math.hypot(near[0]-e, near[1]-n):.0f} arcsec from the galaxy")
for c, cut in (('J123905-022950', 5), ('J130810+044441', -20)):   # the gap between the two patches, arcsec north of the listed position
    P = [(float(m['east_arcsec']), float(m['north_arcsec']), float(m['gas_percent_of_peak']), float(m['cz_km_s'] or 'nan')) for m in M if m['cloud'] == c]
    print(f"\n{c}: at the listed position {min(P, key=lambda p: math.hypot(p[0], p[1]))[2]:.0f}% of the peak; mean of all gas E {sum(p[0]*p[2] for p in P)/sum(p[2] for p in P):.0f} N {sum(p[1]*p[2] for p in P)/sum(p[2] for p in P):.0f}")
    P = [p for p in P if p[2] >= 10]
    for lab, Q in (('north patch', [p for p in P if p[1] > cut]), ('south patch', [p for p in P if p[1] <= cut])):
        t = sum(p[2] for p in Q); e, n = sum(p[0]*p[2] for p in Q)/t, sum(p[1]*p[2] for p in Q)/t; v = [p for p in Q if p[3] == p[3]]
        print(f"  {lab}: {100*t/sum(p[2] for p in P):.0f}% of the gas (pixels above 10% of the peak), centre E {e:.0f} N {n:.0f} ({math.hypot(e, n):.0f} arcsec), highest {max(p[2] for p in Q):.0f}%, cz {sum(p[2]*p[3] for p in v)/sum(p[2] for p in v):.0f}")
