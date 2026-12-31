#!/usr/bin/env python3
"""Recompute the numbers quoted on the page from the attached tables (standard library only).

catalog.csv        84 objects: positions, spectra compared, line changes, WISE change between the spectral dates
wise_visits.csv    WISE/NEOWISE medians per six-month visit (only exposures with good quality flags)
lead_spectrum.csv  the two spectra of SDSS J150820.77+012056.8, rest wavelength, 3-pixel bins

WISE rule: the later value is the NEOWISE visit nearest the later spectrum. The earlier value is the NEOWISE
visit nearest the earlier spectrum or, for spectra before December 2013, the 2010 AllWISE magnitude.
Visits more than 250 days from a spectrum are not used, so some objects have no value.
"""
import csv, math, statistics as st
from pathlib import Path

HERE = Path(__file__).parent
cat = list(csv.DictReader((HERE / "catalog.csv").open()))
visits = {}
for r in csv.DictReader((HERE / "wise_visits.csv").open()):
    visits.setdefault(r["certified_id"], []).append(r)


def nearest(rows, band, mjd):
    ok = [r for r in rows if r[band]]
    r = min(ok, key=lambda r: abs(float(r["mjd"]) - mjd), default=None)
    return float(r[band]) if r and abs(float(r["mjd"]) - mjd) <= 250 else None


def change(c, band):
    rows, m1, m2 = visits[c["certified_id"]], int(c["mjd1"]), int(c["mjd2"])
    late, early = nearest(rows, band, m2), nearest(rows, band, m1)
    if early is None and m1 < 56640 and c["aw_" + band]:
        early = float(c["aw_" + band])
    return None if late is None or early is None else late - early


n = len(cat)
off = [c for c in cat if c["direction"] == "turn-off"]
print(f"objects {n}, off {len(off)}, on {n - len(off)}")
print("SDSS DR17 pairs", sum(c["pool"] == "DR20xDR17" for c in cat), "| DESI DR1 pairs", sum(c["pool"] == "DR20xDESI" for c in cat))
z = [float(c["z"]) for c in cat]
dt = [float(c["dt_yr"]) for c in cat]
print(f"redshift {min(z):.4f} to {max(z):.4f}, median {st.median(z):.4f}; median gap {st.median(dt):.2f} yr")
print("with an earlier report", sum(bool(c["earlier_report"]) for c in cat), "| with a caution", sum(bool(c["caveat"]) for c in cat))
for c in cat:
    for b in ("w1", "w2"):
        v = change(c, b)
        have = c[f"d{b}_between_spectra"]
        assert (v is None and have == "") or abs(v - float(have)) < 6e-4, (c["certified_id"], b, v, have)
sign = lambda c: 1 if c["direction"] == "turn-off" else -1
both = [c for c in cat if c["dw1_between_spectra"] and c["dw2_between_spectra"]]
for label, sel in (("all measured", both), ("first spectrum 2010 or later", [c for c in both if int(c["mjd1"]) >= 55200])):
    for b in ("w1", "w2"):
        v = [float(c[f"d{b}_between_spectra"]) * sign(c) for c in sel]
        k = sum(x > 0 for x in v)
        p = sum(math.comb(len(v), i) for i in range(k, len(v) + 1)) / 2 ** len(v)
        print(f"{label}, {b.upper()}: same way {k} of {len(v)} (p = {p:.1e}), median {st.median(v):.2f} mag, against by 0.2 mag or more {sum(x <= -0.2 for x in v)}")
strong = [c for c in both if all(float(c[f"d{b}_between_spectra"]) * sign(c) >= 0.2 for b in ("w1", "w2"))]
print("both bands moved the same way by 0.2 mag or more:", len(strong))
lead = next(c for c in cat if c["certified_id"] == "CLAGN-DR20-005")
print("lead", {k: lead[k] for k in ("j_name", "z", "mjd1", "mjd2", "hb_flux_ratio", "ha_flux_ratio", "hb_nsigma", "ha_nsigma", "dm_4200_spec", "dw1_between_spectra", "dw2_between_spectra")})
