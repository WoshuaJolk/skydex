"""Downloads the catalogues (about 0.7 GB). Read for this entry on 2026-12-29 and 30."""
import gzip, os, time, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get("DATA", os.path.join(HERE, "data")); CATS = "https://vizier.cfa.harvard.edu/ftp/cats/I/"


def get(name, url, data=None):
    f = os.path.join(DATA, name); os.makedirs(os.path.dirname(f), exist_ok=True)
    if os.path.exists(f): return f
    for k in range(6):
        try:
            t = urllib.request.urlopen(url, urllib.parse.urlencode(data).encode() if data else None, timeout=600).read()
            if data and not t.startswith(b"ra,"): raise ValueError(t[:200])
            break
        except Exception as e: print(name, repr(e)[:150], flush=True); time.sleep(10 * (k + 1))
    else: raise SystemExit("no " + name)
    open(f + ".part", "wb").write(gzip.compress(t) if data else t); os.rename(f + ".part", f); print(name, os.path.getsize(f), flush=True); return f


if __name__ == "__main__":
    for z in "n00 n10 n20 n30 n40 n50 n60 p00 p10 p20 p30 p40 p50 p60".split(): get(f"ac/ac_{z}.dat.gz", f"{CATS}275/ac_{z}.dat.gz")          # AC 2000.2, Urban et al. 2001
    for k in range(1, 6): get(f"roeser/f{k}.gz", f"{CATS}154/f{k}.gz")                                                                       # zones -2 to +31 plate by plate, Roeser 1990
    for n in ("21A/f05-11", "21A/f11-17", "21A/f18-24", "21A/f25-31", "22A/catalog"): get("strasbourg/%s.gz" % n[4:], f"{CATS}{n}.gz")            # the older version of these zones, Lacroute and Valbousquet 1974-1981
    for k in range(20): get("tycho/tyc2.dat.%02d.gz" % k, f"{CATS}259/tyc2.dat.%02d.gz" % k)                                                 # Tycho-2, Hog et al. 2000
    get("trc/catalog.dat.gz", f"{CATS}250/catalog.dat.gz")                                                                                   # Tycho Reference Catalogue, Hog et al. 1998
    edge = [-3., 8.]                                                                                                                         # Gaia DR3 brighter than 13, in slices of brightness
    while edge[-1] < 13: edge.append(round(min(13., edge[-1] + max(.02, 80000 / (23136 / .02 * 10 ** (.42 * (edge[-1] - 10.95))))), 3))
    for a, b in zip(edge, edge[1:]): get("gaia/g_%06.3f.csv.gz" % (a + 10), "https://dc.g-vo.org/tap/sync", dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=500000, QUERY=f"SELECT ra,dec,pmra,pmdec,phot_g_mean_mag FROM gaia.dr3lite WHERE phot_g_mean_mag>={a:g} AND phot_g_mean_mag<{b:g} AND pmra IS NOT NULL"))
