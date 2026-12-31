"""Folds ZTF and Gaia DR4 brightness of WDJ000210.16+522147.54 on the 4.27-hour period (standard library only)."""
import csv, os
P, T0 = 0.17774110, 59400.16736  # days; mid-dip, heliocentric MJD (UTC)
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "points.csv"))))
for r in rows:
    r["t"], r["f"], r["e"] = float(r["mjd_utc_heliocentric"]), float(r["relative_flux"]), float(r["error"])
    r["m"] = ((((r["t"] - T0) / P + 0.5) % 1) - 0.5) * P * 1440  # minutes from mid-dip
def mean(rs):
    w = [1 / r["e"] ** 2 for r in rs]
    return sum(a * r["f"] for a, r in zip(w, rs)) / sum(w), sum(w) ** -0.5
for name in ("ZTF g", "ZTF r", "Gaia G"):
    rs = [r for r in rows if r["source"] == name]
    inside = [r for r in rs if abs(r["m"]) < 1]
    print(name, len(rs), "points;", len(inside), "within 1 min of mid-dip", ("mean flux %.2f +/- %.2f" % mean(inside)) if inside else "")
gaia = sorted((r for r in rows if r["source"] == "Gaia G"), key=lambda r: r["f"])
print("Faintest five Gaia visits (flux, minutes from mid-dip):", [(round(r["f"], 2), round(r["m"], 1)) for r in gaia[:5]])
print("Gaia visits within 1.6 min of mid-dip:", sum(abs(r["m"]) < 1.6 for r in gaia), "of", len(gaia))
