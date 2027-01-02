"""Motion, direction and scatter of the sixteen bodies, from positions.csv and places-added-up.csv (Python 3, nothing else needed)."""
import csv, math, os
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__)); MID = datetime(2027, 1, 1, 0, 16, 18)
def line(t, v):
    m, n = sum(t) / len(t), sum(v) / len(v); s = sum((a - m) * (b - n) for a, b in zip(t, v)) / sum((a - m) ** 2 for a in t)
    return s, n - s * m
for name, when in (("positions.csv", "utc_mid_exposure"), ("places-added-up.csv", "utc_middle")):
    R = list(csv.DictReader(open(os.path.join(HERE, name)))); print(name, len(R), "places")
    if name == "places-added-up.csv": print("Three places a body only: motions differ slightly from bodies.csv, which rests on all pictures.")
    for b in sorted({r["body"] for r in R}):
        q = [r for r in R if r["body"] == b]; t = [(datetime.fromisoformat(r[when][:-1]) - MID).total_seconds() / 3600 for r in q]
        d = [float(r["dec_deg"]) for r in q]; a = [float(r["ra_deg"]) for r in q]; c = math.cos(math.radians(sum(d) / len(d)))
        x = [(v - a[0]) * 3600 * c for v in a]; y = [(v - d[0]) * 3600 for v in d]; (p, p0), (s, s0) = line(t, x), line(t, y)
        far = max(math.hypot(u - p * k - p0, v - s * k - s0) for k, u, v in zip(t, x, y)); rms = math.sqrt(sum((u - p * k - p0) ** 2 + (v - s * k - s0) ** 2 for k, u, v in zip(t, x, y)) / len(t))
        print(f"{b}: {len(q)} places, {math.hypot(p, s):.2f} arcsec/h towards {math.degrees(math.atan2(p, s)) % 360:.0f} deg, scatter {rms:.3f} arcsec, largest {far:.3f}, at 00:16:18 UTC RA {a[0] + p0 / 3600 / c:.5f} Dec {d[0] + s0 / 3600:.5f}")
