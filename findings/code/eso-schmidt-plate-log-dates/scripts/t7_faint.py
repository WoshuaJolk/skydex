"""T7a, second try: V < 18.5 on plates 3142 and 5938 (and 6354). Asteroids from t7_mpcorb.py, exact places from JPL Horizons at both times; scored as in T3b over the whole exposure"""
import io; from astropy.io import fits; from astropy.wcs import WCS
from t3b_referee import *
P = plates("ESO100"); rows = []; DT = 32 * 3.9318 / 1440
def horizons(k, t):
    q = dict(format="text", COMMAND=f"'{k};'", OBJ_DATA="'NO'", EPHEM_TYPE="'OBSERVER'", CENTER="'809@399'", TLIST=f"'{t + 2400000.5:.5f}'", QUANTITIES="'1,3,9'", ANG_FORMAT="'DEG'", CSV_FORMAT="'YES'")
    b = cached(f"hzf_{k}_{t:.4f}.txt", lambda: get("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q))).decode(); l = b.split("$$SOE")[1].split("$$EOE")[0].strip().split(","); return [float(l[j]) for j in (3, 4, 5, 6, 7)]
for n in ("003142", "005938", "006354"):
    i = list(P["id"]).index(n); L = P["day"][i] * 24; M = P["mjd"][i] + P["day"][i] / 2 + 1; A = json.load(open(os.path.join(C, f"mpcorb_{n}.json")))["rows"]; print(n, len(A), "asteroids", flush=True)
    for a in A:
        k = re.match(r"\((\d+)\)", a["name"])
        if not k: print("   unnumbered, skipped:", a); continue
        k = k[1]
        for tag, t in (("star", M - DT), ("listed", M)):
            ra, de, u, v, V = horizons(k, t)
            if V > 18.5 or abs(de - P["de"][i]) > 2.5 or abs(ra - P["ra"][i]) * np.cos(np.radians(de)) > 2.5: continue
            try: H = fits.open(io.BytesIO(cut(f"{n}_faint_{tag}_{k}", ra, de, 4)))[0]
            except SystemExit as e: print(k, str(e)[:80]); continue
            q = H.header.copy(); [q.pop(c) for c in list(q) if c.startswith(("OBJCT", "XPIXELSZ", "YPIXELSZ", "PPO", "AMD", "PLTRA", "PLTDEC", "PLTSCALE"))]; W = WCS(q); im = H.data.astype(float); im = im if np.percentile(im, 99.5) - np.median(im) > np.median(im) - np.percentile(im, .5) else -im
            s, mx, c, ln = score(im, W, ra, de, u, v, L); rows.append(dict(plate=n, time=tag, asteroid=k, V=V, trail_arcsec=round(ln), score=round(float(s), 1), highest_control=round(float(mx), 1), above_controls=bool(s > mx), served_plate=str(q.get("PLATENUM", "")))); print(rows[-1], flush=True)
use = [r for r in rows if r["served_plate"] == str(int(r["plate"]))]; c = {t: [sum(r["above_controls"] for r in use if r["time"] == t), sum(r["time"] == t for r in use)] for t in ("star", "listed")}; d = c["star"][0] - c["listed"][0]; v = "star time wins" if d >= 2 else "listed UT wins" if d <= -2 else "undecided"; print(c, v); save("t7_faint.json", dict(rows=rows, above=c, verdict=v))
