"""Recounts the numbers of this follow-up from fake-lines.csv and spikes-checked.csv (Python 3, nothing else needed)."""
import collections, csv, os
H = os.path.dirname(os.path.abspath(__file__)); rows = lambda f: list(csv.DictReader(open(os.path.join(H, f), encoding="utf8")))
F, S = rows("fake-lines.csv"), rows("spikes-checked.csv")
print("fake lines:", len(F), "in", len({r["desi_targetid"] for r in F}), "stars; cameras", sorted({r["camera"] for r in F}))
for name, two in (("seen twice", True), ("seen 3 or more times", False)):
    for lo, hi in ((32, 80), (80, 200), (200, 1000)):
        c = [int(r["caught"]) for r in F if r["outside_masks"] == "1" and (r["exposures"] == "2") == two and lo <= float(r["strength"]) < hi + (hi == 1000)]
        print(f"caught, {name}, strength {lo} to {hi}: {sum(c)} of {len(c)} = {100 * sum(c) / len(c):.1f} %; chart point at {(lo * hi) ** .5:.0f}")
c = [int(r["caught"]) for r in F if r["placed"] == "random"]; print(f"random wavelengths, nothing left out: {sum(c)} of {len(c)}")
print("real spikes checked:", len(S), "in", len({r["desi_targetid"] for r in S}), "stars")
M = [r for r in S if int(r["exposures_found"]) > 1]; print("with two or more exposures:", len(M))
for k, n in collections.Counter(r["result"] for r in M).most_common(): print("  ", k, n)
print("strength 27 to 32 among them:", sum(float(r["strength"]) < 32 for r in M))
print("bad camera fit at:", ", ".join(sorted(r["wavelength_A"] for r in M if r["result"] == "passes, bad camera fit")))
print("seen once:", len(S) - len(M), "undecided:", sum(r["result"] == "undecided" for r in S))
