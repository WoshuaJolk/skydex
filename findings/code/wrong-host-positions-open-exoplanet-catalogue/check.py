"""Recompute every number in the text from rows.csv, control.csv and totals.csv. Offline, standard library only.
Writes chart.csv."""
import collections, csv, math, os
D = os.path.dirname(os.path.abspath(__file__))
def read(f):
    with open(os.path.join(D, f), encoding='utf-8') as h: return list(csv.DictReader(h))
def sep(a, b, c, d):
    a, b, c, d = map(math.radians, (a, b, c, d))
    return math.degrees(2 * math.asin(math.sqrt(math.sin((d - b) / 2) ** 2 + math.cos(b) * math.cos(d) * math.sin((c - a) / 2) ** 2))) * 3600

rows = read('rows.csv')
by = collections.Counter(r['status'] for r in rows)
print('flagged', len(rows), dict(by))
kinds, chart = collections.Counter(), []
for r in [r for r in rows if r['status'] == 'counted']:
    ra, de = float(r['oec_ra']), float(r['oec_dec'])
    tra, tde = float(r['nea_ra']), float(r['nea_dec'])
    sra, sde = float(r['simbad_ra']), float(r['simbad_dec'])
    off, off2 = sep(ra, de, tra, tde), sep(ra, de, sra, sde)
    assert min(off, off2) > 60 and sep(tra, tde, sra, sde) < 200, r['system']
    assert abs(min(off, off2) - float(r['offset_arcsec'])) <= 1.5, (r['system'], off, off2)
    ra_off = abs((ra - tra + 180) % 360 - 180) * math.cos(math.radians(tde)) * 3600 > 60
    de_off = abs(de - tde) * 3600 > 60
    D0 = int(abs(tde))
    comp = de < 0 and tde < 0 and int(abs(de)) == D0 and abs((abs(de) - D0) + (abs(tde) - D0) - 1) < 0.001
    sign = de_off and abs(de + tde) < 0.01
    if ra_off and de_off: k = 'Both coordinates'
    elif ra_off: k = 'Right ascension'
    elif comp: k = 'Arcminutes add to 60'
    elif sign: k = 'Sign lost'
    else: k = 'Other declination'
    if comp: kinds['all with arcminutes adding to 60'] += 1
    kinds[k] += 1
    chart.append((r['system'], '%.3f' % tde, '%.0f' % off, k))
print('kinds', dict(kinds))
print('offsets over 1 degree', sum(float(c[2]) > 3600 for c in chart), ' over 10 degrees', sum(float(c[2]) > 36000 for c in chart))
with open(os.path.join(D, 'chart.csv'), 'w', newline='', encoding='utf-8') as h:
    w = csv.writer(h, lineterminator='\n'); w.writerow(['system', 'x', 'y', 'kind']); w.writerows(chart)
c = read('control.csv'); t = read('totals.csv')[0]
print('control', sum(r['agrees'] == 'yes' for r in c), 'of', len(c))
print('systems', t['systems_with_position'], ' matched in both', t['matched_both'], ' agree', t['agree_both'])

# Second look (host_checks.csv): the 2MASS name holds the star's position as measured by 2MASS, so it does not depend on Gaia.
# The cause: lines 57 to 62 of exoplaneteu.py in the project's repository oec_external, run on the true declination.
import re
def two_mass(t):
    z = re.match(r'2MASS J(\d\d)(\d\d)(\d\d)(\d\d)([+-])(\d\d)(\d\d)(\d\d)(\d)', t).groups()
    return (15 * (int(z[0]) + int(z[1]) / 60 + int(z[2] + z[3]) / 360000),
            (-1 if z[4] == '-' else 1) * (int(z[5]) + int(z[6]) / 60 + int(z[7] + z[8]) / 36000))
def script(dec):
    minutes = dec % 1 * 60                      # for a negative number Python gives 1 minus the fraction
    return '%+.2i %.2i %.2i' % (dec, minutes, round(minutes % 1 * 60))
def seconds(t):
    a, b, c = t.split(); return abs(float(a)) * 3600 + float(b) * 60 + float(c)
table = {r['system']: r for r in rows}
far = gaia = same = plain = borrowed = imported = 0; dates = []
for h in read('host_checks.csv'):
    r = table[h['system']]; ra, de, true = float(r['oec_ra']), float(r['oec_dec']), float(r['simbad_dec'])
    far += sep(ra, de, *two_mass(h['two_mass'])) > 60 and float(h['smallest_offset_1950_2027_arcsec']) > 60
    if h['gaia_dr4']: gaia += sep(ra, de, float(h['gaia_dr4_ra']), float(h['gaia_dr4_dec'])) > 60
    if de < 0 and true < 0:
        total = seconds(h['oec_declination']) % 3600 + abs(true) * 3600 % 3600
        if int(-de) == int(-true) and abs(total - 3600) <= 3:
            same += 1; imported += h['imported_from_exoplanet_eu'] == 'yes'; dates.append(h['planet_last_update'])
            borrowed += abs(seconds(script(true)) - seconds(h['oec_declination'])) <= 3
print('far from the 2MASS position and at every year 1950 to 2027', far, ' far from the Gaia DR4 position', gaia)
print('minutes and seconds add to 60 within 3 arcsec', same, ' the script gives the listed value within 3 arcsec', borrowed,
      ' imported from exoplanet.eu', imported, ' dated', min(dates), 'to', max(dates))
print('expected by chance among 34 southern systems', round(34 * 6 / 3600, 2))
for n in ('HATS-19', 'HATS-20', 'HATS-21'):
    print(n, table[n]['oec_declination'], ' script:', script(float(table[n]['simbad_dec'])), table[n]['status'])
