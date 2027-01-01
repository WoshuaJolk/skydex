"""Make rows.csv: VizieR II/345 against the current JMDC file and the paper's tables 6 and 7.
Run from any directory:  python build.py <empty download directory> <output directory>   (needs the network and pdftotext)."""
import csv, io, os, re, subprocess, sys, time, urllib.request
dl, out = sys.argv[1], sys.argv[2]
def cached(name, url):
    p = os.path.join(dl, name)
    if not os.path.exists(p):
        data = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'generic-astro-client'}), timeout=300).read()
        with open(p, 'wb') as h: h.write(data)
        time.sleep(3)
    return p
viz = cached('jmdc_vizier.tsv', 'https://vizier.idia.ac.za/viz-bin/asu-tsv?-source=II/345/jmdc&-out.all&-out.max=unlimited')
now = cached('jmdc_current.csv', 'https://jmdc.jmmc.fr/export_csv')
pdf = cached('paper.pdf', 'https://arxiv.org/pdf/0811.4239')
txt = os.path.join(dl, 'paper.txt')
subprocess.run(['pdftotext', '-f', '10', '-l', '11', '-raw', pdf, txt], check=True)

name = lambda s: re.sub(r'\s+', '', s).upper()
L = [l.rstrip('\n') for l in open(viz, encoding='utf-8', errors='replace') if not l.startswith('#') and l.strip()]
head = L[0].split('\t')
V = [dict(zip(head, [x.strip() for x in l.split('\t')])) for l in L[3:]]
R = list(csv.reader(open(now, encoding='utf-8', errors='replace', newline='')))
J = [dict(zip(R[0], [x.strip() for x in r])) for r in R[1:] if len(r) >= 12]
paper = {}
for l in open(txt, encoding='utf-8', errors='replace'):
    m = re.match(r'(HD|HIP) (\d+) ', l)
    if not m: continue
    pairs = re.findall(r'(\d+\.\d+) \S{1,3} (\d+\.\d+)', l)      # value +/- error: UD first, then LD
    ratio = re.search(r' (1\.0\d\d) \d+\.\d+ \S{1,3} \d+\.\d+', l)    # the factor stands just before the LD value
    if len(pairs) >= 2 and ratio: paper[m[1] + m[2]] = (pairs[0][0], ratio[1], pairs[1][0], pairs[1][1])

BIB = '2009MNRAS.394.1925V'
def num(x):
    try: return float(x)
    except ValueError: return None
partner = {name(r['ID1']): r for r in J if r['BIBCODE'] == BIB}
same = differ = unmatched = 0
other = []
for r in V:
    m = [j for j in J if name(j['ID1']) == name(r['ID1']) and j['BIBCODE'] == r['BibCode']
         and (num(j['UD_DIAM']) is None and num(r['UDdiam']) is None or
              None not in (num(j['UD_DIAM']), num(r['UDdiam'])) and abs(num(j['UD_DIAM']) - num(r['UDdiam'])) < 0.002)]
    if not m: unmatched += 1
    elif any(num(j['LD_DIAM']) == num(r['LDdiam']) is None or
             None not in (num(j['LD_DIAM']), num(r['LDdiam'])) and abs(num(j['LD_DIAM']) - num(r['LDdiam'])) < 0.002 for j in m): same += 1
    else:
        differ += 1
        if r['BibCode'] != BIB: other.append(r['recno'])
rows = []
for r in V:
    if r['BibCode'] != BIB: continue
    k = name(r['ID1']); p = paper[k]; j = partner[k]
    rows.append(dict(recno=r['recno'], star=r['ID1'], vizier_ud=r['UDdiam'], vizier_ld=r['LDdiam'], vizier_e_ld=r['e_LDdiam'],
                     vizier_mu_lambda=r['mu-lambda'], current_ud=j['UD_DIAM'], current_ld='%.3f' % float(j['LD_DIAM']),
                     paper_ud=p[0], paper_ratio=p[1], paper_ld=p[2], paper_e_ld=p[3]))
os.makedirs(out, exist_ok=True)
def write(f, rs):
    with open(os.path.join(out, f), 'w', newline='', encoding='utf-8') as h:
        w = csv.DictWriter(h, list(rs[0]), lineterminator='\n'); w.writeheader(); w.writerows(rs)
write('rows.csv', rows)
write('totals.csv', [dict(vizier_rows=len(V), current_rows=len(J), same_ld=same, different_ld=differ,
                          different_from_other_papers=len(other), no_partner=unmatched)])
print(len(rows), len(paper), len(V), len(J), same, differ, other, unmatched)
