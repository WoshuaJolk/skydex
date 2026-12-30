"""Recounts the numbers of this follow-up from scores.csv (Python 3, nothing else needed).
score = ln(average likelihood of the Gaia DR4 positions with the published orbit / without it).
Group: a share f of the claimed wobbles is real, L(f) = product of f*exp(score) + 1 - f, all f from 0 to 1 equally likely before."""
import csv, math, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "scores.csv"), encoding="utf8")))
F = [i / 400 for i in range(401)]
def post(v):
    l = [sum(math.log(f * math.exp(max(-60, min(60, x))) + 1 - f) if f < 1 else max(-60, min(60, x)) for x in v) for f in F]
    m = max(l); p = [math.exp(x - m) for x in l]; s = sum(p); return [x / s for x in p]
def q(p, z):
    c = 0
    for f, x in zip(F, p):
        c += x
        if c >= z: return f
def say(name, v): p = post(v); print(f"{name}: {len(v)} stars, share real {q(p, .5):.2f} (95 % {q(p, .025):.2f}-{q(p, .975):.2f})"); return p
def lower(a, b):   # chance that share a is below share b
    c = out = 0
    for x, y in zip(a, b): c += x; out += y * (c - x)
    return out
S = lambda rows, k="score": [float(r[k]) for r in rows]
T = [r for r in R if r["sample"] == "claimed"]; C = [r for r in R if r["sample"] == "comparison"]; G = [r for r in C if r["kind"] == "SB9 pair, giant"]
v = S(T); print("claimed planets with score over +3:", sum(x > 3 for x in v), "| under -3:", sum(x < -3 for x in v), "| between:", sum(-3 <= x <= 3 for x in v))
print("real companions with score under -3:", sum(x < -3 for x in S(C)))
a = say("57 smaller giants", v); b = say("real companions of bright stars", S(C)); g = say("of these, giants", S(G))
print("comparison kinds:", {k: sum(r["kind"] == k for r in C) for k in sorted({r["kind"] for r in C})})
print(f"chance that the claimed share is lower than all comparison stars: {lower(a, b):.4f}, than the giants among them: {lower(a, g):.2f}")
say("the same 57 with Bhosale's own ln BF", S(T, "bhosale_lnBF"))
BD = ("HD 125390 b", "HD 139357 b", "HD 180314 b", "HIP 97233 b"); say("without four possible brown dwarfs", S([r for r in T if r["name"] not in BD]))
say("without mu Leo", S([r for r in T if r["name"] != "mu Leo b"]))
say("G under 6", S([r for r in T if float(r["G"]) < 6])); say("G 6 and over", S([r for r in T if float(r["G"]) >= 6]))
