"""tables.py FOLDER : makes stars.csv, comparison-stars.csv and roman-places.csv from public tables. Needs only plain Python.
FOLDER holds the code folders of two Skydex pages: hst-roman-22yr-cosmos-proper-motions-halo-wds-bds ("the list", Brian Jordan) and
roman-hst-cosmos-faint-proper-motion-candidates ("the first list", @pmcao, Anna Cao, Alex Cao). Webb's places come from measurements.json beside this file.
Hubble's day: the first list gives it for its stars; all stars of one Hubble picture (hst_field) have the same day, so it is passed on by picture. Where no day is known, 2004.35 is used."""
import csv, json, math, os, sys
from statistics import median
HERE = os.path.dirname(os.path.abspath(__file__)); F = sys.argv[1]; read = lambda *p: list(csv.DictReader(open(os.path.join(F, *p)))); num = lambda s: float(s) if s not in ('', 'nan', 'None', None) else float('nan')
LIST, FIRST = 'hst-roman-22yr-cosmos-proper-motions-halo-wds-bds', 'roman-hst-cosmos-faint-proper-motion-candidates'
movers = {r['hst_number'] + '_' + r['rom_id']: r for r in read(LIST, 'cosmos_3epoch_confirmed_movers.csv')}; gaia = read(LIST, 'gaia_dr4_blind_controls.csv'); first = read(FIRST, 'cosmos_pm_catalog.csv'); M = json.load(open(os.path.join(HERE, 'measurements.json')))
place = [(num(p['ra_roman']), num(p['dec_roman'])) for p in first]; cells = {}
for k, (a, d) in enumerate(place): cells.setdefault((int(a * 1200), int(d * 1200)), []).append(k)
def in_first(r):
    "the same star in the first list: Roman's place within 0.3 arcseconds"
    a, d = num(r['ra_rom']), num(r['dec_rom']); i, j = int(a * 1200), int(d * 1200); c = math.cos(math.radians(d)); L = [(math.hypot((place[k][0] - a) * c, place[k][1] - d) * 3600, k) for x in (-1, 0, 1) for y in (-1, 0, 1) for k in cells.get((i + x, j + y), ())]
    return first[min(L)[1]] if L and min(L)[0] < .3 else None
every = list({(r['hst_number'], r['rom_id']): r for r in list(movers.values()) + gaia}.values()); day = {}
for r in every:
    p = in_first(r)
    if p: day[r['hst_field']] = num(p['t_acs'])
for q in read(FIRST, 'cosmos_candidates.csv'):        # fast stars of the first list that aren't in its catalog
    for r in every:
        if r['hst_field'] not in day and math.hypot((num(q['ra_roman']) - num(r['ra_rom'])) * math.cos(math.radians(num(q['dec_roman']))), num(q['dec_roman']) - num(r['dec_rom'])) * 3600 < .5: day[r['hst_field']] = num(q['t_acs'])
def webb(w, start):
    "Hubble to Webb, milliarcseconds a year: middle of Webb's pictures, how far the pictures lie apart, their number"
    v = [(x[5][0] / (x[1] - start), x[5][1] / (x[1] - start)) for x in w if x[3] is not None and x[3] < .15]
    return ['%.2f' % median(q[0] for q in v), '%.2f' % median(q[1] for q in v), '%.2f' % math.hypot(max(q[0] for q in v) - min(q[0] for q in v), max(q[1] for q in v) - min(q[1] for q in v)), len(v)] if v else ['', '', '', 0]
def out(name, head, rows): c = csv.writer(open(os.path.join(HERE, name), 'w', newline=''), lineterminator='\n'); c.writerow(head.split()); c.writerows(rows)
W = {s[0]: s for s in M['list658']}; LOOK = {'2358_179357': 'outside', '2362_125418': 'outside', '261_1091': 'outside', '265_6286': 'outside', '361_2969': 'there, roughly', '386_4406': 'there, roughly', '435_7849': 'there, roughly', '373_1343': 'there, roughly', '43_4381': 'there, roughly', '83_10606': 'there, roughly', '185_24374': 'there, roughly', '169_41880': 'there', '1814_534498': 'there', '2701_260067': 'there'}
rows = []
for n, r in movers.items():
    if math.hypot(num(r['pmra']), num(r['pmdec'])) * 22.49 / 1000 < .25: continue
    t = day.get(r['hst_field']); s = W.get(n); p = in_first(r); rows.append([n, r['ra_hst_raw'], r['dec_hst_raw'], r['i814'], r['final_class'], r['skydex_provenance'], r['in_gaia'], r['dtheta_arcsec'], r['rom_n_tot'], '%.2f' % num(r['rom_rms_mas']), r['pmra'], r['pmdec'], '%.2f' % t if t else '', *(webb(s[6], t or 2004.35) if s and s[3] else ['', '', '', 0]), *((p['name'], p['pmra_cosdec'], p['pmdec']) if p else ('', '', '')), LOOK.get(n, '')])
out('stars.csv', 'hst_number_rom_id ra_2004 dec_2004 i814 page_class page_provenance in_gaia jump_arcsec roman_detections roman_rms_mas listed_pmra listed_pmdec hubble_year webb_pmra webb_pmdec webb_spread webb_pictures first_list_name first_list_pmra first_list_pmdec look_at_the_picture', rows)
W = {s[0]: s for s in M['gaia315']}; rows = []
for r in gaia:
    n = r['gaia_source_id']; s = W.get(n); p = in_first(r); t = day.get(r['hst_field']); rows.append([n, '%.2f' % num(r['gaia_g']), r['rom_n_tot'], '%.2f' % num(r['rom_rms_mas']), *('%.3f' % num(r[k]) for k in ('pmra', 'pmdec', 'gaia_pmra', 'gaia_pmdec', 'gaia_pmra_err', 'gaia_pmdec_err')), '%.2f' % t if t else '', *(webb(s[6], t or 2004.35) if s and s[3] else ['', '', '', 0]), *((p['pmra_cosdec'], p['pmdec']) if p else ('', ''))])
out('comparison-stars.csv', 'gaia_dr4 gaia_g roman_detections roman_rms_mas listed_pmra listed_pmdec gaia_pmra gaia_pmdec gaia_pmra_error gaia_pmdec_error hubble_year webb_pmra webb_pmdec webb_spread webb_pictures first_list_pmra first_list_pmdec', rows)
rows = []
for r in every:
    p = in_first(r)
    if not p: continue
    c = math.cos(math.radians(num(r['dec_rom']))); dt = num(p['t_roman']) - num(p['t_acs']); H = (num(p['ra_roman']) - num(p['pmra_cosdec']) * dt / 3.6e6 / c, num(p['dec_roman']) - num(p['pmdec']) * dt / 3.6e6)        # Hubble's place in Roman's frame, by the first list
    rows.append([r['hst_number'] + '_' + r['rom_id'], p['name'], r['i814'][:7], r['rom_n_tot'], '%.2f' % num(r['rom_rms_mas']), *('%.1f' % v for v in ((num(r['ra_rom']) - num(p['ra_roman'])) * c * 3.6e6, (num(r['dec_rom']) - num(p['dec_roman'])) * 3.6e6, (num(r['ra_hst_corr']) - H[0]) * c * 3.6e6, (num(r['dec_hst_corr']) - H[1]) * 3.6e6))])
out('roman-places.csv', 'hst_number_rom_id first_list_name i814 roman_detections roman_rms_mas roman_ra_mas roman_dec_mas hubble_ra_mas hubble_dec_mas', rows)
