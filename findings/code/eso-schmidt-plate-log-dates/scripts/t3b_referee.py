"""T3b: asteroid trails on ESO red plate 6494 at the listed day and one day later. SuperCOSMOS cutouts, cached."""
import gzip, io, re, sys, time, urllib.parse, urllib.request
import numpy as np
from common import *
from scipy.ndimage import map_coordinates, median_filter
C = os.path.join(HERE, "..", "cache"); UA = os.environ.get("FETCH_UA", "eso-schmidt-dates script"); VLIM = 16.5
def get(url, data=None): return urllib.request.urlopen(urllib.request.Request(url, data, {"User-Agent": UA}), timeout=300).read()
def cached(name, fn):
    f = os.path.join(C, name)
    if not os.path.exists(f): b = fn(); open(f, "wb").write(b); time.sleep(1.5)
    return open(f, "rb").read()
def asteroids(tag, iso, ra, de):
    h = lambda x: "%02d-%02d-%04.1f" % (int(x / 15), int(x / 15 % 1 * 60), x / 15 * 60 % 1 * 60); d = lambda x: ("M" if x < 0 else "") + "%02d-%02d-%02d" % (int(abs(x)), int(abs(x) % 1 * 60), abs(x) * 60 % 1 * 60)
    q = {"sb-kind": "a", "mpc-code": "809", "obs-time": iso, "fov-ra-center": h(ra), "fov-dec-center": d(de), "fov-ra-hwidth": "3.0", "fov-dec-hwidth": "2.6", "two-pass": "true", "suppress-first-pass": "true", "req-elem": "false", "vmag-lim": str(VLIM)}
    j = json.loads(cached(f"sbident_{tag}.json", lambda: get("https://ssd-api.jpl.nasa.gov/sb_ident.api?" + urllib.parse.urlencode(q)))); F = j.get("fields_second"); return [dict(zip(F, r)) for r in j.get("data_second_pass", [])], j
def cut(tag, ra, de, size):
    def fn():
        from astropy.coordinates import SkyCoord
        c = SkyCoord(ra, de, unit="deg").to_string("hmsdms", sep=" ", precision=2); s = get("http://www-wfau.roe.ac.uk/sss/cgi-bin/pixel.cgi", urllib.parse.urlencode(dict(coords=c, equinox=2, size=size, waveband="E", gif=0)).encode()).decode("latin1")
        m = re.search(r"href=(http\S+?\.fits\.gz)", s)
        if not m: raise SystemExit("no cutout: " + re.sub("<[^>]*>", " ", s)[:400])
        return get(m.group(1))
    return gzip.decompress(cached(f"sss_{tag}.fits.gz", fn))
def score(im, W, ra, de, ra_rate, de_rate, hours=2.):
    """mean excess along the trail over its surroundings, for the trail and 15 parallel controls 12-54 arcsec to either side; in units of the controls' scatter"""
    px = abs(W.wcs.cdelt[0] * 3600) if W.wcs.has_cd() is False else np.sqrt(abs(np.linalg.det(W.wcs.cd))) * 3600; n = 61; t = np.linspace(-hours / 2, hours / 2, n); L = np.hypot(ra_rate, de_rate); ux, uy = ra_rate / L, de_rate / L; w = np.linspace(-1.5, 1.5, 5)
    z = im - median_filter(im, 61)
    def prof(off): x = ra_rate * t[:, None] - uy * (w + off); y = de_rate * t[:, None] + ux * (w + off); c = W.all_world2pix(ra + x / 3600 / np.cos(np.radians(de)), de + y / 3600, 0); return map_coordinates(z, [c[1], c[0]], order=1, mode="nearest").mean(1)
    f = lambda v: float(np.median(v)); off = [o for o in np.r_[-np.arange(12, 55, 6.)[::-1], np.arange(12, 49, 6.)]]; con = np.array([f(prof(o)) for o in off]); sg = 1.4826 * np.median(np.abs(con - np.median(con))) + 1e-9
    return (f(prof(0.)) - np.median(con)) / sg, (con.max() - np.median(con)) / sg, len(con), L * hours


def stamps(pan):
    """median-subtracted stamps (north up, +RA along increasing column) and the spec for .claude/skills/stamp-grid/make_stamp_grid.py"""
    days = {"d0": "listed day, 1986-05-05", "d1": "next day, 1986-05-06"}; g = np.arange(-118, 119, 1.); X, Y = np.meshgrid(g, g); Z = {}; P = []
    for t, n, V, im, W, ra, de, u, v, s, mx, plate in pan:
        c = W.all_world2pix(ra + X / 3600 / np.cos(np.radians(de)), de + Y / 3600, 0); z = map_coordinates(im, [c[1], c[0]], order=1, mode="nearest"); k = f"{t}_{n}"; Z[k] = (z - np.median(z)).astype("f4")
        res = f"other plate ({plate}), not a test" if plate != "6494" else f"{'trail found' if s > mx else 'no trail'}: score {s:.1f}, controls up to {mx:.1f}"
        P.append(dict(file="t3b_stamps.npz", key=k, hw=118.5, r=round(float(np.hypot(u, v)) + 8, 1), title=f"({n}) V {V}, {days[t]}", subtitle=res))
    np.savez_compressed(os.path.join(OUT, "t3b_stamps.npz"), **Z)
    save("stamp_grid.json", dict(title="ESO Schmidt plate 006494", subtitle="asteroids predicted for the listed day and the next day (circle holds the 2 h trail)", out="stamp_grid_ESO006494.png", ncols=3, panels=P))

if __name__ == "__main__":
    import io; from astropy.io import fits; from astropy.wcs import WCS
    S = lambda x: float(x); rows = []; pan = []
    for tag, iso in (("d0", "1986-05-05_07:15:00"), ("d1", "1986-05-06_07:11:00")):
        for a in asteroids(tag, iso, 259.40, -29.92)[0]:
            r = [float(v) for v in a["Astrometric RA (hh:mm:ss)"].split(":")]; d = re.match(r"([+-])(\d+) (\d+)'([\d.]+)", a["Astrometric Dec (dd mm'ss\")"]); ra = 15 * (r[0] + r[1] / 60 + r[2] / 3600); de = (int(d[2]) + int(d[3]) / 60 + float(d[4]) / 3600) * (-1 if d[1] == "-" else 1); u, v = float(a['RA rate ("/h)']), float(a['Dec rate ("/h)']); n = a["Object name"].split()[0]
            try: H = fits.open(io.BytesIO(cut(f"6494_{tag}_{n}", ra, de, 4)))[0]
            except SystemExit as e: rows.append(dict(day=tag, asteroid=n, V=a["Visual magnitude (V)"], note=str(e)[:200])); print(rows[-1]); continue
            q = H.header.copy(); [q.pop(c) for c in list(q) if c.startswith(("OBJCT", "XPIXELSZ", "YPIXELSZ", "PPO", "AMD", "PLTRA", "PLTDEC", "PLTSCALE"))]; W = WCS(q); im = H.data.astype(float); im = im if np.percentile(im, 99.5) - np.median(im) > np.median(im) - np.percentile(im, .5) else -im
            s, mx, k, L = score(im, W, ra, de, u, v); rows.append(dict(day=tag, asteroid=n, V=a["Visual magnitude (V)"], trail_arcsec=round(L), score=round(s, 1), highest_control=round(mx, 1), controls=k, above_controls=bool(s > mx), plate=str(q.get("PLATENUM", q.get("PLATE", ""))))); print(rows[-1], flush=True); pan.append((tag, n, a["Visual magnitude (V)"], im, W, ra, de, u, v, s, mx, str(q.get("PLATENUM", ""))))
    c = {t: sum(r.get("above_controls", False) for r in rows if r["day"] == t) for t in ("d0", "d1")}; print(c, "H1 wins" if c["d1"] - c["d0"] >= 2 else "listed day wins" if c["d0"] - c["d1"] >= 2 else "undecided"); save("t3b_referee.json", dict(rows=rows, above=c)); 
    stamps(pan)
