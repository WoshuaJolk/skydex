"""Recomputes the numbers in the entry from the attached tables. Python with numpy and pandas, under a minute.
systems.csv: one row per SB9 system (gr grade, -1 none; P SB9 period; G compared DR4 period; allG all DR4
periods of the source). build.py made it from the public catalogues."""
import os
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__))
g = pd.read_csv(os.path.join(H, "systems.csv"), dtype={"allG": str})
L = [np.array([float(v) for v in s.split(";")]) for s in g.allG]
ag = np.array([np.any(np.abs(x / p - 1) <= 0.05) for x, p in zip(L, g.P)])
w = g.P.between(20, 2000).values


def line(label, m):
    n, k = int(m.sum()), int((ag & m).sum())
    if n == 0:
        print(f"{label:34s} no system")
        return
    p = (k + 0.5) / (n + 1)
    print(f"{label:34s}{k:5d}/{n:<5d}{100 * k / n:6.1f} +/- {100 * np.sqrt(p * (1 - p) / n):.1f}")


groups = [("grade 0", g.gr == 0), ("grade 1", g.gr == 1), ("grade 2", g.gr == 2), ("grades 1 and 2", g.gr.between(0.5, 2.5)),
          ("grade 3", g.gr.between(2.6, 3.5)), ("grade 4", g.gr == 4), ("grade 5", g.gr > 4.5), ("grades 4 and 5", g.gr > 3.5), ("no grade", g.gr < 0)]
for title, sel in (("SB9 period 20 to 2000 d", w), ("all periods", np.ones(len(g), bool))):
    print("==", title, int(sel.sum()), "systems")
    for name, m in groups:
        line(name, sel & m.values)
    rng = np.random.default_rng(1)
    I = np.flatnonzero(sel)
    a = []
    for _ in range(300):
        P = rng.permutation(g.P.values[I])
        a.append(np.mean([np.any(np.abs(L[i] / p - 1) <= 0.05) for i, p in zip(I, P)]))
    print(f"control, periods shuffled: {100 * np.mean(a):.1f} per cent, largest of 300 {100 * np.max(a):.1f}")

print("== robustness, SB9 period 20 to 2000 d")
low, three, high = g.gr.between(0.5, 2.5).values, g.gr.between(2.6, 3.5).values, (g.gr > 3.5).values
gaia = ((g.year >= 2022) | g.Ref.astype(str).str.contains("Gaia", case=False)).values
print("compared orbits published 2022 or later, or citing Gaia:", int((gaia & w).sum()))
for name, m in (("without them", ~gaia), ("published before 1990", (g.year < 1990).values),
                ("without differences above 5x", (g.kind != "other loop").values),
                ("without RVS-table orbits", (g.type != "RVS").values)):
    for gn, gm in (("grades 1-2", low), ("grade 3", three), ("grades 4-5", high)):
        line(f"{name}, {gn}", w & m & gm)

near = np.array([np.min(np.abs(x / p - 1)) for x, p in zip(L, g.P)])
good = g.gr.values > 2.5
for lim in (0.02, 0.05, 0.1, 0.2):
    print(f"within {100 * lim:.0f} per cent: grades 1-2 {100 * np.mean(near[w & low] <= lim):.1f}, grades 3-5 {100 * np.mean(near[w & good] <= lim):.1f}")
mag = pd.to_numeric(g.mag, errors="coerce").values
for name, m in (("brighter than 7 mag", mag < 7), ("7 mag or fainter", mag >= 7), ("period below 200 d", g.P.values < 200),
                ("period 200 d or more", g.P.values >= 200), ("before 1985", g.year.values < 1985), ("1985 or later", g.year.values >= 1985)):
    line(f"{name}, grades 1-2", w & low & m)
    line(f"{name}, grades 3-5", w & good & m)
print("grades 1-2, differing:", int((w & low & ~ag).sum()), "of which above 5x:", int((w & low & ~ag & (g.kind == "other loop").values).sum()))

print("== the", int(((g.gr >= 3) & ~ag).sum()), "differing systems of grade 3 or better (all periods), first rule that fits")
c = g[(g.gr >= 3) & ~ag]
count = {"factor above 5": 0, "half or double": 0, "DR4 period near 63, 183 or 365 d": 0, "2 periods differ by 1 or 2 cycles a year": 0, "rest": 0}
for P, Q in zip(c.P, c.G):
    r, df = Q / P, abs(1 / P - 1 / Q) * 365.25
    if max(r, 1 / r) > 5:
        k = "factor above 5"
    elif abs(r / 2 - 1) < 0.03 or abs(r * 2 - 1) < 0.03:
        k = "half or double"
    elif any(abs(Q / s - 1) <= 0.05 for s in (62.97, 182.6, 365.25)):
        k = "DR4 period near 63, 183 or 365 d"
    elif abs(df - 1) < 0.06 or abs(df - 2) < 0.06:
        k = "2 periods differ by 1 or 2 cycles a year"
    else:
        k = "rest"
    count[k] += 1
for k, v in count.items():
    print(f"   {k}: {v}")

print("== named systems")
for name in ("HIP 57173",):
    r = g[g.Name == name].iloc[0]
    print(f"   {name:12s} grade {r.gr:+.0f}  SB9 {r.P:.3f} d  DR4 {r.G:.3f} d ({r.type})  SB9 paper {r.Ref}")
print("== SB9 position against the star of the orbit")
for r in pd.read_csv(os.path.join(H, "positions.csv")).itertuples():
    a = [float(v) for v in r.sb9_ra.split()]
    b = [abs(float(v)) for v in r.sb9_dec.split()]
    ra = 15 * (a[0] + a[1] / 60 + a[2] / 3600)
    de = (-1 if r.sb9_dec.startswith("-") else 1) * (b[0] + b[1] / 60 + b[2] / 3600)
    u = lambda x, y: np.array([np.cos(np.radians(y)) * np.cos(np.radians(x)), np.cos(np.radians(y)) * np.sin(np.radians(x)), np.sin(np.radians(y))])
    sep = np.degrees(np.arccos(np.clip(u(ra, de) @ u(r.star_ra, r.star_dec), -1, 1)))
    print(f"   SB9 {r.sb9} {r.star}: {sep:.2f} degrees")
# chart table
I = w
out = "grade,percent,err,group,agree,total\n"
for x, name, m in ((1, "grade 1", g.gr == 1), (2, "grade 2", g.gr == 2), (3, "grade 3", g.gr.between(2.6, 3.5)), (4, "grade 4", g.gr == 4), (5, "grade 5", g.gr > 4.5), (6, "no grade", g.gr < 0)):
    n, k = int((I & m.values).sum()), int((ag & I & m.values).sum())
    p = (k + 0.5) / (n + 1)
    out += f"{x},{100 * k / n:.1f},{100 * np.sqrt(p * (1 - p) / n):.1f},{'no grade' if x == 6 else 'graded'},{k},{n}\n"
p = os.path.join(H, "chart.csv")
if os.path.exists(p):
    print("chart.csv matches:", open(p).read() == out)
else:
    open(p, "w", newline="\n").write(out)
