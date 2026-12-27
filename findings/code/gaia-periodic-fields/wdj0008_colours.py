"""Sensitivity of WDJ000844.56-254142.62 colours to omitting whole surveys.

Uses the published magnitudes, extinction coefficients and synthetic colours
of Haden Wasserbaech (@spartanhaden), https://github.com/macrogrants/skydex/pull/4338.
Run in a SkyDex checkout. No network or new observations are required.
"""
import csv
from pathlib import Path

data = (Path(__file__).resolve().parents[2] / "followups/gaia-periodic-fields"
        / "code/wdj0008-2541-not-a-blap/colours.csv")
with data.open(encoding="utf-8-sig") as stream:
    rows = list(csv.DictReader(stream))

def score(sample, key, reddening):
    """Profile out one magnitude offset, retaining the original error floors."""
    terms = []
    for row in sample:
        floor = 0.07 if "GALEX" in row["band"] else 0.03
        weight = 1 / (float(row["err"])**2 + floor**2)
        residual = (float(row["mag_ab"]) - float(row[key])
                    - reddening * float(row["dust_per_ebv"]))
        terms.append((residual, weight))
    offset = sum(v*w for v, w in terms) / sum(w for v, w in terms)
    return sum(w*(v-offset)**2 for v, w in terms)

def check():
    assert len(rows) == 10
    families = ("tmap7", "blackbody", "montrealDA", "montrealDB")
    # The published table groups GALEX, SkyMapper and PS1 in that order.
    for omitted, sample in [("none", rows), ("GALEX", rows[2:]),
                            ("SkyMapper", rows[:2]+rows[6:]), ("PS1", rows[:6])]:
        for ebv in (0.0174, 0.0):
            for family in families:
                scores = {float(key.split("_")[1]): score(sample, key, ebv)
                          for key in rows[0] if key.startswith(family+"_")}
                best = min(scores, key=scores.get)
                diff = min(v for t, v in scores.items() if t <= 35) - scores[best]
                print(f"omit={omitted} E={ebv:.4f} {family} n={len(sample)} "
                      f"chi2(35kK)={scores[35]:.2f} best={best}kK "
                      f"chi2={scores[best]:.2f} delta(<=35kK)={diff:.2f}")

if __name__ == "__main__":
    check()
