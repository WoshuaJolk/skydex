"""Recomputes the quoted numbers from the tables in this folder. Standard library only: python3 check.py"""
import csv
D = [{k: float(v) if v else None for k, v in r.items()} for r in csv.DictReader(open('offsets_by_declination.csv'))]
side = lambda x: f"{abs(x):.1f} {'north' if x > 0 else 'south'}"; ew = lambda x: f"{abs(x):.1f} {'east' if x > 0 else 'west'}"
print('Median position of the nearest galaxy (and of the ALFALFA source) relative to the FASHI DR2 position, arcsec')
for r in D:
    a = f"   ALFALFA {side(r['alfalfa_north'])}, {ew(r['alfalfa_east'])} (n {r['n_alfalfa']:.0f})" if r['n_alfalfa'] else ''
    print(f"  Dec {r['dec_from']:+.0f} to {r['dec_to']:+.0f}: n {r['n_galaxies']:5.0f}  {side(r['galaxy_north'])}, {ew(r['galaxy_east'])}{a}")
pick = lambda a, b, c: [r[c] for r in D if a <= r['dec_from'] and r['dec_to'] <= b]
print('Dec -10 to +15, north:', min(pick(-10, 15, 'galaxy_north')), 'to', max(pick(-10, 15, 'galaxy_north')), '; Dec 20 to 55, north:', min(pick(20, 55, 'galaxy_north')), 'to', max(pick(20, 55, 'galaxy_north')))
print('Dec -15 to +40, east:', min(pick(-15, 40, 'galaxy_east')), 'to', max(pick(-15, 40, 'galaxy_east')))
print('largest change of the north-south median when only sources with one galaxy are used:', max(round(abs(r['galaxy_north']-r['single_north']), 1) for r in D))
N = {r['what']: float(r['number']) for r in csv.DictReader(open('counts.csv'))}
for k, v in N.items(): print(f'  {k}: {v:g}')
print(f"chance matches: {100*N['matches after moving the FASHI positions by 0.3 degrees']/N['of these with a galaxy within 50 km/s and 170 arcsec']:.1f}%")
q = [r for r in csv.DictReader(open('galaxy_distances.csv'))]; n = sum(int(r['n_galaxies']) for r in q)
for r in q: print(f"  nearest galaxy {r['arcsec_from']}-{r['arcsec_to']} arcsec away: {r['n_galaxies']} of {n} ({r['percent']}%), south quarter {100*int(r['south_quarter'])/int(r['n_galaxies']):.0f}%, north quarter {100*int(r['north_quarter'])/int(r['n_galaxies']):.0f}%")
