#!/usr/bin/env python3
"""Print the flares in infrared and visible light and the rough time of a next one. Python 3 standard library only."""
import csv, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pipeline"); R = lambda n: list(csv.DictReader(open(os.path.join(P, n))))
w = [(float(r["year"]), float(r["w2_rel"]), float(r["w2_err"])) for r in R("neowise_visits.csv")]
q = [x[1] for x in w if x[0] < 2019.5]; print(f"4.6 um before mid-2019: {min(q):.2f} to {max(q):.2f} times the quiet level ({len(q)} visits)")
for a, b in ((2019.5, 2022.5), (2022.5, 2025)):
    m = max((x for x in w if a < x[0] < b), key=lambda x: x[1]); print(f"4.6 um maximum {a} to {b}: {m[1]:.2f} +- {m[2]:.2f} at {m[0]:.2f}")
print(f"4.6 um just before the second flare: {[x[1] for x in w if 2022 < x[0] < 2022.5][0]:.2f}")
z = [(float(r["mjd"]), float(r["flux_uJy"]), float(r["err"]), r["band"]) for r in R("ztf_bins.csv") if float(r["err"]) < 9]
for a, b in ((58600, 59000), (59650, 60100), (60550, 60900)):
    m = max((x for x in z if a < x[0] < b), key=lambda x: x[1] / x[2]); print(f"ZTF MJD {a} to {b}: {m[3]} +{m[1]} +- {m[2]} microJy at MJD {m[0]:.0f} ({m[1] / m[2]:.0f} sigma)")
v = [x for x in z if 59300 < x[0] < 59600]; k = sum(1 / x[2] ** 2 for x in v); print(f"ZTF between the flares (MJD 59300 to 59600): {sum(x[1] / x[2] ** 2 for x in v) / k:+.1f} +- {k ** -.5:.1f} microJy")
print("Next flare if the spacing stays 900 to 1050 days after MJD 60690: MJD", 60690 + 900, "to", 60690 + 1050)
