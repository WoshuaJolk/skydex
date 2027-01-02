"""T0: checks that need no images"""
import collections
from common import *
P = plates("ESO100"); g = np.isfinite(P["mjd"]); R = {}; ids = P["id"]
R["rows"] = len(ids); R["dated"] = int(g.sum()); R["undated"] = int((~g).sum()); R["listed_hour_0_12"] = int((g & (P["hour"] < 12)).sum()); R["listed_hour_12_24"] = int((g & (P["hour"] >= 12)).sum()); R["epoch_range"] = [float(P["epoch"][g].min()), float(P["epoch"][g].max())]
c = collections.Counter(np.round(P["mjd"][g], 4)); R["times_shared"] = sum(v > 1 for v in c.values()); R["plates_sharing_a_time"] = sum(v for v in c.values() if v > 1); c = collections.Counter(P["n"]); R["repeated_numbers"] = {int(k): v for k, v in c.items() if v > 1}; R["hour_exactly_0"] = int((g & (P["hour"] < 1e-3)).sum())
mid = np.where(g, P["mjd"] + np.nan_to_num(P["day"]) / 2, 45000.)
def sky(s): a = sun_moon(mid + s); return altitude(a[0], a[1], mid + s, "ESO100"), altitude(P["ra"], P["de"], mid + s, "ESO100")
for n, s in (("listed", 0.), ("corrected", P["h1"])):
    sun, alt = sky(s); R[n] = dict(sun_above_minus12=int((g & (sun > -12)).sum()), sun_above_minus6=int((g & (sun > -6)).sum()), field_below_horizon=int((g & (alt < 0)).sum()))
flag = {}
for i in np.where(g & ((sun > -6) | (alt < 0)))[0]: flag[i] = ["Sun at %+.0f deg, field at %+.0f deg at the corrected middle" % (sun[i], alt[i])]
# order: date against the five dated plates before and after
o = np.where(g)[0]; o = o[np.lexsort((P["mjd"][o], P["n"][o]))]; t = P["mjd"][o]; out = []
for k, i in enumerate(o):
    a, b = t[max(0, k - 5):k], t[k + 1:k + 6]
    if len(a) < 5 or len(b) < 5: continue
    lo, hi = min(np.median(a), np.median(b)), max(np.median(a), np.median(b)); e = lo - t[k] if t[k] < lo else t[k] - hi if t[k] > hi else 0
    lo2, hi2 = min(a.min(), b.min()), max(a.max(), b.max()); far = lo2 - t[k] if t[k] < lo2 else t[k] - hi2 if t[k] > hi2 else 0
    if far > 6: out.append((i, float(far), float(lo), float(hi)))
R["out_of_order"] = len(out)
import datetime as dt
iso = lambda m: (dt.datetime(1858, 11, 17) + dt.timedelta(days=float(m))).strftime("%Y-%m-%dT%H:%M"); rows = []
def slips(m, lo, hi):
    d = dt.datetime(1858, 11, 17) + dt.timedelta(days=float(m)); v = []
    for kind, ys, ms, ds in (("year", range(1972, 1992), [d.month], [d.day]), ("month", [d.year], range(1, 13), [d.day]), ("day", [d.year], [d.month], range(1, 32))):
        for y in ys:
            for q in ms:
                for z in ds:
                    try: e = d.replace(year=y, month=q, day=z)
                    except ValueError: continue
                    x = (e - dt.datetime(1858, 11, 17)).total_seconds() / 86400
                    if e != d and lo - 1.5 <= x <= hi + 1.5: v.append(kind + " " + e.strftime("%Y-%m-%d"))
    return v
for i, far, lo, hi in out: flag.setdefault(i, []).append("date %.0f days outside its ten neighbours by plate number" % far); rows.append(dict(plate=ids[i], object=P["object"][i], listed_start=iso(P["mjd"][i]), days_outside=round(far, 1), neighbours_from=iso(lo)[:10], neighbours_to=iso(hi)[:10], single_slips_that_fit="; ".join(slips(P["mjd"][i], lo, hi))))
write("t0_out_of_order.csv", rows); save("t0_flags.json", {ids[i]: v for i, v in flag.items()}); save("t0_metadata.json", R); print(json.dumps(R, default=int)[:1800]); print("open rows", len(flag)); 
for r in rows: print(r)
