"""T4b, step 2: on which shift do MPC positions of code 809 fall inside a logged exposure of the same field?"""
from common import *
P = plates("ESO100"); ok = np.isfinite(P["mjd"]) & np.isfinite(P["ra"]) & (P["method"] == "direct photograph"); k = np.where(ok)[0]; import collections, datetime as dt
obs = []
for l in open(os.path.join(HERE, "..", "cache", "t4b_obs.txt")):
    a, kind, s = l.rstrip("\n").split("|", 2)
    if kind != "o": continue
    d = float(s[23:32]); t = (dt.date(int(s[15:19]), int(s[20:22]), int(d)) - dt.date(1858, 11, 17)).days + d % 1; ra = 15 * (int(s[32:34]) + int(s[35:37]) / 60 + float(s[38:44]) / 3600); de = (int(s[45:47]) + int(s[48:50]) / 60 + float(s[51:56]) / 3600) * (-1 if s[44] == "-" else 1); obs.append((int(a), t, ra, de, s[72:77], s[14]))
obs = sorted(set(obs)); M = collections.defaultdict(lambda: collections.defaultdict(list)); BIG = np.arange(-15, 16)
for a, t, ra, de, ref, note in obs:
    near = (np.abs(P["de"][k] - de) < 2.6) & (np.abs((P["ra"][k] - ra + 180) % 360 - 180) * np.cos(np.radians(de)) < 2.6)
    for i in k[near]:
        for s in BIG:
            if P["mjd"][i] + s - 5 / 1440 <= t <= P["mjd"][i] + s + P["day"][i] + 5 / 1440: M[i][int(s)].append((a, round((t - P["mjd"][i] - s - P["day"][i] / 2) * 1440, 1)))
rows = []; c = collections.Counter(); big = collections.Counter()
for i, d in M.items():
    for s in d: big[s] += 1
    e = {s: v for s, v in d.items() if abs(s) <= 3}
    if len(e) == 1:
        s = next(iter(e)); c[s] += 1; rows.append(dict(plate=P["id"][i], year=int(P["epoch"][i]), listed_hour=round(float(P["hour"][i]), 2), expected=int(P["h1"][i]), shift=s, positions=len(e[s]), asteroids=len({x[0] for x in e[s]}), minutes_from_middle=e[s][0][1]))
    elif len(e) > 1: c["several"] += 1
late = [r for r in rows if r["listed_hour"] < 12]; f = np.mean([r["shift"] == r["expected"] for r in rows]); print(len(obs), "positions;", len(M), "plates hit at any shift of +-15 d; by shift", dict(sorted(big.items()))); print("one shift only:", dict(c)); print("as H1: %d of %d = %.3f" % (sum(r["shift"] == r["expected"] for r in rows), len(rows), f), "PASS" if f >= .9 and len(late) >= 20 else "FAIL"); print("by year", sorted(collections.Counter((r["year"], r["shift"]) for r in rows).items()))
for r in rows:
    if r["shift"] != r["expected"]: print("  exception", r)
write("t4b_mpc.csv", sorted(rows, key=lambda r: r["plate"])); save("t4b_mpc.json", dict(positions=len(obs), by_shift_any={str(a): b for a, b in sorted(big.items())}, single={str(a): b for a, b in c.items()}, as_h1=sum(r["shift"] == r["expected"] for r in rows), n=len(rows), share=float(f), passed=bool(f >= .9 and len(late) >= 20)))
