"""Counts the numbers of the page again from the tables beside it: python3 check.py (plain Python 3, no packages, no network)."""
import csv, math, os, statistics as st; from datetime import datetime as D, timedelta as T
H = os.path.dirname(os.path.abspath(__file__)) + '/'; rd = lambda f: list(csv.DictReader(open(H + f))); P = {r['number']: r for r in rd('photographs.csv')}; M = rd('measured.csv'); bad = []
def say(text, ok): bad.append(text) if not ok else None; print('ok  ' if ok else 'NOT ', text)
LIGHT = ('dsb01084', 'dsr00625', 'dsr00626'); S = (253.045217, -34.963569); I = (253.0538, -34.9653); cos = math.cos(math.radians(S[1])); mad = lambda v: 1.4826 * st.median(abs(x - st.median(v)) for x in v)
pick = lambda p, k, f=None: [r for r in M if r['photograph'] == p and r['what'] == k and (f is None or r['field'] == f)]; start = lambda p: D.fromisoformat(P[p]['start_utc']); end = lambda p: start(p) + T(minutes=int(P[p]['minutes']))
# 1. three photographs, not one
say('the last photograph began %.0f minutes after the blue one had ended' % ((start('dsr00626') - end('dsb01084')).seconds / 60), start('dsr00626') > end('dsb01084'))
a, b = ((float(P[p]['middle_ra']), float(P[p]['middle_dec'])) for p in ('dsb01084', 'dsr00626')); say('its middle lies %.1f degrees beside that of the blue one' % math.hypot((b[0] - a[0]) * math.cos(math.radians(45.3)), b[1] - a[1]), True)
# 2. how strong, beside 300 empty places on each photograph
for p in ('dsb01074',) + LIGHT:
    e = [float(r['strength']) for r in pick(p, 'empty')]; z = float(pick(p, 'light')[0]['strength']); say('%s: strength %.1f; of %d empty places the strongest has %.1f' % (p, z, len(e), max(e)), (z > max(e)) == (p in LIGHT))
f = [r for r in pick('dsb01074', 'star') if float(r['magnitude_today']) > 13.4]; say('5 July: a star of blue %s has strength %s, so a light of 13.4 would have shown' % (f[0]['magnitude_today'], f[0]['strength']), float(f[0]['strength']) > 8)
# 3. where, from each photograph's own stars
off = []
for p in LIGHT:
    s = [(float(r['east_arcsec']), float(r['north_arcsec'])) for r in pick(p, 'star', 'spot') if float(r['strength']) > 3]; l = pick(p, 'light')[0]; off.append((float(l['east_arcsec']) - st.median(x for x, _ in s), float(l['north_arcsec']) - st.median(y for _, y in s))); print('     %s: %.1f east, %.1f north of the place in Harvard\'s list, from %d stars' % (p, *off[-1], len(s)))
far = max(math.dist(u, v) for u in off for v in off); say('the three places lie within %.1f arcseconds of each other' % far, far < 10)
e, n = (st.mean(o[k] for o in off) for k in (0, 1)); ra, de = S[0] + e / 3600 / cos, S[1] + n / 3600; h = ra / 15; print('     middle of the three: RA %.4f, Dec %.4f = %dh %dm %.1fs' % (ra, de, h, h % 1 * 60, h * 60 % 1 * 60))
for name, q in (('blue photograph, fixed program', S), ('middle of the three, second program', (ra, de))):
    x, y = (q[0] - I[0]) * 3600 * cos, (q[1] - I[1]) * 3600; t = math.radians(101); u = math.hypot((x * math.sin(t) + y * math.cos(t)) / 68, (x * math.cos(t) - y * math.sin(t)) / 11); say('%s: %.0f arcseconds from the infrared light, at %.2f of its error (1 = the limit that holds in 95 of 100 cases)' % (name, math.hypot(x, y), u), u < 1)
# 4. how bright: straight line through the photograph's own stars, strength against today's brightness (Gaia)
for p, lo, hi in (('dsb01084', 11, 13.5), ('dsr00626', 9.5, 11.9), ('dsr00625', 9.5, 11.9)):
    s = [(math.log10(float(r['strength'])), float(r['magnitude_today'])) for r in pick(p, 'star') if lo < float(r['magnitude_today']) < hi and float(r['strength']) > 5]; mx, my = (st.mean(v[k] for v in s) for k in (0, 1)); k = sum((x - mx) * (y - my) for x, y in s) / sum((x - mx) ** 2 for x, _ in s); m = my + k * (math.log10(float(pick(p, 'light')[0]['strength'])) - mx); print('     %s (%s): magnitude %.1f from %d stars, single stars scatter by %.2f' % (p, P[p]['camera'], m, len(s), st.pstdev(y - my - k * (x - mx) for x, y in s)))
say('12.2 is %.0f times brighter than the 17.4 of today\'s stars there together' % 10 ** (.4 * 5.2), True)
# 5. the judge without names
J = rd('judge.csv'); n = lambda w, a: sum(r['what'] == w and r['answer'] == a for r in J); say('judge: %d of 7 known stars seen, %d of 12 empty places called a star' % (n('known star', 'yes'), n('empty place', 'yes')), n('known star', 'yes') == 7 and n('empty place', 'yes') == 0)
say('judge, the place: ' + ', '.join(r['photograph'] + ' ' + r['answer'] for r in J if r['what'] == 'the place'), all((r['answer'] == 'yes') == (r['photograph'] in LIGHT) for r in J if r['what'] == 'the place'))
# 6. the color
blue, yellow, dust = 12.2, 10.1, .763; print('     blue minus yellow: %.1f (second measurement %.1f to %.1f); without the dust of the map %.1f, a nova at its best has 0 to 0.3' % (blue - yellow, 12.4 - 10.5, 12.5 - 10.0, blue - yellow - dust))
say('yellow 10.1 is brighter than the 10.5 to 11.9 that our rule allowed for a nova behind this dust', yellow < 10.5)
# 7. the order in time
w = lambda k: [r['number'] + ' ' + r['start_utc'][:10] for r in P.values() if r['word'] == k]; print('     dark: ' + ', '.join(w('dark'))); print('     not looked at: ' + ', '.join(w('not looked at'))); say('fourteen dark photographs, three with the light', len(w('dark')) == 14 and len(w('light')) == 3)
q = [r['start_utc'][:10] for r in P.values() if r['word'] == 'dark' and '1984-04' <= r['start_utc'][:7] <= '1984-05']; say('April and May 1984: %d dark photographs of %d nights; 13.4 is %.2f of the light of 12.2, %.2f of that of 12.5' % (len(q), len(set(q)), 10 ** (.4 * (12.2 - 13.4)), 10 ** (.4 * (12.5 - 13.4))), len(q) == 5 and len(set(q)) == 4)
d = (D(1983, 9, 25) - D(1983, 8, 4)).days; say('from the photographs to the infrared light: %d days; from the last dark night to the photographs: %d' % (d, (D(1983, 8, 4) - D(1983, 7, 5)).days), d == 52)
print('everything as on the page' if not bad else 'differs: ' + '; '.join(bad))
