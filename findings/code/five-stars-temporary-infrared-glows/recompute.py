"""Recompute the peak rise of each star from visits.csv: python3 recompute.py
visits.csv: medians of the NEOWISE single exposures per half-year visit (at least 5 exposures). quiet = visit used for the star's normal level."""
import csv, os, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "visits.csv"))))
for star in dict.fromkeys(r["star"] for r in rows):
    v = [r for r in rows if r["star"] == star]
    out = []
    for band in ("w2", "w1"):
        level = st.median(float(r[band]) for r in v if r["quiet"] == "True")
        rise = [(10 ** (-0.4 * (float(r[band]) - level)) - 1) * 100 for r in v]
        if band == "w2":
            i = max(range(len(v)), key=lambda j: rise[j])
        out.append(f"{band.upper()} {rise[i]:+.0f} %")
    print(star, f"peak {float(v[i]['year']):.1f}", *out)
