"""T4b, step 1: draw 200 numbered asteroids discovered at La Silla near a logged plate, fetch their MPC observations, keep those of code 809/262 in 1972-1991.
NumberedMPs.txt comes from https://www.minorplanetcenter.net/iau/lists/ . Resumable, one request every 2 s."""
import random, re, sys, time, urllib.request
from common import *
C = os.path.join(HERE, "..", "cache"); UA = os.environ.get("FETCH_UA", "eso-schmidt-dates script"); P = plates("ESO100"); m = np.sort(P["mjd"][np.isfinite(P["mjd"]) & (P["method"] == "direct photograph")])
import datetime as dt
pool = []
for l in open(os.path.join(C, "NumberedMPs.txt"), encoding="latin1"):
    q = re.match(r"\s*\((\d+)\).*?\s(19[789]\d) (\d\d) (\d\d)\s+La Silla\b", l)
    if q and 1974 <= int(q[2]) <= 1991:
        d = (dt.date(int(q[2]), int(q[3]), int(q[4])) - dt.date(1858, 11, 17)).days + .2; k = np.searchsorted(m, d)
        if min(abs(m[max(k - 1, 0)] - d), abs(m[min(k, len(m) - 1)] - d)) <= 1.5: pool.append(int(q[1]))
S = sorted(random.Random(20270102).sample(pool, 200)); print(len(pool), "in the pool, 200 drawn", flush=True); out = os.path.join(C, "t4b_obs.txt"); done = set()
if os.path.exists(out): done = {int(l.split("|")[0]) for l in open(out)}
with open(out, "a") as f:
    for n, a in enumerate(S, 1):
        if a not in done:
            r = urllib.request.Request("https://data.minorplanetcenter.net/api/get-obs", data=json.dumps(dict(desigs=[str(a)], output_format=["OBS80"])).encode(), headers={"User-Agent": UA, "Content-Type": "application/json"}, method="GET")
            d = json.loads(urllib.request.urlopen(r, timeout=60).read()); L = [l for l in d[0]["OBS80"].splitlines() if l[77:80] in ("809", "262") and "1972" <= l[15:19] <= "1991" and l[14] in " PAX"]
            f.write(f"{a}|#|\n" + "".join(f"{a}|o|{l}\n" for l in L)); f.flush(); time.sleep(2)
        if n % 20 == 0: print(f"{n // 2}% ({n}/200)", flush=True)
