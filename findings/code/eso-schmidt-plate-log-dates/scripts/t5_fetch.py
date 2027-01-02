"""T5, step 1: 12 ESO red plates drawn with seed 20270102, two 15' SuperCOSMOS cutouts each, sources with SEP as in blinddate's dssget.py, Gaia DR3 stars from GAVO (gaia.dr3lite).
Writes DATA/det and DATA/gaia for blinddate's dssfit.py. Plates of T0 out of order have no SuperCOSMOS red scan unless listed here."""
import gzip, io, random, re, sys, time, urllib.parse, urllib.request
from common import *
from t3b_referee import get, cached, cut, C
D = os.path.join(C, "bd"); [os.makedirs(os.path.join(D, x), exist_ok=True) for x in ("det", "gaia")]
P = plates("ESO100"); ix = {int(n): i for i, n in enumerate(P["n"]) if P["id"][i].isdigit()}; K = sorted({int(r["plate"]) for r in read("others/colegrove_eso.csv") if int(r["plate"]) in ix}); S = sorted(random.Random(20270102).sample(K, 12))
def sexa(d, h): x = abs(d) / (15 if h else 1); s = "" if h else "-" if d < 0 else "+"; return "%s%02d %02d %05.2f" % (s, int(x), int(x * 60 % 60), x * 3600 % 60)
import sep; from astropy.io import fits; from astropy.wcs import WCS; sep.set_extract_pixstack(3000000)
for n in S:
    i = ix[n]
    for j, (a, b) in enumerate(((-.8, -.8), (.9, .7))):
        de = P["de"][i] + b; ra = (P["ra"][i] + a / np.cos(np.radians(de))) % 360; k = f"{n:05d}{j}"; o = os.path.join(D, "det", k + ".npz"); g = os.path.join(D, "gaia", k + ".tsv")
        if not os.path.exists(o):
            h = fits.open(io.BytesIO(cut("t5_" + k, ra, de, 15)))[0]; H = h.header; im = h.data.astype("f4").copy(order="C"); bg = sep.Background(im, bw=64, bh=64); im = im - bg.back(); im = im if np.percentile(im, 99.5) > -np.percentile(im, .5) else -im
            s = sep.extract(im, 1.8, err=bg.globalrms, minarea=6, deblend_cont=.005); x, y = s["x"], s["y"]; r, _ = sep.flux_radius(im, x, y, 6. * s["a"], .5, normflux=s["flux"], subpix=5); xw, yw, _ = sep.winpos(im, x, y, np.clip(2 / 2.35 * r, .8, 6)); bad = ~(np.hypot(xw - x, yw - y) < 1.5); xw[bad], yw[bad] = x[bad], y[bad]; f, _, _ = sep.sum_circle(im, x, y, 4.)
            q = H.copy(); [q.pop(c) for c in list(q) if c.startswith(("OBJCT", "XPIXELSZ", "YPIXELSZ", "PPO", "AMD", "PLTRA", "PLTDEC", "PLTSCALE"))]; r0, d0 = WCS(q).all_pix2world(xw, yw, 0)
            hd = {c: (v if isinstance(v, (int, float, str, bool)) else str(v)) for c, v in H.items() if c not in ("", "COMMENT", "HISTORY")}; np.savez_compressed(o, x=xw, y=yw, ra=r0, dec=d0, f=f, a=s["a"], b=s["b"], npix=s["npix"], hdr=json.dumps(hd))
            print(n, j, im.shape, len(x), "sources", {c: hd.get(c) for c in ("PLATENUM", "PLATE", "FIELDNUM", "DATE-OBS", "MJD-OBS", "EPOCH", "FILTER", "TELESCOP") if c in hd}, flush=True)
        if not os.path.exists(g):
            q = f"SELECT source_id, ra, dec, pmra, pmdec, ruwe, phot_g_mean_mag AS g, phot_bp_mean_mag - phot_rp_mean_mag AS c FROM gaia.dr3lite WHERE DISTANCE(ra, dec, {ra:.5f}, {de:.5f}) < 0.19 AND phot_g_mean_mag < 18.5"
            t = get("https://dc.g-vo.org/tap/sync", urllib.parse.urlencode(dict(QUERY=q, LANG="ADQL", REQUEST="doQuery", FORMAT="tsv", MAXREC=100000)).encode()).decode(); assert t[:1].isdigit() and len(t.split(chr(10))[0].split(chr(9))) == 8, t[:300]; open(g, "w").write(t.replace("N/A", "")); time.sleep(1.5); print(k, t.count("\n") - 1, "Gaia stars", flush=True)
print("done", S)
