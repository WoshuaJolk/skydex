"""Download the RXTE event files and orbit files needed. Usage: 00_fetch.py RAWDIR obsid [obsid ...]
Orbit files cover one UTC day, so the neighboring days are fetched too. Public archive: s3 nasa-heasarc."""
import sys, os, re, urllib.request
from concurrent.futures import ThreadPoolExecutor
B = "https://nasa-heasarc.s3.amazonaws.com/"
AO = {'30411':'AO3','93064':'AO12','95085':'AO14'}
def listing(prefix):
    out, tok = [], ''
    while True:
        x = urllib.request.urlopen(B+"?list-type=2&prefix="+prefix+tok, timeout=60).read().decode()
        out += re.findall(r'<Key>([^<]+)</Key>', x)
        m = re.search(r'<NextContinuationToken>([^<]+)', x)
        if not m: return out
        tok = "&continuation-token="+urllib.parse.quote(m.group(1), safe='')
import urllib.parse
def get(job):
    key, path = job
    if os.path.exists(path): return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = urllib.request.urlopen(B+urllib.parse.quote(key), timeout=300).read()
    with open(path+'.part','wb') as f: f.write(data)
    os.rename(path+'.part', path)
def main(raw, obs):
    jobs = {}
    def one(o):
        p = 'P'+o.split('-')[0]; base = f"xte/data/archive/{AO[p[1:]]}/{p}/{o}/"
        r = []
        for k in listing(base+'pca/')+listing(base+'orbit/'):
            n = os.path.basename(k)
            if n.startswith('SE') and '.evt' in n: r.append((k, f"{raw}/{o}/{n}"))
            if n.startswith('FPorbit'): r.append((k, f"{raw}/orbit/{n}"))
        return r
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(one, obs): jobs.update({p:(k,p) for k,p in r})
    days = {int(re.search(r'Day(\d+)',p).group(1)) for p in jobs if 'FPorbit' in p}
    oe = {os.path.basename(k):k for k in listing("xte/data/archive/OrbitEphem/")} if days else {}
    for d in days:
        for x in (d-1,d,d+1):
            n = f"FPorbit_Day{x:04d}"
            if n in oe: jobs.setdefault(f"{raw}/orbit/{n}", (oe[n], f"{raw}/orbit/{n}"))
    with ThreadPoolExecutor(8) as ex: list(ex.map(get, jobs.values()))
    print(len(jobs), 'files')
if __name__ == '__main__': main(sys.argv[1], sys.argv[2:])
