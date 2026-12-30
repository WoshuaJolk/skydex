"""Recounts the page's main numbers from its two tables (standard library only)."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(H, "folded-light-curves.csv"))))
res = {r["name"][-5:]: r for r in csv.DictReader(open(os.path.join(H, "results.csv")))}


def width(ph, v, mid):
    """length of the eclipse near phase `mid` at half its depth, in orbits (straight lines between bins)"""
    w = [i for i, p in enumerate(ph) if abs(p - mid) < 0.15]
    top = max(w, key=lambda i: v[i]); half = v[top] / 2; edge = []
    for step in (-1, 1):
        i = top
        while v[i + step] > half: i += step
        edge.append(ph[i] + (ph[i + step] - ph[i]) * (v[i] - half) / (v[i] - v[i + step]))
    return edge[1] - edge[0]


for s in ("15824", "19587"):
    use = [r for r in rows if r[f"dimming_{s}_mag"]]; r = res[s]   # a phase bin with fewer than 3 points is blank
    ph = [float(x["phase"]) for x in use]; v = [float(x[f"dimming_{s}_mag"]) for x in use]
    a, b = width(ph, v, 0.0), width(ph, v, 0.5)
    print(f"OGLE-LMC-ECL-{s}: long eclipse {a:.3f} of the orbit, short {b:.3f}, ratio {a / b:.2f}")
    print(f"  V dimming over I dimming: long {float(r['VI_long']):.2f}, short {float(r['VI_short']):.2f}")
    print(f"  two plain stars: reduced chi2 {r['stretched_rchi2']}, colours cost chi2 {float(r['two_star_colour_cost_chi2']):.0f}, weaker test {float(r['weaker_colour_test_cost_chi2']):.0f}")
