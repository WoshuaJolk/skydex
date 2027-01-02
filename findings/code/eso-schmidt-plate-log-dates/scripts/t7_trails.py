"""T7a: asteroid trails on red plates of 31 January, at the middle by star time and at the middle by listed UT (both a day after the listed date)"""
import io; from astropy.io import fits; from astropy.wcs import WCS
from t3b_referee import *
import datetime as dt
P = plates("ESO100"); rows = []; fetch_only = "-list" in sys.argv
for n in ("003142", "005938", "006354"):
    i = list(P["id"]).index(n); m = P["mjd"][i] + P["day"][i] / 2 + 1; L = P["day"][i] * 24
    for tag, t in (("listed", m), ("star", m - 32 * 3.9318 / 1440)):       # 31 steps and the one that comes with the day
        iso = (dt.datetime(1858, 11, 17) + dt.timedelta(days=float(t))).strftime("%Y-%m-%d_%H:%M:%S"); A = asteroids(f"{n}_{tag}", iso, float(P["ra"][i]), float(P["de"][i]))[0]; print(n, tag, iso, len(A), flush=True)
        if fetch_only: continue
        for a in A:
            r = [float(v) for v in a["Astrometric RA (hh:mm:ss)"].split(":")]; d = re.match(r"([+-])(\d+) (\d+)'([\d.]+)", a["Astrometric Dec (dd mm'ss\")"]); ra = 15 * (r[0] + r[1] / 60 + r[2] / 3600); de = (int(d[2]) + int(d[3]) / 60 + float(d[4]) / 3600) * (-1 if d[1] == "-" else 1); u, v = float(a['RA rate ("/h)']), float(a['Dec rate ("/h)']); k = a["Object name"].split()[0]
            if abs(de - P["de"][i]) > 2.5 or abs(ra - P["ra"][i]) * np.cos(np.radians(de)) > 2.5: continue
            try: H = fits.open(io.BytesIO(cut(f"{n}_{tag}_{k}", ra, de, 4)))[0]
            except SystemExit: continue
            q = H.header.copy(); [q.pop(c) for c in list(q) if c.startswith(("OBJCT", "XPIXELSZ", "YPIXELSZ", "PPO", "AMD", "PLTRA", "PLTDEC", "PLTSCALE"))]; W = WCS(q); im = H.data.astype(float); im = im if np.percentile(im, 99.5) - np.median(im) > np.median(im) - np.percentile(im, .5) else -im
            s, mx, c, ln = score(im, W, ra, de, u, v, L); rows.append(dict(plate=n, time=tag, asteroid=k, V=a["Visual magnitude (V)"], trail_arcsec=round(ln), score=round(float(s), 1), highest_control=round(float(mx), 1), above_controls=bool(s > mx), served_plate=str(q.get("PLATENUM", "")))); print(rows[-1], flush=True)
if rows:
    use = [r for r in rows if r["served_plate"] == str(int(r["plate"]))]; c = {t: [sum(r["above_controls"] for r in use if r["time"] == t), sum(r["time"] == t for r in use)] for t in ("star", "listed")}; d = c["star"][0] - c["listed"][0]; print(c, "star time wins" if d >= 2 else "listed UT wins" if d <= -2 else "undecided"); save("t7_trails.json", dict(rows=rows, above=c))
