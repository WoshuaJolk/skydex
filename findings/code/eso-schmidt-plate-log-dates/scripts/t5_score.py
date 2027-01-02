"""T5, step 3: star-motion dates against the listed dates"""
from common import *
P = plates("ESO100"); ix = {int(n): i for i, n in enumerate(P["n"]) if P["id"][i].isdigit()}; C = os.path.join(HERE, "..", "cache", "bd"); rows = []; res = {}
for name in ("fit", "fit_shuffled"):
    f = json.load(open(os.path.join(C, name + ".json"))); o = []
    for r in f:
        n = int(r["id"][:5]); t = float(P["epoch"][ix[n]]); q = dict(plate=n, cutout=int(r["id"][5]), listed=round(t, 2), fitted=None if "t" not in r else round(r["t"], 2), error=None if "t" not in r else round(max(r["formal"], r["jack"]), 2), stars=r.get("n"), note=r.get("fail", "")); q["flag"] = bool(q["fitted"] and abs(q["fitted"] - t) > 1 and abs(q["fitted"] - t) > 4 * q["error"]); o.append(q)
    d = np.array([q["fitted"] - q["listed"] for q in o if q["fitted"]]); res[name] = dict(cutouts=len(o), dated=len(d), median_abs=float(np.median(abs(d))) if len(d) else None, within_1yr=int((abs(d) < 1).sum()), median=float(np.median(d)) if len(d) else None, plates_flagged_twice=[n for n in {q["plate"] for q in o} if sum(q["flag"] for q in o if q["plate"] == n) == 2]); print(name, res[name]); rows += [dict(q, run=name) for q in o]
for r in rows:
    if r["run"] == "fit": print(r)
write("t5_star_motion.csv", rows); save("t5_star_motion.json", res)
