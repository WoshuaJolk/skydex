"""Make older.csv: the same 74 rows in archived copies of jmdc.jmmc.fr (Internet Archive).
Run from any directory:  python older.py <download directory> <output directory>   (needs the network)."""
import csv, html, io, os, re, sys, time, urllib.request
dl, out = sys.argv[1], sys.argv[2]
def cached(name, url):
    p = os.path.join(dl, name)
    if not os.path.exists(p):
        data = urllib.request.urlopen(urllib.request.Request('https://web.archive.org/web/' + url, headers={'User-Agent': 'generic-astro-client'}), timeout=120).read()
        with open(p, 'wb') as h: h.write(data)
        time.sleep(3)
    return open(p, encoding='utf-8', errors='replace').read()
def page(t):
    for m in re.findall(r'<tr>(.*?)</tr>', t, re.S):
        c = [html.unescape(re.sub('<[^>]+>', '', x)).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', m, re.S)]
        if len(c) >= 12: yield c
BIB, LD = '2009MNRAS.394.1925V', {}
for day, rows in (('2021-10-17', page(cached('h2021.html', '20211017062100id_/http://jmdc.jmmc.fr/'))),
                  ('2022-06-22', page(cached('h2022.html', '20220622090201id_/http://jmdc.jmmc.fr/'))),
                  ('2025-07-12', csv.reader(io.StringIO(cached('c2025.csv', '20250712092914id_/http://jmdc.jmmc.fr/export_csv'))))):
    for c in rows:
        if len(c) > 10 and c[10] == BIB: LD.setdefault(c[0].replace(' ', ''), {})[day] = '%.3f' % float(c[3])
with open(os.path.join(out, 'older.csv'), 'w', newline='', encoding='utf-8') as h:
    w = csv.writer(h, lineterminator='\n'); days = ['2021-10-17', '2022-06-22', '2025-07-12']
    w.writerow(['star'] + ['ld_' + d for d in days])
    for s in sorted(LD): w.writerow([s] + [LD[s].get(d, '') for d in days])
