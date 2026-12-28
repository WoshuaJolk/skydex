"""Recomputes the counts quoted in the entry from the tables beside this file. Run: python3 check_numbers.py (standard library only)"""
import csv, os, random, statistics as st
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rows = lambda f: list(csv.DictReader(open(f)))
c, t, h, i, f, l = (rows(x + '.csv') for x in ('candidates', 'typed_alerts_control', 'host_redshift_test', 'infrared_test', 'fading_test', 'line_over_time'))
names = {r['gaia_alert'] for r in c}
print('candidates', len(c), {g: sum(r['grade'] == g for r in c) for g in 'AB'})
z = [float(r['redshift']) for r in c]; m = [float(r['M_G_brightest']) for r in c]
print('redshift %.3f to %.3f, brightest M_G %.1f to %.1f' % (min(z), max(z), max(m), min(m)))
print('place, judged by eye:', {p: sum(r['place_in_galaxy_by_eye'] == p for r in c) for p in ('off centre', 'centre', 'unclear', 'no picture')})
print('first reported by:', {p: sum(r['first_reported_by'] == p for r in c) for p in ('Gaia', 'ATLAS', 'PTSS', 'TNTS', 'MASTER')})
print('without a spectroscopic galaxy redshift:', sum(r['host_redshift_spectroscopic'] == '' for r in c))
print('hydrogen better than metals in the first fit: %d of %d' % (sum(float(r['hydrogen_over_iron_calcium_dchi2']) > 0 for r in c), len(c)))
weak = [r for r in c if float(r['refit_hydrogen_over_metals_dchi2']) < 20]
print('hydrogen better than metals by more than 20 in chi2, first fit: %d; second fit: %d of 34 stronger, %d of 13 weaker' % (sum(float(r['hydrogen_over_iron_calcium_dchi2']) > 20 and r['grade'] == 'A' for r in c), sum(r['grade'] == 'A' and r not in weak for r in c), sum(r['grade'] == 'B' and r not in weak for r in c)))

z = [(float(r['zline']), float(r['zhost'])) for r in h]; ok = sum(abs(a - b) < .01 for a, b in z); random.seed(1); zz = [b for a, b in z]; S = []
for _ in range(5000):
    random.shuffle(zz); S.append(sum(abs(a - b) < .01 for (a, _), b in zip(z, zz)))
print('redshift of the line against the nearest galaxy with a spectrum: %d of %d within 0.01; shuffled galaxies %.1f' % (ok, len(z), st.mean(S)))

print('only the 34 of grade A, which the title and claim count:')
a = [r for r in c if r['grade'] == 'A']; za = [float(r['redshift']) for r in a]; ma = [float(r['M_G_brightest']) for r in a]; ha = [r for r in h if r['Name'] in {q['gaia_alert'] for q in a}]
print('  %d alerts of %s to %s, redshift %.3f to %.3f, brightest M_G %.1f to %.1f' % (len(a), min(r['alert_date'] for r in a)[:4], max(r['alert_date'] for r in a)[:4], min(za), max(za), max(ma), min(ma)))
print('  place, judged by eye:', {p: sum(r['place_in_galaxy_by_eye'] == p for r in a) for p in ('off centre', 'centre', 'unclear', 'no picture')}, '| without a spectroscopic galaxy redshift:', sum(r['host_redshift_spectroscopic'] == '' for r in a))
print('  redshift of the line against the nearest galaxy with a spectrum: %d of %d within 0.01' % (sum(abs(float(r['zline']) - float(r['zhost'])) < .01 for r in ha), len(ha)))
b = [r for r in c if r['grade'] == 'B']; print('  the 13 leads: redshift %.3f to %.3f, brightest M_G %.1f to %.1f' % (min(float(r['redshift']) for r in b), max(float(r['redshift']) for r in b), max(float(r['M_G_brightest']) for r in b), min(float(r['M_G_brightest']) for r in b)))

gas = lambda r: r['gaia_type'] in ('SN IIn', 'SN Ia-CSM') or 'CSM' in r['type_latest_supernovae_list']
p = [r for r in t if r['passes'] == 'True']; print('typed alerts:', len(t), '| passing the rule:', len(p))
for lab, q in (('IIn or Ia with gas', gas), ('ordinary II, IIP, IIL', lambda r: r['gaia_type'] in ('SN II', 'SN IIP', 'SN IIL')), ('tidal disruptions', lambda r: r['gaia_type'] == 'TDE'), ('quasars, blazars, active nuclei', lambda r: r['gaia_type'] in ('QSO', 'AGN', 'BL Lac'))):
    q = [r for r in t if q(r)]; print('  %s: %d of %d pass' % (lab, sum(r in p for r in q), len(q)))
pa = [r for r in p if r['grade'] == 'A']; no_h = [r for r in t if r['gaia_type'].startswith(('SN Ia', 'SN Ib', 'SN Ic', 'SN IIb')) and not gas(r)]
print('  passing at grade A: %d | IIn or Ia with gas: %d | Ia, Ib, Ic, IIb: %d of %d | the others:' % (len(pa), sum(gas(r) for r in pa), sum(r in pa for r in no_h), len(no_h)), [r['name'] for r in pa if not gas(r)])
published = {'SN2018evt', 'SN2019cmv', 'SN2019meh', 'SN2019cqc'}   # Ia with gas; three hydrogen-rich superluminous supernovae: see README.md
print('  passing and listed or published as hydrogen-rich with gas:', sum(gas(r) or r['name'] in published for r in p), '| the others:', [r['name'] for r in p if not gas(r) and r['name'] not in published])

for g in ('candidate A', 'candidate B', 'Ia, Ib, Ic, IIb', 'hydrogen-poor superluminous'):
    v = [float(r['fade_mag']) for r in f if r['group'] == g]; print('fading to days 150-250, %s: %d alerts, %.1f to %.1f mag, median %.1f' % (g, len(v), min(v), max(v), st.median(v)))
print('  typed Ia, Ib, Ic, IIb that faded by less than 2.0:', [(r['gaia_alert'], r['fade_mag']) for r in f if r['group'] == 'Ia, Ib, Ic, IIb' and float(r['fade_mag']) < 2])

crit = {1: 10.83, 2: 13.82, 3: 16.27, 4: 18.47}; n = change = 0     # chi2 that chance exceeds once in 1000 times
for a in sorted(names):
    q = [(float(r['line_flux']), float(r['error'])) for r in l if r['gaia_alert'] == a and int(r['day_from']) >= 100]
    if len(q) < 2: continue
    w = [1 / (e * e + (.1 * x) ** 2) for x, e in q]; mean = sum(x * u for (x, e), u in zip(q, w)) / sum(w); n += 1; change += sum((x - mean) ** 2 * u for (x, e), u in zip(q, w)) > crit[len(q) - 1]
print('strength of the line itself changes after day 100: %d of %d' % (change, n))
k = [r for r in i if r['gaia_alert'] in names]; print('late infrared brightening: %d of %d, second count %d' % (sum(r['late_brightening'] == 'True' for r in k), len(k), sum(r['late_brightening_second_count'] == 'True' for r in k)))
