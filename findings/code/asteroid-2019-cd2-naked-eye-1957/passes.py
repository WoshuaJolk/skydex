"""Step 1. Every close pass in NASA JPL's list, 1900 to 2200. Writes close_large.csv (about 90 m or wider, inside the
Moon's distance) and candidates.csv (passes that could be bright enough for the eye if fully lit)."""
import json, time, urllib.request
import numpy as np, pandas as pd
AU = 149597870.7


def cad(q):
    with urllib.request.urlopen("https://ssd-api.jpl.nasa.gov/cad.api?fullname=true&" + q, timeout=100) as f:
        j = json.load(f)
    d = pd.DataFrame(j["data"], columns=j["fields"])
    for c in ("dist", "dist_min", "dist_max", "h", "jd"):
        d[c] = pd.to_numeric(d[c])
    time.sleep(1)
    return d


L = [cad(f"date-min={a}&date-max={b}&{q}") for a, b in (("1900-01-01", "2026-12-28"), ("2026-12-29", "2200-12-31"))
     for q in ("dist-max=0.01", "dist-max=0.2&h-max=21")]
d = pd.concat(L).drop_duplicates(["des", "cd"]).sort_values("jd")
d["km"] = (d.dist * AU).round()
d["width_m_guess"] = (1329e3 / np.sqrt(0.14) * 10 ** (-d.h / 5)).round(-1)
near = np.maximum(d.dist * AU - 6378, 300) / AU                      # nearest anyone on the ground can be
d["fully_lit"] = d.h + 5 * np.log10(near * (1 + near))
print(len(d), "passes;", (d.jd < 2461402.5).sum(), "past,", (d.jd >= 2461402.5).sum(), "to come")
b = d[(d.h <= 23) & (d.dist < 0.00257)].sort_values("km")
b[["fullname", "cd", "km", "h", "width_m_guess", "dist_min", "dist_max"]].to_csv("close_large.csv", index=False)
print(b[["fullname", "cd", "km", "h", "width_m_guess"]].head(6).to_string(index=False))
e = d[(d.h <= 23) & (d.dist_min * AU < 38011) & ~d.fullname.str.contains("Apophis")]
print("other wide ones that could still come closer than Apophis in 2029, at the 3-sigma edge:", len(e))
print(e[["fullname", "cd", "h", "km", "dist_min", "dist_max"]].to_string(index=False))
c = d[d.fully_lit < 7.2]
c[["des", "fullname", "cd", "jd", "dist", "h"]].to_csv("candidates.csv", index=False)
print(len(c), "candidates for the eye")
