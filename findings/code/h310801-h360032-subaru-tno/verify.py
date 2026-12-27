"""Check nightly positions against the fitted orbit and the detection rule. Python 3.9+, standard library only."""
import csv
import json
import math
from pathlib import Path

here = Path(__file__).parent
for r in csv.DictReader(open(here / "astrometry.csv", encoding="utf-8")):
    ra, dec, fra, fdec = (float(r[k]) for k in ("ra_deg", "dec_deg", "fit_ra_deg", "fit_dec_deg"))
    e, n = (ra - fra) * 3600 * math.cos(math.radians(dec)), (dec - fdec) * 3600
    s = float(r["sigma_arcsec"])
    print(f"{r['telescope']:12s} {r['night']:13s} {r['filter']:3s} S/N {r['snr']:>5s}  control {r['highest_control']:>4s}  measured minus orbit E {e:+.3f} N {n:+.3f} arcsec")
    assert math.hypot(e, n) < 3 * math.hypot(s, 0.015) and float(r["snr"]) > float(r["highest_control"])
for day, q in json.loads((here / "frozen_prediction.json").read_text(encoding="utf-8"))["nights"].items():
    hit = q["best_snr"] > 5 and q["best_snr"] > q["highest_control"]
    print(f"frozen test {day}: S/N {q['best_snr']:.1f}, highest control {q['highest_control']:.1f} ->", "detected" if hit else "not detected")
for q in json.loads((here / "second_test.json").read_text(encoding="utf-8"))["results"]:
    assert q["passed"] == (q["snr"] > 5 and q["snr"] > q["highest_control"])
    print(f"{q['telescope']:12s} {q['nights']}: S/N {q['snr']:.1f}, highest control {q['highest_control']:.1f} ->", "detected" if q["passed"] else "not detected")
print("OK")
