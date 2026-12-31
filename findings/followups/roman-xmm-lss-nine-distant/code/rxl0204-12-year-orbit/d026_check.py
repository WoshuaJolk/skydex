"""Recomputes the R1400-D026 scores in the Corrections section (Python 3, no packages, offline)."""
import csv, math, pathlib
H = pathlib.Path(__file__).resolve().parent
N = list(csv.DictReader(open(H / "d026_nights.csv"))); C = list(csv.DictReader(open(H / "d026_controls.csv")))
def score(rows):  # nightly signal-to-noise, held to 5, weighted by the expected value
    w = [float(r["expected_snr_at_r24.9"]) for r in rows]; z = [max(-5, min(5, float(r["snr_on_orbit"]))) for r in rows]
    return sum(a * b for a, b in zip(z, w)) / math.sqrt(sum(b * b for b in w))
for name, rows, col in (("2025-26, nights outside the published fit", [r for r in N if r["night_in_published_fit"] == "no"], "score_nights_outside_fit"),
                        ("2025-26, nights in the published fit", [r for r in N if r["night_in_published_fit"] == "yes"], "score_nights_in_fit"),
                        ("2024", [r for r in N if r["images"] == "2024"], "score_2024")):
    c = [float(r[col]) for r in C]; s = score(rows)
    print(f"{name}: {len(rows)} nights, score {s:.1f}; best of {len(c)} shifted paths {max(c):.1f}; at or above: {sum(x >= s for x in c)}")
