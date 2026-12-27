"""The host rule: counts catalogue galaxies within 4 directional light radii of each supernova and compares with supernovae.csv.
Needs catalogue/NAME.csv from get_catalogue.py (any number of supernovae). Standard library only.
usage: python host_rule.py [FOLDER]"""
import csv
import math
import os
import sys

STARS = {'1898119612650769822', '-793326304368314022'}  # bright stars that the catalogue lists as galaxies, beside SN 2021fwz and SN 2017ivz (README.md)
folder = sys.argv[1] if len(sys.argv) > 1 else 'catalogue'


def number(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return float('nan')


def galaxies(name, ra, dec):
    """(light radii, separation in arcsec, I_E magnitude) of every galaxy in the cone"""
    out, seen = [], set()
    for r in csv.DictReader(open(f'{folder}/{name}.csv')):
        if r['object_id'] in seen or r['object_id'] in STARS or number(r['vis_det']) != 1 or number(r['spurious_flag']) == 1:
            continue
        seen.add(r['object_id'])
        flux = number(r['flux_segmentation'])
        if not (flux > 0 and number(r['flux_vis_2fwhm_aper']) > 5 * number(r['fluxerr_vis_2fwhm_aper'])):
            continue
        mag = 23.9 - 2.5 * math.log10(flux)
        point = number(r['mumax_minus_mag']) < -2.55 or number(r['point_like_prob']) > .7
        if point and (mag < 22 or r['gaia_id'] not in ('', 'null')):
            continue  # a star
        east = (ra - number(r['right_ascension'])) * math.cos(math.radians(dec)) * 3600  # from the galaxy to the supernova
        north = (dec - number(r['declination'])) * 3600
        a = number(r['semimajor_axis']) * .1  # pixels of 0.1 arcsec
        b = a * (1 - number(r['ellipticity']))
        pa = math.radians(number(r['position_angle']))  # from north through east
        sep = math.hypot(east, north)
        along, across = east * math.sin(pa) + north * math.cos(pa), east * math.cos(pa) - north * math.sin(pa)
        radius = sep / math.hypot(along / a, across / b) if sep > 0 else a
        out.append((sep / math.hypot(radius, .3 / 4), sep, mag))  # 0.3 arcsec at 4 radii allows for the error of the place
    return out


done = wrong = none = 0
for s in csv.DictReader(open('supernovae.csv')):
    if not os.path.exists(f"{folder}/{s['name']}.csv"):
        continue
    near = sorted(g for g in galaxies(s['name'], number(s['ra_deg']), number(s['dec_deg'])) if g[0] < 4)
    done += 1
    none += not near
    if len(near) != int(s['galaxies_within_4_radii']) or (near and abs(near[0][0] - number(s['nearest_light_radii'])) > .02):
        wrong += 1
        print('differs from the table:', s['name'], near[:2])
    if done <= 5:
        print(s['name'], len(near), 'galaxies within 4 light radii; nearest (radii, arcsec, I_E):', [round(v, 2) for v in near[0]] if near else None)
print(f'{done} supernovae read, {none} without a galaxy within 4 light radii, {wrong} differ from supernovae.csv')
