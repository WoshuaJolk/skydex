"""Second step after build.py: list the independent supports of each row and set its status.
Usage: python supports.py DOWNLOADS_DIR   (crossid.txt as in build.py; SIMBAD through TAP). Rewrites rows.csv.
A row stays counted only with two supports out of
  fitting name   a name of the same catalogue, one character or swap away, is at the variable in SIMBAD
  brightness     GCVS range in V: SIMBAD's V at the variable is within 0.5 mag of it, the named star's V is not
  name of ...    the written name belongs to another known variable, in the GCVS file itself or in SIMBAD
  (identifier)   another catalogue name in the variable's rows that SIMBAD places within 0.02 deg of it, one per catalogue"""
import collections, csv, io, math, os, re, sys, urllib.parse, urllib.request
D = os.path.dirname(os.path.abspath(__file__))
n = lambda s: ' '.join(s.split())
rows = list(csv.DictReader(open(os.path.join(D, 'rows.csv'), encoding='utf-8')))
names = {r['variable'] for r in rows}; written = {r['written'] for r in rows}
cross, users = collections.defaultdict(list), collections.defaultdict(set)
for l in open(os.path.join(sys.argv[1], 'crossid.txt'), encoding='latin-1'):
    p = l.split('|')
    if len(p) > 1 and '=' in p[1]:
        v, x = n(p[1].split('=', 1)[1]), n(re.sub(r'\s+n\s*$', '', p[0]))
        if v in names: cross[v].append(x)
        if x in written: users[x].add(v)
def fx(x):
    for a, b in ((r'^(Hip|HIP) 0*', 'HIP '), (r'^HD 0*', 'HD '), (r'^BS 0*', 'HR '), (r'^SAO 0*', 'SAO '), (r'^PPM 0*', 'PPM '),
                 (r'^CoD ', 'CD '), (r'^(BD|CD|CPD) ([+-]\d\d) 0*', r'\1\2 '), (r'^GSC (\d+)\.(\d+)', r'GSC \1-\2')): x = re.sub(a, b, x)
    return n(x)
ask = sorted({fx(x) for v in cross for x in cross[v]} | {fx(r['name_that_fits']) for r in rows if r['name_that_fits']})
q = ('SELECT i.id,b.ra,b."dec" FROM ident i JOIN basic b ON b.oid=i.oidref WHERE i.id IN (%s)' % ','.join("'%s'" % a.replace("'", "''") for a in ask))
req = urllib.request.Request('https://simbad.idia.ac.za/simbad/sim-tap/sync', urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q)).encode(), {'User-Agent': 'generic-astro-client'})
pos = {n(d['id']): (float(d['ra']), float(d['dec'])) for d in csv.DictReader(io.StringIO(urllib.request.urlopen(req, timeout=100).read().decode())) if d['ra']}
def at(r, x):
    if fx(x) not in pos: return False
    a, b, c, d = map(math.radians, (float(r['ra']), float(r['dec']), *pos[fx(x)]))
    return math.degrees(2*math.asin(math.sqrt(math.sin((d-b)/2)**2 + math.cos(b)*math.cos(d)*math.sin((c-a)/2)**2))) < 0.02
def num(s):
    m = re.search(r'\d+(\.\d*)?', s); return float(m[0]) if m else None
skip = {'BAY', 'BAY2', 'FLM', 'CSV', 'Zinn', 'Prag'}   # variable lists and letters, not positions of their own
for r in rows:
    s = []
    if r['name_that_fits'] and at(r, r['name_that_fits']): s.append('fitting name')
    lo, hi = num(r['gcvs_max']), num(r['gcvs_min'])
    if r['gcvs_band'] in ('V', 'CV') and lo and hi and r['written_star_V'] and r['object_V']:
        if lo-.5 <= float(r['object_V']) <= hi+.5 and not lo-.5 <= float(r['written_star_V']) <= hi+.5: s.append('brightness')
    other = users[r['written']] - {r['variable']}
    if other: s.append('name of ' + sorted(other)[0])
    elif re.match(r'V\* ', r['written_star']) and n(r['written_star'][3:]) != r['variable']: s.append('name of ' + n(r['written_star'][3:]) + ' (SIMBAD)')
    seen = set()
    for x in cross[r['variable']]:
        c = x.split()[0]
        if x != r['written'] and c not in skip and c not in seen and at(r, x) and fx(x) != fx(r['name_that_fits']): seen.add(c); s.append(x)
    r['supports'] = ';'.join(s)
    if r['status'] == 'counted' and len(s) < 2: r['status'] = 'open'
with open(os.path.join(D, 'rows.csv'), 'w', newline='', encoding='utf-8') as h:
    w = csv.DictWriter(h, list(rows[0])); w.writeheader(); w.writerows(rows)
