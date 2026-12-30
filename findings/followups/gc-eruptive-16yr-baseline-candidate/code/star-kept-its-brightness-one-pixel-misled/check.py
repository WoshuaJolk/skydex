"""Counts the numbers of the follow-up again from the tables beside this file. Plain Python, no network. Run: python3 check.py"""
import csv, math, os, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
wrong = 0

def table(name):
    with open(os.path.join(HERE, name), newline='') as f:
        return list(csv.DictReader(f))

def say(text, found, written):
    global wrong
    ok = found == written
    wrong += not ok
    print('%-6s %s: %s%s' % ('ok' if ok else 'WRONG', text, found, '' if ok else ' (the text says %s)' % (written,)))

# 1. the star in each exposure and in the sum
star = {(r['filter'], r['picture']): r for r in table('star.csv')}
for band, written in (('f213', ['13.92', '13.92', '13.90', '11.77']), ('f184', ['13.94', '13.93', '13.91', '13.98'])):
    say('the star as Ks, ' + band, [star[band, p]['as_ks'] for p in ('exposure 1', 'exposure 2', 'exposure 3', 'sum')], written)
color = lambda p: '%.2f' % (float(star['f184', p]['ab']) - float(star['f213', p]['ab']))
say('F184 - F213 in the exposures and in the sum', [color(p) for p in ('exposure 1', 'exposure 2', 'exposure 3', 'sum')], ['0.22', '0.22', '0.21', '2.42'])
say('flags of the star in the sum', [int(star[b, 'sum'][k]) for b in ('f213', 'f184') for k in ('psf_flags', 'warning_flags', 'image_flags')], [0] * 6)
say('"saturated" in the F213 exposures', [int(star['f213', 'exposure %d' % n]['image_flags']) & 2 for n in (1, 2, 3)], [0, 0, 0])
extra = []
for size in ('0.1', '0.2', '0.4', '0.8', '1.6'):
    k = 'light_%s_arcsec' % size
    extra.append((float(star['f213', 'sum'][k]) - statistics.median(float(star['f213', 'exposure %d' % n][k]) for n in (1, 2, 3))) / 1e6)
say('extra light in the five circles, million nanojansky', ['%.1f' % min(extra), '%.1f' % max(extra)], ['2.9', '3.0'])

# 2. the pixel
px = {(int(r['column']), int(r['line'])): (float(r['value']), float(r['weight'])) for r in table('pixels.csv')}
x, y = max(px, key=lambda p: px[p][0])
say('brightest pixel of the sum, its column and line, its weight', [round(px[x, y][0]), x, y, '%.1f' % px[x, y][1]], [43866, 3329, 1765, '-0.4'])
near = [px[x + i, y + j][0] for i in range(-2, 3) for j in range(-2, 3) if (i, j) != (0, 0)]
say('the 24 pixels around it', [round(min(near)), round(max(near))], [-729, 780])
say('pixels with a negative weight', sum(w < 0 for _, w in px.values()), 8)
far = [w for p, (_, w) in px.items() if max(abs(p[0] - x), abs(p[1] - y)) > 3]
say('weights more than 3 pixels away, the text says 60 to 100', [round(min(far)), round(max(far))], [61, 101])
say('light of this pixel, million nanojansky', '%.1f' % (px[x, y][0] * 1e15 * math.radians(1.527083630145169e-05) ** 2 / 1e6), '3.1')

# 3. how often it happens
b = [(float(r['exposures_ab']), float(r['sum_ab']) - float(r['exposures_ab']), r['flags_in_sum'] != '0', r['saturated_in_an_exposure'] == '1') for r in table('bright-stars.csv')]
up, down = [r for r in b if r[1] < -1], [r for r in b if r[1] > 1]
say('stars; too bright, of these without a flag; too faint, of these without a flag', [len(b), len(up), sum(not r[2] for r in up), len(down), sum(not r[2] for r in down)], [2409, 39, 3, 39, 39])
sat = [r for r in b if r[3]]
say('"saturated" in an exposure, wrong ones among them; the others, wrong ones among them', [len(sat), sum(abs(r[1]) > 1 for r in sat), len(b) - len(sat), sum(abs(r[1]) > 1 and not r[3] for r in b)], [790, 77, 1619, 1])
part = [r for r in b if 14.5 <= r[0] < 16]
say('AB 14.5 to 16: stars, more than 1 magnitude too faint, more than 1.5, wrong both ways', [len(part), sum(r[1] > 1 for r in part), sum(r[1] > 1.5 for r in part), sum(abs(r[1]) > 1 for r in part)], [1013, 39, 1, 78])
say('half a magnitude as the mark: too bright, too faint', [sum(r[1] < -0.5 for r in b), sum(r[1] > 0.5 for r in b)], [41, 218])

# 4. the rule of the page
s = [(float(r['vista_ks']), float(r['roman_sum']), float(r['roman_exposures']), float(r['column_in_sum']), float(r['line_in_sum']), r['flag_in_sum'] == '1', r['negative_weight'] == '1') for r in table('stars.csv')]
step = lambda new, old: 1 if old - new >= 1.4999 else -1 if new - old >= 1.4999 else 0
S, E = [step(r[1], r[0]) for r in s], [step(r[2], r[0]) for r in s]
say('stars; sum up and down; exposures up and down', [len(s), S.count(1), S.count(-1), E.count(1), E.count(-1)], [3231, 1, 22, 0, 14])
only = [r for r, a, e in zip(s, S, E) if a == -1 and e != -1]
edge = [r for r in only if r[3] > 4996 or r[4] < 2]
say('fade only in the sum, of these on the edge of the picture, of these without a flag', [len(only), len(edge), sum(not r[5] for r in edge)], [9, 6, 2])
say('the other three: fade in the sum, in the exposures', sorted(('%.2f' % (r[1] - r[0]), '%.2f' % (r[2] - r[0])) for r in only if r not in edge), [('1.50', '1.41'), ('1.56', '1.48'), ('1.62', '1.47')])
say('fade only in the exposures', sum(e == -1 and a != -1 for a, e in zip(S, E)), 1)
calm = [r for r, a, e in zip(s, S, E) if a == 0 and e == 0]
say('unchanged stars, with a negative weight', [len(calm), sum(r[6] for r in calm)], [3207, 31])

# 5. stars as bright as the eruption would be
K, seen, good, flagged = table('known-answer.csv'), [], 0, 0
for n in '123':
    rows = [r for r in K if r['light_exposure_' + n]]
    seen.append(len(rows))
    good += sum(abs(float(r['light_exposure_' + n]) - float(r['k_2mass'])) < 0.7 for r in rows)
    flagged += sum(r['saturated_exposure_' + n] == '1' for r in rows)
say('2MASS stars; inside each exposure; looks; light within 0.7; "saturated"', [len(K), seen, sum(seen), good, flagged], [97, [82, 95, 30], 207, 206, 207])

# 6. the limit, by the formula of the page (95 percent: 4.74 for one event, 3.00 for none)
say('eruptions per year in 100,000 stars', ['%.1f' % (n / (17611 * 13.5) * 1e5) for n in (4.74, 3.0)], ['2.0', '1.3'])
say('duty cycle in percent (437 young stars, 50 years)', ['%.1f' % (100 * 50 * n / (437 * 13.5)) for n in (4.74, 3.0)], ['4.0', '2.5'])

# 7. the places
def galactic(a, d):
    a, d, A, D = map(math.radians, (a, d, 192.85948, 27.12825))
    b = math.asin(math.sin(d) * math.sin(D) + math.cos(d) * math.cos(D) * math.cos(a - A))
    l = math.radians(122.93192) - math.atan2(math.cos(d) * math.sin(a - A), math.sin(d) * math.cos(D) - math.cos(d) * math.sin(D) * math.cos(a - A))
    return (math.degrees(l) + 180) % 360 - 180, math.degrees(b)
l, bb = galactic(266.776618, -29.469774)
say('l and b of the star', ['%.3f' % l, '%.3f' % bb], ['-0.287', '-0.554'])
say('arcminutes to the l and b of the page', '%.0f' % (60 * math.hypot(l + 0.27, bb + 0.56)), '1')
L, B = galactic(267.35, -29.06)
say('degrees between the two places of the page', '%.2f' % math.hypot(L + 0.27, B + 0.56), '0.63')
print('everything agrees' if not wrong else '%d numbers do not agree' % wrong)
raise SystemExit(bool(wrong))
