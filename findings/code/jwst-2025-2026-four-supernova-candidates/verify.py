#!/usr/bin/env python3
"""Check the catalogue and chart data against the photometry table (standard library only)."""
import csv
import pathlib
from datetime import datetime

here = pathlib.Path(__file__).resolve().parent
cat, phot, lc = (list(csv.DictReader(open(here / f))) for f in ("catalog.csv", "photometry.csv", "light_curves.csv"))
when = datetime.fromisoformat
assert len(cat) == 4 and len({c["name"] for c in cat}) == 4

for c in cat:
    p = sorted((r for r in phot if r["name"] == c["name"]), key=lambda r: r["mid_exposure_utc"])
    first = [r for r in p if r["mid_exposure_utc"] == c["first_detection_utc"] and r["filter"] == c["first_detection_filter"]]
    assert p[0]["mid_exposure_utc"] == c["first_detection_utc"]
    assert first and first[0]["ab_mag"] == c["first_detection_ab_mag"] and first[0]["ab_mag_error"] == c["first_detection_ab_mag_error"]
    assert c["last_non_detection_utc"] < c["first_detection_utc"]
    assert len({r["filter"] for r in p}) == int(c["filters_detected"])
    assert min(float(r["signal_to_noise"]) for r in p) > 5
    for r in p:
        days = (when(r["mid_exposure_utc"]) - when(c["first_detection_utc"])).total_seconds() / 86400
        assert abs(days - float(r["days_since_first_detection"])) < 0.006
    late, err = c["f150w_flux_on_2026_10_10_percent_of_first"], c["f150w_flux_percent_error"]
    assert not late or float(late) + 2 * float(err) < 15
    print(f"{c['name']}: {len(p)} measurements in {c['filters_detected']} filters over {float(p[-1]['days_since_first_detection']):.0f} days")
    for f in sorted({r["filter"] for r in p}):
        m = [r for r in p if r["filter"] == f]
        span = float(m[-1]["days_since_first_detection"]) - float(m[0]["days_since_first_detection"])
        if span > 20:
            err = (float(m[0]["ab_mag_error"]) ** 2 + float(m[-1]["ab_mag_error"]) ** 2) ** 0.5
            print(f"   {f}: {m[0]['ab_mag']} to {m[-1]['ab_mag']}, change {float(m[-1]['ab_mag']) - float(m[0]['ab_mag']):+.2f} +/- {err:.2f} mag in {span:.0f} days")

table = {(f"{r['name']} ({r['filter']})", r["days_since_first_detection"], r["ab_mag"], r["ab_mag_error"]) for r in phot}
assert all((r["object"], r["days"], r["ab_mag"], r["error"]) in table for r in lc)
print("All checks passed")
