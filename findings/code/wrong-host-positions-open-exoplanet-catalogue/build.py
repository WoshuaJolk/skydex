"""Make rows.csv and control.csv: Open Exoplanet Catalogue system positions against the NASA Exoplanet Archive and SIMBAD.
Run from any directory:  python build.py <empty download directory> <output directory>   (needs the network)."""
import csv, gzip, io, math, random, re, sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET, os

dl, out = sys.argv[1], sys.argv[2]
UA = {'User-Agent': 'generic-astro-client'}
def get(url, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    return urllib.request.urlopen(urllib.request.Request(url, body, UA), timeout=300).read()
def cached(name, url, data=None):
    p = os.path.join(dl, name)
    if not os.path.exists(p):
        with open(p, 'wb') as h: h.write(get(url, data))
    with open(p, 'rb') as h: return h.read()

oec = ET.fromstring(gzip.decompress(cached('systems.xml.gz', 'https://github.com/OpenExoplanetCatalogue/oec_gzip/raw/master/systems.xml.gz')))
q = 'select distinct hostname,hd_name,hip_name,tic_id,gaia_dr3_id,ra,dec,sy_pmra,sy_pmdec from pscomppars'
nea_csv = cached('nea.csv', 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync?' + urllib.parse.urlencode({'query': q, 'format': 'csv'}))

def norm(s): return ' '.join(s.split())
def key(s): return norm(s).lower()
nea = {}
for r in csv.DictReader(io.StringIO(nea_csv.decode('utf-8'))):
    for f in ('hostname', 'hd_name', 'hip_name', 'tic_id', 'gaia_dr3_id'):
        if r[f]: nea.setdefault(key(r[f]), {})[r['hostname']] = r

systems = []
for s in oec.iter('system'):
    ra, de = s.findtext('rightascension'), s.findtext('declination')
    if not ra or not de: continue
    a = [float(x) for x in ra.split()]
    b = [abs(float(x)) for x in de.split()]
    pos = (15 * (a[0] + a[1] / 60 + a[2] / 3600), (-1 if de.strip().startswith('-') else 1) * (b[0] + b[1] / 60 + b[2] / 3600))
    names = [norm(s.findtext('name'))]
    for t in s.iter():
        if t.tag in ('star', 'binary'): names += [norm(n.text) for n in t.findall('name') if n.text]
    systems.append((names[0], list(dict.fromkeys(names)), pos, norm(ra), norm(de)))

ids = sorted({n for _, names, *_ in systems for n in names})
sim = {}
for k in range(0, len(ids), 4000):
    p = os.path.join('simbad_%02d.csv' % (k // 4000))
    adql = ('SELECT i.id, b.main_id, b.ra, b."dec", b.pmra, b.pmdec FROM ident i JOIN basic b ON b.oid = i.oidref WHERE i.id IN (' +
            ','.join("'" + n.replace("'", "''") + "'" for n in ids[k:k + 4000]) + ')')
    new = not os.path.exists(os.path.join(dl, p))
    text = cached(p, 'https://simbad.idia.ac.za/simbad/sim-tap/sync', {'request': 'doQuery', 'lang': 'adql', 'format': 'csv', 'query': adql}).decode('utf-8')
    assert text.startswith('id,'), 'SIMBAD did not answer with a table'
    for r in csv.DictReader(io.StringIO(text)):
        if r['ra']: sim[key(r['id'])] = r
    if new: time.sleep(2)

def sep(a, b):
    x, y, z, w = map(math.radians, (a[0], a[1], b[0], b[1]))
    return math.degrees(2 * math.asin(math.sqrt(math.sin((w - y) / 2) ** 2 + math.cos(y) * math.cos(w) * math.sin((z - x) / 2) ** 2))) * 3600
def motion(a, b):                       # arcsec in 30 years
    return 30 * math.hypot(float(a or 0), float(b or 0)) / 1000
def number(v): return '%.6f' % v

rows, matched = [], []
for name, names, pos, ra_text, de_text in systems:
    N = {h: r for n in names for h, r in nea.get(key(n), {}).items()}
    S = [sim[key(n)] for n in names if key(n) in sim]
    if not N and not S: continue
    ns = [(r, sep(pos, (float(r['ra']), float(r['dec']))), motion(r['sy_pmra'], r['sy_pmdec'])) for r in N.values()]
    ss = [(r, sep(pos, (float(r['ra']), float(r['dec']))), motion(r['pmra'], r['pmdec'])) for r in S]
    if N and S: matched.append((name, all(d <= 60 + m for _, d, m in ns + ss)))
    if not any(d > 60 + m for _, d, m in ns + ss): continue
    nfar = bool(ns) and all(d > 60 + m for _, d, m in ns)
    sfar = bool(ss) and all(d > 60 + m for _, d, m in ss)
    pair = next(((n, s) for n, _, mn in ns for s, _, ms in ss
                 if sep((float(n['ra']), float(n['dec'])), (float(s['ra']), float(s['dec']))) <= 30 + max(mn, ms)), None)
    if nfar and sfar and pair: status = 'counted'
    elif nfar and not ss: status = 'open: NASA archive only'
    elif sfar and not ns: status = 'open: SIMBAD only'
    elif nfar and sfar: status = 'open: the two sources differ'
    else: status = 'not counted: a match of another name agrees'
    n = pair[0] if pair else (ns[0][0] if ns else None)
    s = pair[1] if pair else (ss[0][0] if ss else None)
    rows.append(dict(system=name, oec_rightascension=ra_text, oec_declination=de_text, oec_ra=number(pos[0]), oec_dec=number(pos[1]),
                     nea_host=n['hostname'] if n else '', nea_ra=number(float(n['ra'])) if n else '', nea_dec=number(float(n['dec'])) if n else '',
                     simbad_main_id=norm(s['main_id']) if s else '', simbad_ra=number(float(s['ra'])) if s else '', simbad_dec=number(float(s['dec'])) if s else '',
                     offset_arcsec='%.0f' % min(d for _, d, _ in ns + ss), status=status))

os.makedirs(out, exist_ok=True)
def write(f, rs):
    with open(os.path.join(out, f), 'w', newline='', encoding='utf-8') as h:
        w = csv.DictWriter(h, list(rs[0]), lineterminator='\n'); w.writeheader(); w.writerows(rs)
write('rows.csv', sorted(rows, key=lambda r: r['system']))
sample = random.Random(1).sample(sorted(matched), 50)
write('control.csv', [dict(system=n, agrees='yes' if ok else 'no') for n, ok in sample])
write('totals.csv', [dict(systems_with_position=len(systems), matched_both=len(matched), agree_both=sum(ok for _, ok in matched))])
print(len(systems), len(matched), sum(ok for _, ok in matched), sum(ok for n, ok in sample))
import collections; print(collections.Counter(r['status'] for r in rows))
