"""Counts every number of the follow-up again from the tables in this folder, from the entry's own catalog and logs,
and from one table of our entry candidate-kinds-for-556-untyped-lights (the larger test).
Plain Python 3, some seconds:  python3 recount.py"""
import collections, csv, datetime, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, '..', '..', '..', '..', 'code', 'gaia-dr4-unlisted-transients')
LARGER = os.path.join(HERE, '..', '..', '..', '..', 'code', 'candidate-kinds-for-556-untyped-lights')


def read(name, folder=HERE):
    with open(os.path.join(folder, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def middle(v):
    v = sorted(v)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def day(mjd):
    return (datetime.date(1858, 11, 17) + datetime.timedelta(int(mjd))).isoformat()


def distance_modulus(z, steps=400):
    """flat universe, 70 km/s/Mpc, 0.3 matter"""
    s = sum(1 / math.sqrt(.3 * (1 + z * (k + .5) / steps) ** 3 + .7) for k in range(steps)) * z / steps
    return 5 * math.log10(s * 299792.458 / 70 * (1 + z)) + 25


lights, kinds, answer = read('lights.csv'), read('kinds.csv'), read('answer.csv')
page = {r['designation'].split()[-1]: r for r in read('catalog.csv', PAGE)}
by_id = {r['gaia_dr4_source_id']: r for r in lights}
counted = [r for r in lights if r['counted_on_page'] == 'yes']
assert set(by_id) == set(page) and all((page[i]['counted'] == 'yes') == (by_id[i]['counted_on_page'] == 'yes') for i in page)
LEAD, EARLIER = '6454113708651731456', 'gaia-supernovae-missed-or-untyped-2014-2020'

print('1. THE LIGHTS                                          all  counted')


def row(text, test):
    print(f'   {text:50s}{sum(map(bool, map(test, lights))):5d}{sum(map(bool, map(test, counted))):9d}')


here = lambda r: r['spectra_read_in'] == 'here' and r['gaia_dr4_source_id'] != LEAD
row('in the catalog', lambda r: 1)
row('read here, without the lead', here)
row('   look like type Ia', lambda r: here(r) and r['candidate_kind'] == 'type Ia')
row('   look like core collapse', lambda r: here(r) and r['candidate_kind'] == 'core collapse')
row('   unclear', lambda r: here(r) and not r['candidate_kind'])
row('candidate kind in our earlier entry', lambda r: r['spectra_read_in'] == EARLIER and r['candidate_kind'])
row('   read there and unclear', lambda r: r['spectra_read_in'] == EARLIER and not r['candidate_kind'])
row('kind only from others', lambda r: r['kind_by_others'] and not r['candidate_kind'])
row('with a kind by anybody', lambda r: r['kind_by_others'] or r['candidate_kind'])
row('class SN in Gaia DR3 (2022)', lambda r: r['gaia_dr3_class_2022'])
row('fainter than G 19 in the catalog', lambda r: float(r['brightest_G']) > 19)
row('   of these read in our earlier entry', lambda r: float(r['brightest_G']) > 19 and r['spectra_read_in'])
words = collections.Counter(r['word'] for r in answer if r['gaia_dr4_source_id'] != LEAD)
print('   the same from answer.csv:', dict(words), '| the lead:', [r['word'] for r in answer if r['gaia_dr4_source_id'] == LEAD])
print('   of the 87, class SN in Gaia DR3:', sum(by_id[r['gaia_dr4_source_id']]['gaia_dr3_class_2022'] != '' for r in kinds))

print('2. KINDS GIVEN BEFORE')
lang = read('kinds-by-brandon-lang.csv')
same = {'type Ia': 'type Ia', 'type II': 'core collapse'}
print('   Brandon Lang, lights of this catalog:', len(lang), '| both name a kind:', sum(r['our_word'] != 'unclear' for r in lang),
      '| the same:', sum(same[r['lang_kind']] == r['our_word'] for r in lang), '| unclear to us:', sum(r['our_word'] == 'unclear' for r in lang))
print('   official type since 28 December:', [(r['name_in_langs_table'], r['lang_kind'], 'ours: ' + r['our_word']) for r in lang if r['official_type_since_28_december']])
before = [r for r in kinds if r['kind_given_before_by']]
print('   of the 87 with a kind from Lang:', len(before), [(r['gaia_dr4_source_id'], r['kind']) for r in before], '| left:', len(kinds) - len(before))

print('3. THE TEST ON 353 KNOWN LIGHTS')
test = read('test.csv')
for name, part in (('all', test), ('two nights', [r for r in test if r['nights'] == '2'])):
    c = collections.Counter((r['known_kind'], r['our_word']) for r in part)
    print(f'   {name}:', len(part), 'lights;', '; '.join(f'{a} called {b}: {n}' for (a, b), n in sorted(c.items())))
sn = [r for r in test if r['known_kind'] in ('type Ia', 'core collapse')]
got = [r for r in sn if r['our_word'] != 'unclear']
print('   known supernovae', len(sn), '| with a kind', len(got), '| the right one', sum(r['our_word'] == r['known_kind'] for r in got), '| left unclear: %.0f in 100' % (100 * (1 - len(got) / len(sn))))
other = [r for r in test if r['known_kind'] == 'no supernova']
assert all(r['our_word'] == 'unclear' for r in other)
for text, n in (('that could be read', sum(not r['not_read_because'] for r in other)), ('with those that could not be read', len(other))):
    top = 1 - .05 ** (1 / n)
    print(f'   0 of {n} others {text} called a supernova: up to {100 * top:.1f} in 100 can hide behind that (95 percent), of 288 lights up to {int(288 * top)}')
larger = read('known.csv', LARGER)
assert not {r['gaia_dr4_source_id'] for r in larger} & {r['gaia_dr4_source_id'] for r in test}, 'a light is in both tests'
more = [r for r in larger if r['known_kind'] == 'no supernova' and r['nights_used']]
assert not any(r['our_word'] in ('type Ia', 'collapsed star') for r in more)
faint = [r for r in more if float(r['brightest_G']) >= 18]
print('   the larger test, others that could be read:', len(more), '| called a supernova: 0 | brighter than 18:', len(more) - len(faint), '| fainter:', len(faint))
near = [r for r in other if not r['not_read_because']]
assert all(float(r['dimmed_to_G']) >= 18 for r in near)
n = len(near) + len(faint)
top = 1 - .05 ** (1 / n)
print(f'   0 of {n} others fainter than 18, both tests together: up to {100 * top:.1f} in 100, of 288 lights up to {int(288 * top)}')
print('   of the 288 lights, fainter than 18:', sum(float(r['G']) >= 18 for r in answer if r['gaia_dr4_source_id'] != LEAD))

print('4. DISTANCES')
g = read('galaxies.csv')
pairs = [(float(r['redshift']), float(r['galaxy_redshift'])) for r in g]
hits = sum(abs(a - b) <= .015 for a, b in pairs)
print('   measured galaxies within 15 arcseconds:', len(g), '| agree within 0.015:', hits, '| largest difference %.3f' % max(abs(a - b) for a, b in pairs))
print('   galaxies exchanged among the lights: %.1f agree on average' % (sum(abs(a - b) <= .015 for a, _ in pairs for _, b in pairs) / len(pairs)), end='')
random.seed(85)
z, best = [b for _, b in pairs], 0
for _ in range(10000):
    random.shuffle(z)
    best = max(best, sum(abs(a - b) <= .015 for (a, _), b in zip(pairs, z)))
print(', at most', best, 'in 10,000 tries')
print('   seen on two nights:', sum(r['nights'] == '2' for r in g), '| agree:', sum(r['nights'] == '2' and abs(float(r['redshift']) - float(r['galaxy_redshift'])) <= .015 for r in g))
print('   galaxy redshifts in the catalog for the 87:', dict(collections.Counter(r['galaxy_redshift_is'] for r in kinds if r['galaxy_redshift'])))
print('   at the end of our scale:', sum(r['at_the_edge'] == 'yes' for r in kinds), '| redshifts', min(float(r['redshift']) for r in kinds), 'to', max(float(r['redshift']) for r in kinds))

print('5. TRUE BRIGHTNESS FROM THE GALAXY\'S DISTANCE ALONE (-18.5 or brighter)')
true = {r['gaia_dr4_source_id']: float(r['brightest_G']) - distance_modulus(float(r['galaxy_redshift'])) for r in g}
for k in ('type Ia', 'core collapse'):
    m = [true[r['gaia_dr4_source_id']] for r in g if r['kind'] == k]
    n = [float(r['true_brightness']) for r in read('known-brightness.csv') if r['kind'] == k]
    print(f'   {k}: {sum(x <= -18.5 for x in m)} of {len(m)} | known ones: {sum(x <= -18.5 for x in n)} of {len(n)}')
two = [true[r['gaia_dr4_source_id']] for r in g if r['nights'] == '2']
print('   seen on two nights:', sum(x <= -18.5 for x in two), 'of', len(two))
first = {r['gaia_dr4_source_id']: float(r['redshift_first_program']) for r in kinds}
print('   by the redshifts of the first program: largest difference %.4f' % max(abs(first[r['gaia_dr4_source_id']] - float(r['galaxy_redshift'])) for r in g))


def chance(share):
    "7 or more of 11 at -18.5 or brighter, if this share of the 11 are core collapses and all are like the known ones"
    p = share * 14 / 109 + (1 - share) * 49 / 101
    return sum(math.comb(11, j) * p ** j * (1 - p) ** (11 - j) for j in range(7, 12))


print('   7 or more of 11 still happens in 5 of 100 cases if this share of them are core collapses: %.3f' % max(s / 1000 for s in range(1001) if chance(s / 1000) >= .05))

print('6. LIGHTS SEEN ON TWO NIGHTS')
t = [r for r in answer if r['nights'] == '2' and r['gaia_dr4_source_id'] != LEAD]
ia = [r for r in test if r['nights'] == '2' and r['known_kind'] == 'type Ia']
share = sum(r['our_word'] == 'type Ia' for r in ia) / len(ia)
print('   read:', len(t), dict(collections.Counter(r['word'] for r in t)), f'| if all were type Ia, the test with dimmed lights expects {share * len(t):.0f}')
print('   the larger test, known lights as Gaia saw them (two_nights.csv):')
two = read('two_nights.csv')
COLUMNS = ('brightest_G', 'signal', 'days_between', 'stray_share', 'got_the_word')
group = {k: [[float(r[c]) for c in COLUMNS] for r in two if r['group'] == k] for k in ('one of the 93', 'type Ia', 'core collapse')}
usable = {r['gaia_dr4_source_id'] for r in two if r['group'] == 'one of the 93'}
print('     ', {k: f'{len(v)} lights, {sum(r[4] for r in v):.0f} with the word' for k, v in group.items()},
      '| of the 93 without a usable spectrum:', [r['gaia_dr4_source_id'] for r in t if r['gaia_dr4_source_id'] not in usable])
for k in group:
    passes = [int(r['passes_used']) for r in two if r['group'] == k]
    print(f'      {k}: {sum(passes) / len(passes):.1f} usable spectra each')


def terms(r, use):
    "brightness, signal, days between the nights and stray light, each with its square"
    v = (r[0] - 18.3, math.log10(r[1] / 40), math.log10(max(r[2], .5) / 20), math.log10(max(r[3], .01) / .15))
    return [1.] + [x for c in use for x in (v[c], v[c] ** 2)]


def p(b, x):
    return 1 / (1 + math.exp(-max(-30, min(30, sum(map(lambda u, w: u * w, b, x))))))


def solve(a, y):
    a = [r[:] + [v] for r, v in zip(a, y)]
    n = len(a)
    for i in range(n):
        k = max(range(i, n), key=lambda j: abs(a[j][i]))
        a[i], a[k] = a[k], a[i]
        for j in range(i + 1, n):
            f = a[j][i] / a[i][i]
            a[j] = [u - f * w for u, w in zip(a[j], a[i])]
    out = [0.] * n
    for i in reversed(range(n)):
        out[i] = (a[i][n] - sum(a[i][j] * out[j] for j in range(i + 1, n))) / a[i][i]
    return out


def curve(rows, start=None):
    "a smooth (logistic) curve for the chance to get the word: rows of (terms, got the word)"
    n = len(rows[0][0])
    b = start or [0.] * n
    for _ in range(50):
        slope, bend = [-.01 * v for v in b], [[.01 * (i == j) for j in range(n)] for i in range(n)]
        for x, y in rows:
            q = p(b, x)
            w = q * (1 - q)
            for i in range(n):
                slope[i] += x[i] * (y - q)
                f = w * x[i]
                row_i = bend[i]
                for j in range(i, n):
                    row_i[j] += f * x[j]
        step = solve([[bend[min(i, j)][max(i, j)] for j in range(n)] for i in range(n)], slope)
        b = [u + v for u, v in zip(b, step)]
        if max(map(abs, step)) < 1e-6:
            break
    return b


random.seed(93)
for text, use in (('by brightness alone', (0,)), ('by brightness, signal, days and stray light', (0, 1, 2, 3))):
    asked = [terms(r, use) for r in group['one of the 93']]
    for k in ('type Ia', 'core collapse'):
        known = [(terms(r, use), r[4]) for r in group[k]]
        b = curve(known)
        many = sorted(sum(p(c, x) for x in asked) for c in (curve(random.choices(known, k=len(known)), b) for _ in range(200)))
        print(f'      {text}: if all were {k}, {sum(p(b, x) for x in asked):.0f} with that word (95 in 100: about {many[4]:.0f} to {many[-5]:.0f})')

print('7. ALERTS OF ZTF AT SIX DROPPED LIGHTS')
alerts = read('ztf-alerts.csv')
for z in dict.fromkeys(r['ztf_object'] for r in alerts):
    a = [r for r in alerts if r['ztf_object'] == z]
    i = a[0]['gaia_dr4_source_id']
    print(f"   {z} at {i}: {len(a)} alerts, {sum(r['isdiffpos'] == '-1' for r in a)} negative, {day(float(a[0]['mjd']))} to {day(float(a[-1]['mjd']))}, "
          f"middle distance {middle([float(r['arcsec_from_gaia']) for r in a]):.1f} arcsec | Gaia saw the light {page[i]['date_first']} to {page[i]['date_last']}")
    r_band = [r for r in a if r['band'] == 'r']
    if len(a) > 1:
        late = sorted(float(r['magnitude']) for r in r_band if float(r['mjd']) >= 58484)
        print(f"      missing light in red: first alert {r_band[0]['magnitude']}, from 2019 on {middle(late):.2f} (90 of 100 between {late[len(late) // 20]:.2f} and {late[-1 - len(late) // 20]:.2f})")

print('8. NAMES')
log = [r for r in read('known_check_log_first_run.csv', PAGE) if r['service'] == 'tns' and r['n_within_5as'] not in ('', '0')]
print('   matches at the name server in the first log:', [(r['source_id'], r['nearest'], 'catalog: ' + page[r['source_id']]['reg_tns']) for r in log])
AB = [r for r in lights if r['tier'] in ('A', 'B') and r['name_server_reached_in_first_run'] == 'no']
free = [r for r in AB if not r['name_server_entry_within_5_arcsec']]
print('   tier A or B, name server not reached in the first run:', len(AB), '| no entry within 5 arcsec:', len(free),
      '| of these asked by the page in its 10 arcsec search:', sum(page[r['gaia_dr4_source_id']]['tns_recheck_10as'] != '' for r in free))
print('   matches of these in the other lists of the catalog:', sum(page[r['gaia_dr4_source_id']][k] not in ('none', 'not reached') for r in free for k in page[LEAD] if k.startswith('reg_')))
second = {r['source_id'] for r in read('known_check_log_recheck.csv', PAGE)}
print('   of these in the log of the second look:', sum(r['gaia_dr4_source_id'] in second for r in free))
for tier in ('AB', 'C'):
    print(f'   entries, tier {" or ".join(tier)}, name server not reached in the first run:' if tier == 'AB' else '   entries, tier C:')
    for r in lights:
        if r['tier'] in tier and r['name_server_entry_within_5_arcsec'] and (tier == 'C' or r['name_server_reached_in_first_run'] == 'no'):
            i = r['gaia_dr4_source_id']
            print('     ', i, r['name_server_entry_within_5_arcsec'], '| Gaia', page[i]['date_first'], 'to', page[i]['date_last'])
