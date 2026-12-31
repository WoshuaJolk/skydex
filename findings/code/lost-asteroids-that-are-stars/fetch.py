"""Downloads everything (about 13 GB pass through, 0.3 GB stays). Read for this entry on 2026-12-31 (positions of numbered asteroids: 2026-12-29)."""
import collections, csv, os, random, re, subprocess, sys, time, urllib.request
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get("DATA", os.path.join(HERE, "data")); path = lambda n: os.path.join(DATA, n); MPC = "https://www.minorplanetcenter.net/iau/ECS/MPCAT-OBS/"
# places at which stars are looked for: the measured one, and 12 around it at 300 and 600 arcsec, which tell what chance gives (arcsec east and north)
PLACES = [(0., 0.)] + [(r * np.cos(a), r * np.sin(a)) for r, a0 in ((300., .3), (600., .8)) for a in a0 + np.arange(6) * np.pi / 3]


def angle(s):
    """value in units of the first number, and the size of the last printed digit in the same units"""
    g, p = (-1 if s[0] == "-" else 1), s.replace("+", " ").replace("-", " ").split(); x = sum(float(v) / 60 ** k for k, v in enumerate(p)); return g * x, 60. ** -(len(p) - 1) * 10. ** -(len(p[-1].split(".")[1]) if "." in p[-1] else 0)


def fine(l):
    """place (degrees) of a line of the archive if it is printed finely enough (rounding error below 5 arcsec), else None"""
    if l[14] in "sSrRvVxX": return None
    a, b = angle(l[32:44]), angle(l[44:56]); return (a[0] * 15, b[0]) if .29 * np.hypot(a[1] * 54000 * np.cos(np.radians(b[0])), b[1] * 3600) <= 5 else None


def unnumbered():
    """standard input: the archive of asteroids without a number. Keeps the positions before 1993 of every designation that has none after 1992."""
    keep = lambda L: L and max(l[15:19] for l in L) < b"1993" and out.writelines(L); cur, L, n = None, [], 0
    with open(path("lost.txt.part"), "wb") as out:
        for l in sys.stdin.buffer:
            n += 1
            if l[5:12] != cur: keep(L); cur, L = l[5:12], []
            L.append(l)
        keep(L)
    os.rename(path("lost.txt.part"), path("lost.txt")); print(n, "lines read")


def stars(name, rows):
    """Gaia DR3 stars within 40 arcsec of the places rows = [(id, right ascension, declination)], from the GAVO data centre (TAP with an uploaded table)"""
    if os.path.exists(path(name)): return
    with open(path(name + ".part"), "w") as out:
        out.write("id,ra,dec,pmra,pmdec,g,source_id\n")
        for q in range(0, len(rows), 2500):
            t = "".join("<TR><TD>%d</TD><TD>%.7f</TD><TD>%.7f</TD></TR>" % r for r in rows[q:q + 2500]); b = "gaia-lost-asteroids"
            vo = '<?xml version="1.0"?><VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE><TABLE name="t"><FIELD name="id" datatype="int"/><FIELD name="ra" datatype="double"/><FIELD name="de" datatype="double"/><DATA><TABLEDATA>' + t + "</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>"
            Q = "SELECT t.id, g.ra, g.dec, g.pmra, g.pmdec, g.phot_g_mean_mag, g.source_id FROM tap_upload.t AS t JOIN gaia.dr3lite AS g ON 1 = CONTAINS(POINT(g.ra, g.dec), CIRCLE(t.ra, t.de, 40./3600))"
            body = "".join('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (b, n, v) for n, v in (("REQUEST", "doQuery"), ("LANG", "ADQL"), ("FORMAT", "csv"), ("MAXREC", "2000000"), ("UPLOAD", "t,param:up"), ("QUERY", Q))) + '--%s\r\nContent-Disposition: form-data; name="up"; filename="t.xml"\r\nContent-Type: application/x-votable+xml\r\n\r\n%s\r\n--%s--\r\n' % (b, vo, b)
            for k in range(6):
                try: r = urllib.request.urlopen(urllib.request.Request("https://dc.g-vo.org/tap/sync", body.encode(), {"Content-Type": "multipart/form-data; boundary=" + b}), timeout=290).read().decode(); break
                except Exception as e: err = e; time.sleep(10 * (k + 1))
            else: raise err
            for x in list(csv.reader(r.split("\n")))[1:]:
                if x and x[5]: out.write(",".join(x) + "\n")
            time.sleep(1)
    os.rename(path(name + ".part"), path(name)); print(name, os.path.getsize(path(name)), "bytes", flush=True)


def lost_lines(): return [l.rstrip("\n") for l in open(path("lost.txt"), encoding="latin1")]


def numbered_lines():
    """for comparison: as many positions of numbered asteroids, from the same observatories and years as those of the lost ones, drawn at random"""
    f = path("numbered.txt")
    if not os.path.exists(f):
        want = collections.Counter((l[77:80], l[15:19]) for l in lost_lines() if fine(l)); got = collections.defaultdict(list)
        for l in open(path("old_positions.txt"), encoding="latin1"):
            if (l[77:80], l[15:19]) in want: got[l[77:80], l[15:19]].append(l)
        rng = random.Random(20261231); pick = []
        for k in sorted(want): v = [l for l in got[k]]; rng.shuffle(v); pick += [l for l in v[:3 * want[k] + 50] if fine(l)][:want[k]]
        open(f, "w", encoding="latin1").writelines(pick)
    return [l.rstrip("\n") for l in open(f, encoding="latin1")]


def shifted(places, dx, dy): return [(i, (a + dx / 3600 / np.cos(np.radians(d))) % 360, d + dy / 3600) for i, a, d in places]


if __name__ == "__main__":
    if sys.argv[1:] == ["unnumbered"]: unnumbered(); raise SystemExit
    os.makedirs(DATA, exist_ok=True); sh = lambda c: subprocess.run(c, shell=True, check=True)
    # the archive of the Minor Planet Center of 3 June 2026: asteroids without a number (25,956,436 lines) and numbered ones (only positions before 1993 are kept)
    os.path.exists(path("lost.txt")) or sh(f"curl -s --retry 3 {MPC}UnnObs.txt.gz | zcat | DATA='{DATA}' {sys.executable} '{os.path.abspath(__file__)}' unnumbered")
    f = path("old_positions.txt"); os.path.exists(f) or sh(f"curl -s --retry 3 {MPC}NumObs.txt.gz | zcat | LC_ALL=C grep -aE '^.{{15}}(1[0-8][0-9][0-9]|19[0-8][0-9]|199[0-2]) ' > {f}.part && mv {f}.part {f}")
    os.path.exists(path("ObsCodes.html")) or open(path("ObsCodes.html"), "wb").write(urllib.request.urlopen("https://www.minorplanetcenter.net/iau/lists/ObsCodes.html", timeout=300).read())
    P = [(i, *fine(l)) for i, l in enumerate(lost_lines()) if fine(l)]; print(len(P), "finely printed positions")
    for k, (dx, dy) in enumerate(PLACES): stars("stars_%02d.csv" % k, shifted(P, dx, dy))
    P = [(i, *fine(l)) for i, l in enumerate(numbered_lines())]; print(len(P), "positions of numbered asteroids"); stars("stars_numbered.csv", P); print("done")
