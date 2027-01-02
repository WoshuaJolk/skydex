"""T0, last item: same ESO/SERC field number, different coordinates. Position errors, not date errors: listed as a side note and not counted."""
import collections
from common import *
P = plates("ESO100"); F = collections.defaultdict(list)
for i, o in enumerate(P["object"]):
    m = re.search(r"FIELD\s*0*(\d+)", o)
    if m and np.isfinite(P["ra"][i]): F[int(m[1])].append(i)
out = []; single = 0
for f, k in F.items():
    if len(k) < 3: single += len(k); continue
    r, d = np.radians(P["ra"][k]), np.radians(P["de"][k]); v = np.array([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)]); m = np.median(v, 1); m /= np.linalg.norm(m); s = np.degrees(np.arccos(np.clip(m @ v, -1, 1)))
    for i, x in zip(k, s):
        if x > 1.5: out.append(dict(plate=P["id"][i], field=f, ra=round(P["ra"][i], 2), dec=round(P["de"][i], 2), usual_ra=round(float(np.degrees(np.arctan2(m[1], m[0])) % 360), 2), usual_dec=round(float(np.degrees(np.arcsin(m[2]))), 2), off_deg=round(float(x), 1), plates_in_field=len(k)))
n = sum(map(len, F.values())); print(n, "rows with a field number;", single, "in fields with < 3 plates (not tested);", len(out), "more than 1.5 deg from the field's usual centre")
for r in out[:25]: print(r)
write("t0_fields.csv", out)
