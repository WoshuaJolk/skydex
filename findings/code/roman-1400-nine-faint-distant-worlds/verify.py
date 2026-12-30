"""Recomputes the counts and the unused-image test from the tables beside this file."""
import csv
from math import sqrt
from pathlib import Path

here = Path(__file__).parent
read = lambda name: list(csv.DictReader(open(here / name)))
astrometry, images = read("astrometry.csv"), read("images.csv")


def stack(rows):
    """Best-fit brightness over all images, weighted by the brightness expected from the linked positions."""
    f, e, x = ([float(r[k]) for r in rows] for k in ("flux_njy", "error_njy", "expected_njy"))
    top = sum(a * c / b**2 for a, b, c in zip(f, e, x))
    den = sum(c * c / b**2 for b, c in zip(e, x))
    return top / sqrt(den), top / den


print("object   linked pass epochs | unused images pass | combined S/N  flux/expected | best blank S/N | blank images pass")
total = [0, 0, 0, 0]
for o in read("objects.csv"):
    name = o["object"]
    a = [r for r in astrometry if r["object"] == name]
    t = sorted(float(r["mjd_utc"]) for r in a if r["passes"] == "1")
    epochs = 1 + sum(q - p > 3 / 24 for p, q in zip(t, t[1:]))
    assert (len(a), len(t), epochs) == tuple(int(o[k]) for k in ("linked_positions", "passing_positions", "passing_epochs"))
    assert epochs >= 4
    rows = [r for r in images if r["object"] == name]
    mine = [r for r in rows if r["place"] == "object"]
    blank = [r for r in rows if r["place"] != "object"]
    seen, false = (sum(r["passes"] == "1" for r in v) for v in (mine, blank))
    total = [p + q for p, q in zip(total, (seen, len(mine), false, len(blank)))]
    line = f"{name} {len(a):4d} {len(t):6d} {epochs:5d}   |"
    if not mine:
        print(line, "no unused image covers it")
        continue
    sn, ratio = stack(mine)
    best = max(stack([r for r in blank if r["place"] == p])[0] for p in {r["place"] for r in blank})
    print(line, f"{seen:7d} of {len(mine):2d}     | {sn:8.1f} {ratio:12.2f}       | {best:10.1f}     | {false} of {len(blank)}")
print(f"All objects: {total[0]} of {total[1]} unused images pass, {total[2]} of {total[3]} blank places pass ({100 * total[2] / total[3]:.1f} percent)")
