"""Offline check of corrections.csv: was it dark, and was the field up, at the listed and at the corrected time?  Standard library only."""
import csv, math, os, datetime as dt
from collections import Counter, defaultdict
H = os.path.dirname(os.path.abspath(__file__)); load = lambda f: list(csv.DictReader(open(os.path.join(H, f), encoding='utf8')))
SITE = {'A': ((-30.1683, -70.8042), (-43.9867, 170.4666)), 'B': ((32.7866, -139.5416), (32.7866, -105.82)), 'C': ((42.5033, -71.5583),)*2, 'D': ((32.3044, -106.5942),)*2}
def alt(t, ra, dec, lat, lon):
    n = (t-dt.datetime(2000, 1, 1, 12)).total_seconds()/86400; h = math.radians(280.46062+360.98564737*n+lon-ra); a, d = math.radians(lat), math.radians(dec)
    return math.degrees(math.asin(math.sin(a)*math.sin(d)+math.cos(a)*math.cos(d)*math.cos(h)))
def sun(t, lat, lon):
    n = (t-dt.datetime(2000, 1, 1, 12)).total_seconds()/86400; g = math.radians(357.528+.9856003*n); l = math.radians(280.46+.9856474*n+1.915*math.sin(g)+.02*math.sin(2*g)); e = math.radians(23.439)
    return alt(t, math.degrees(math.atan2(math.cos(e)*math.sin(l), math.cos(l))), math.degrees(math.asin(math.sin(e)*math.sin(l))), lat, lon)
rows = load('corrections.csv'); c = defaultdict(Counter); plates = defaultdict(set)
for r in rows:
    plates['corrected' if r['corrected_mid_ut'] else 'open'].add(r['plate']); b = r['batch'][0]
    if b not in SITE or r['position'] != 'measured from stars': continue
    c[r['batch']]['fields'] += 1
    for k, s in zip(('recorded_mid_ut', 'corrected_mid_ut'), SITE[b]):
        t = dt.datetime.fromisoformat(r[k]); c[r['batch']][k] += sun(t, *s) < -9 and alt(t, float(r['ra']), float(r['dec']), *s) > 10
print('plates corrected', len(plates['corrected']), '| impossible, still open', len(plates['open']-plates['corrected'])+len({r['plate'] for r in load('impossible_times.csv')}))
for k, v in c.items(): print(f"{k}: {v['fields']} measured fields, possible as listed {v['recorded_mid_ut']}, corrected {v['corrected_mid_ut']}")
# second pass: jackets of the plates left open above
J = load('corrections_jackets.csv'); T = dt.datetime.fromisoformat; ut = lambda j: dt.datetime(2000, 1, 1, 12)+dt.timedelta(days=j-2451545)
def ok(t, r, s=-9, a=8): L = float(r['site_lat']), float(r['site_lon_east']); return sun(t, *L) < s and alt(t, float(r['ra']), float(r['dec']), *L) > a
new = {r['plate']: r['status'] for r in J if r['corrected_mid_ut']}; first = {r['plate']: r['status'] for r in rows if r['corrected_mid_ut']}
listed = {r['plate'] for r in J if r['earlier_list'] != 'swap partner'}
print('second pass: open before', len(listed), '| corrected now', len(new), Counter(new.values()), 'of them on the open list', len(set(new) & listed), '| still without a time', len(listed-set(new)))
print('all corrected plates', len({**first, **new}), Counter({**first, **new}.values()))
print('exposures by result', Counter((r['result'], r['status']) for r in J))
print('corrected times in a dark sky with the field up', sum(ok(T(r['corrected_mid_ut']), r, -8, 8) for r in J if r['corrected_mid_ut']), 'of', sum(r['corrected_mid_ut'] != '' for r in J))
S = [r for r in J if r['jacket_mid_jd'] and r['site_lat']]; noon = lambda r: int(float(r['jacket_mid_jd'])+float(r['site_lon_east'])/360)-float(r['site_lon_east'])/360
print('single plates with a jacket time', len(S), '| possible at that time', sum(ok(ut(float(r['jacket_mid_jd'])), r) for r in S), '| at times spread evenly over the same night, noon to noon', round(sum(ok(ut(noon(r)+k/48), r) for r in S for k in range(48))/48, 1))
O = load('overlap.csv'); G = {r['plate'] for r in O}; c = [r for r in O if r['our_mid_ut']]; f = [r for r in c if r['guillochon_status'] == 'confirmed']
print("also in Guillochon's entry", len(G), '| with our time', len({r['plate'] for r in c}), '| his confirmed', len(f), 'agree within 75 min', sum(abs(int(r['ours_minus_his_mid_min'])) <= 75 for r in f), '| our corrected plates new to Skydex', len(set({**first, **new})-G), '| his time where we have none', len({r['plate'] for r in O if not r['our_mid_ut']}))
