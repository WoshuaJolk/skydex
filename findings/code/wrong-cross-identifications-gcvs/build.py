"""Make rows.csv from downloads. Usage: python build.py DOWNLOADS_DIR
DOWNLOADS_DIR holds
  gcvs5.txt, crossid.txt  from http://www.sai.msu.su/gcvs/gcvs/gcvs5/ and .../gcvs/iv/
  nsv.tsv   VizieR B/gcvs/nsv_cat  (NSV, m_NSV, RAJ2000, DEJ2000)
  hip.tsv   VizieR I/239 (HIP, _RAJ2000, _DEJ2000)      hd.tsv  VizieR III/135A (HD, _RAJ2000, _DEJ2000)
  sao.tsv   VizieR I/131A (SAO, _RAJ2000, _DEJ2000)     bsc.tsv VizieR V/50 (HR, RAJ2000, DEJ2000)
and needs SIMBAD (TAP) while it runs. Standard library only."""
import collections, csv, io, json, math, os, random, re, sys, time, urllib.parse, urllib.request
D = sys.argv[1]
def path(f): return os.path.join(D, f)
def norm(s): return ' '.join(s.split())
def sep(a, b):  # degrees
    x, y, z, w = map(math.radians, [*a, *b])
    return math.degrees(2*math.asin(math.sqrt(math.sin((w-y)/2)**2 + math.cos(y)*math.cos(w)*math.sin((z-x)/2)**2)))
def tsv(f):
    L = [l.rstrip('\n').split('\t') for l in open(path(f), encoding='utf-8', errors='replace') if l.strip() and not l.startswith('#')]
    h = [x.strip() for x in L[0]]
    return [dict(zip(h, [x.strip() for x in l])) for l in L[3:]]
def sex(a, b):
    x = [float(v) for v in a.split()]; y = [abs(float(v)) for v in b.split()]
    return 15*(x[0] + x[1]/60 + (x[2] if len(x) > 2 else 0)/3600), (-1 if b.startswith('-') else 1)*(y[0] + y[1]/60 + (y[2] if len(y) > 2 else 0)/3600)

cat = {}
for key, f in (('HIP', 'hip.tsv'), ('HD', 'hd.tsv'), ('SAO', 'sao.tsv'), ('HR', 'bsc.tsv')):
    cat[key] = {}
    for r in tsv(f):
        a, b = r.get('_RAJ2000') or r.get('RAJ2000'), r.get('_DEJ2000') or r.get('DEJ2000')
        if a: cat[key][int(r[key])] = sex(a, b) if ' ' in a else (float(a), float(b))

var = {}   # name -> position, type, magnitudes, band
for l in open(path('gcvs5.txt'), encoding='latin-1'):
    p = l.split('|')
    if len(p) < 10: continue
    m = re.match(r'\s*(\d\d)(\d\d)(\d\d(?:\.\d+)?)\s*([+-])(\d\d)(\d\d)(\d\d(?:\.\d+)?)', p[2])
    if m:
        pos = (15*(int(m[1]) + int(m[2])/60 + float(m[3])/3600), (int(m[5]) + int(m[6])/60 + float(m[7])/3600)*(-1 if m[4] == '-' else 1))
        var[norm(p[1].replace('*', ''))] = dict(pos=pos, max=p[4].strip(), min=p[5].strip(), band=p[7].strip())
for r in tsv('nsv.tsv'):
    if r['RAJ2000']:
        for name in ('NSV %05d%s' % (int(r['NSV']), r['m_NSV']), 'NSV %d%s' % (int(r['NSV']), r['m_NSV'])):
            var.setdefault(name, dict(pos=sex(r['RAJ2000'], r['DEJ2000']), max='', min='', band=''))
ids = []
for l in open(path('crossid.txt'), encoding='latin-1'):
    p = l.split('|')
    if len(p) > 1 and '=' in p[1]: ids.append((norm(re.sub(r'\s+n\s*$', '', p[0].strip())), norm(p[1].split('=', 1)[1])))
others = collections.defaultdict(list)
for n, v in ids: others[v].append(n)

def fx(n):  # the spelling SIMBAD takes
    for a, b in ((r'^(Hip|HIP) 0*', 'HIP '), (r'^HD 0*', 'HD '), (r'^BS 0*', 'HR '), (r'^SAO 0*', 'SAO '), (r'^PPM 0*', 'PPM '),
                 (r'^(BD|CoD|CPD) ([+-]\d\d) 0*', r'\1\2 '), (r'^GSC (\d+)\.(\d+)', r'GSC \1-\2')):
        n = re.sub(a, b, n)
    return n
def precess(pos, year):
    t = (year - 2000)/100; r, d = map(math.radians, pos)
    return pos[0] + 1.281*t + 0.5567*t*math.sin(r)*math.tan(d), pos[1] + 0.5567*t*math.cos(r)
def in_name(n):  # position written into the name itself, and the limit in degrees
    m = re.match(r'(?:2MASS|1RXS|1SWASP|ASAS|CRTS|SDSS|ROTSE1|NSVS)\s*J?\s*(\d{6}(?:\.\d+)?)([+-])(\d{4,6}(?:\.\d+)?)', n)
    if m:
        a, b = m[1], m[3]
        return (15*(int(a[:2]) + int(a[2:4])/60 + float(a[4:])/3600),
                (int(b[:2]) + int(b[2:4])/60 + (float(b[4:])/3600 if len(b) > 4 else 0))*(-1 if m[2] == '-' else 1)), 1
    return None, None
def iras(n):  # B1950 position in an IRAS name
    m = re.match(r'IRAS (\d\d)(\d{3})([+-])(\d\d)(\d\d)', n)
    return m and (15*(int(m[1]) + int(m[2])/600), (int(m[4]) + int(m[5])/60)*(-1 if m[3] == '-' else 1))

# 1. scan: which identifiers lie away from their variable
far, gsc, checked, bad = {}, collections.defaultdict(list), collections.Counter(), collections.Counter()
def note(cls, n, v, off, ok):
    checked[cls] += 1
    if not ok: bad[cls] += 1; far[v, n] = abs(off)
for n, v in ids:
    if v not in var: continue
    p = var[v]['pos']
    m = re.match(r'(HD|Hip|HIP|SAO|BS) (\d+)$', n)
    if m:
        key = {'Hip': 'HIP', 'BS': 'HR'}.get(m[1], m[1]); u = int(m[2])
        if u in cat[key]: d = sep(p, cat[key][u]); note(key, n, v, d, d <= 1)
        continue
    m = re.match(r'(BD|CoD|CPD) ([+-])(\d\d) ', n)
    if m:   # declination zone, with one degree to spare
        off = precess(p, 1855 if m[1] == 'BD' else 1875)[1]*(-1 if m[2] == '-' else 1) - int(m[3])
        note(m[1] + ' zone', n, v, off, -1 <= off <= 2); continue
    q, lim = in_name(n)
    if q: d = sep(p, q); note('name', n, v, d, d <= lim); continue
    if iras(n): d = sep(precess(p, 1950), iras(n)); note('IRAS', n, v, d, d <= 1); continue
    m = re.match(r'GSC (\d{5})\.', n)
    if m: gsc[m[1]].append((p, n, v))
for L in gsc.values():
    if len(L) < 3: continue
    mid = tuple(sorted(x[0][i] for x in L)[len(L)//2] for i in (0, 1))
    for p, n, v in L: d = sep(p, mid); note('GSC region', n, v, d, d <= 8)

def simbad(query):
    time.sleep(1)
    data = urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=query)).encode()
    req = urllib.request.Request('https://simbad.idia.ac.za/simbad/sim-tap/sync', data, {'User-Agent': 'generic-astro-client'})
    return list(csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=300).read().decode())))
def lookup(names):
    names = sorted(set(names)); out = {}
    for k in range(0, len(names), 4000):
        q = ','.join("'%s'" % x.replace("'", "''") for x in names[k:k+4000])
        for r in simbad('SELECT i.id,b.oid,b.ra,b."dec",b.main_id,f.V FROM ident i JOIN basic b ON b.oid=i.oidref '
                        'LEFT JOIN allfluxes f ON f.oidref=b.oid WHERE i.id IN (%s)' % q):
            if r['ra']: out[norm(r['id'])] = ((float(r['ra']), float(r['dec'])), r['main_id'], float(r['V']) if r['V'] else None, r['oid'])
    return out

# BD names are also looked up in SIMBAD (catches faults inside the right zone)
bd = [(n, v) for n, v in ids if v in var and re.match(r'BD [+-]\d\d ', n)]
S = lookup([fx(n) for n, v in bd])
found = [(n, v) for n, v in bd if norm(fx(n)) in S]
agree = [(n, v) for n, v in found if sep(S[norm(fx(n))][0], var[v]['pos']) <= 1]
for n, v in found:
    if (n, v) not in agree: far.setdefault((v, n), None)
print('checked', dict(checked), 'away', dict(bad), 'BD in SIMBAD', len(found), 'agree', len(agree), 'identifier rows', len(ids))

# 2. what SIMBAD has at each flagged variable, and for each written name
S.update(lookup([fx(n) for v, n in far]))
objects = {}
keys = sorted(far)
for k in range(0, len(keys), 22):
    w = ' OR '.join("1=CONTAINS(POINT('ICRS',b.ra,b.\"dec\"),CIRCLE('ICRS',%.6f,%.6f,0.003))" % var[v]['pos'] for v, n in keys[k:k+22])
    for r in simbad('SELECT b.oid,b.ra,b."dec",b.main_id,f.V,i.id FROM basic b JOIN ident i ON i.oidref=b.oid '
                    'LEFT JOIN allfluxes f ON f.oidref=b.oid WHERE ' + w):
        o = objects.setdefault(r['oid'], dict(pos=(float(r['ra']), float(r['dec'])), main=r['main_id'], V=float(r['V']) if r['V'] else None, ids=set()))
        o['ids'].add(norm(r['id']))

# 3. name against position
def key(n):
    m = re.match(r'(BD|CoD|CD|CPD)\s*([+-])\s*(\d\d)\s+0*(\d+)', n)
    if m: return ('CD' if m[1] == 'CoD' else m[1]), m[2] + m[3] + m[4].zfill(5)
    p, rest = n.split()[0], n[len(n.split()[0]):]
    p = {'Hip': 'HIP', 'BS': 'HR'}.get(p, p)
    rest = re.sub(r'\s', '', rest).replace('-', '.') if p == 'GSC' else re.sub(r'\s', '', rest)
    width = {'HIP': 6, 'HR': 5, 'SAO': 6}.get(p)
    return p, rest.zfill(width) if width else rest
def one_apart(a, b):  # same catalogue; one character, or two neighbours swapped
    (p, x), (q, y) = key(a), key(b)
    if p != q or len(x) != len(y): return ''
    d = [i for i in range(len(x)) if x[i] != y[i]]
    if len(d) == 1: return 'sign' if x[d[0]] in '+-' else 'one character or a swap'
    if len(d) == 2 and d[1] == d[0] + 1 and x[d[0]] == y[d[1]] and x[d[1]] == y[d[0]]: return 'one character or a swap'
    return ''
def num(s):
    m = re.search(r'-?\d+(\.\d+)?', s); return float(m[0]) if m else None

rows = []
for v, n in keys:
    g = var[v]; p = g['pos']
    vname = norm(v if v.startswith('NSV') else 'V* ' + re.sub(r'^V0+', 'V', v))
    same = {fx(i) for i in others[v] if i != n} | {vname}
    near = [o for o in objects.values() if sep(o['pos'], p) < 0.003]
    near.sort(key=lambda o: (vname not in o['ids'], -len(same & o['ids']), sep(o['pos'], p)))
    at = near[0] if near else None
    s = S.get(norm(fx(n)))
    tied = bool(at and norm(fx(n)) in at['ids'])
    m = re.match(r'(HD|Hip|HIP|SAO|BS) (\d+)$', n)
    own = m and cat[{'Hip': 'HIP', 'BS': 'HR'}.get(m[1], m[1])].get(int(m[2]))
    where, source = None, ''
    if s and not tied: where, source = s[0], 'SIMBAD'
    elif own: where, source = own, 'catalogue position'
    elif in_name(n)[0]: where, source = in_name(n)[0], 'coordinates in the name'
    if where: off = sep(where, p)
    else:
        off = far[v, n]
        source = 'GSC region' if n.startswith('GSC') else 'declination zone' if re.match(r'(BD|CoD|CPD)', n) else 'coordinates in the name'
    # other identifiers of the same variable whose own position falls on it
    on = []
    for i in others[v]:
        if i == n or (v, i) in far: continue
        m = re.match(r'(HD|Hip|HIP|SAO|BS) (\d+)$', i)
        q = m and cat[{'Hip': 'HIP', 'BS': 'HR'}.get(m[1], m[1])].get(int(m[2]))
        if q and sep(q, p) <= (1/6 if m[1] == 'HD' else 1/60): on.append(i)
        elif in_name(i)[0] and sep(in_name(i)[0], p) <= 1/60: on.append(i)
        elif iras(i) and sep(precess(p, 1950), iras(i)) <= 0.15: on.append(i)
    fits = []
    if at:
        family = 'CD' if n.startswith('CoD') else {'Hip': 'HIP', 'BS': 'HR'}.get(n.split()[0], n.split()[0])
        fits = sorted(i for i in at['ids'] if i.startswith(family) and i != norm(fx(n)) and one_apart(n, i))
    if not fits and n.split()[0] in ('Hip', 'HIP'):
        fits = [i for i in others[v] if i != n and (v, i) not in far and one_apart(n, i)]
    fit = fits[0] if fits else ''
    kind = one_apart(n, fit) if fit else ''
    if not fit:
        m = re.match(r'(BD|CoD|CPD) \+', n)
        kind = 'plus sign for a southern star, no name shown' if m and -24 < p[1] < -1 else 'other'
    lo, hi = num(g['max']), num(g['min'])
    def fits_mag(V):
        if V is None or lo is None or g['band'] != 'V': return None
        return lo - 0.5 <= V <= (hi if hi and hi > lo else lo + 1) + 0.5
    ev = ('a' if fit else '') + ('b' if at and s and fits_mag(at['V']) and fits_mag(s[2]) is False else '') + ('c' if on else '')
    status = 'counted' if ev else 'open'
    if off is not None and 0.9 < off < 1.05: status = 'dropped (borderline)'
    rows.append(dict(variable=v, ra=round(p[0], 6), dec=round(p[1], 6), written=n,
        written_ra='' if not where else round(where[0], 6), written_dec='' if not where else round(where[1], 6),
        offset_deg='' if off is None else round(off, 2), offset_from=source,
        written_star=s[1] if s and not tied else '', written_star_V=s[2] if s and not tied and s[2] is not None else '',
        gcvs_max=g['max'], gcvs_min=g['min'], gcvs_band=g['band'], object_at_variable=at['main'] if at else '',
        object_V=at['V'] if at and at['V'] is not None else '', name_that_fits=fit, kind=kind, other_positions=';'.join(on),
        simbad_ties_written_name_to_variable='yes' if tied else 'no', evidence=ev, status=status))
rows.sort(key=lambda r: (r['status'], r['kind'], r['variable'], r['written']))
here = os.path.dirname(os.path.abspath(__file__))
def save(f, table):
    with open(os.path.join(here, f), 'w', newline='', encoding='utf-8') as h:
        w = csv.DictWriter(h, fieldnames=list(table[0]), lineterminator='\n'); w.writeheader(); w.writerows(table)
save('rows.csv', rows)
table = [dict(check=c, names=checked[c], agree=checked[c] - bad[c]) for c in sorted(checked)]
table.append(dict(check='BD in SIMBAD', names=len(found), agree=len(agree)))
table.append(dict(check='all identifier rows in crossid.txt', names=len(ids), agree=''))
rnd = random.Random(1)
table.append(dict(check='control: 50 random BD rows in SIMBAD', names=50, agree=sum(x in set(agree) for x in rnd.sample(found, 50))))
save('control.csv', table)
print(collections.Counter(r['status'] for r in rows), collections.Counter(r['kind'] for r in rows if r['status'] == 'counted'))
