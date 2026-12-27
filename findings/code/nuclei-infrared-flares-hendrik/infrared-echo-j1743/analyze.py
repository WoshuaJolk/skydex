#!/usr/bin/env python3
# Quiet level, flare factor and dust temperature from NEOWISE epochs. Standard library only.
import csv, math, os
A = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "neowise.csv"))))
B = lambda l, t: l ** -3 / (math.exp(14387.77 / l / t) - 1)
def temp(r, z):
    a, b = 250.0, 4000.0
    for _ in range(60):
        m = (a + b) / 2
        if B(4.6028 / (1 + z), m) / B(3.3526 / (1 + z), m) > r: a = m
        else: b = m
    return a
med = lambda v: sorted(v)[len(v) // 2]
for g, end, z in (("J1743", 2021.4, 0.0408), ("CGCG533", 2017.9, 0.050)):
    R = [{k: float(v) for k, v in x.items() if k != "galaxy"} for x in A if x["galaxy"] == g]
    Q = [x for x in R if x["year"] < end]; q1, q2 = med([x["w1_mjy"] for x in Q]), med([x["w2_mjy"] for x in Q])
    sd = (sum((x["w2_mjy"] - q2) ** 2 for x in Q) / len(Q)) ** .5 / q2
    print(f"{g}: {len(Q)} quiet epochs, W2 {q2:.2f} mJy, scatter {100 * sd:.1f}%")
    for x in R:
        if x["year"] > end:
            e1, e2 = x["w1_mjy"] - q1, x["w2_mjy"] - q2
            t = f", excess color temperature {temp(e2 / e1, z):.0f} K" if e1 > .1 * q1 else ""
            print(f"  {x['year']:.2f} W2 factor {x['w2_mjy'] / q2:.1f}, W1 factor {x['w1_mjy'] / q1:.1f}{t}")
