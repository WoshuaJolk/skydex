"""Recompute the quoted numbers from the tables here. Standard library only."""
import csv, os, math
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(H, n)))]
T, E, M, A = rd("tess_depths.csv"), rd("eclipse_times.csv"), rd("model_depth.csv"), rd("asas_depths.csv")
print("deepest %.2f%%, shallowest %.2f%% in %.1f" % (max(t["main_depth_percent"] for t in T), *min((t["main_depth_percent"], t["year"]) for t in T)))
r = [e["minutes_late"] - e["model_minutes_late"] for e in E]
w = [1 / (e["error_min"] ** 2 + 0.35 ** 2) for e in E]
print("%d eclipse times, weighted scatter about the three-star model %.2f min" % (len(r), math.sqrt(sum(a * b * b for a, b in zip(w, r)) / sum(w))))
at = lambda y: min(M, key=lambda m: abs(m["year"] - y))["model_main_depth_percent"]
for y in (2027.0, 2027.5, 2029.5): print("model depth %.1f: %.2f%%" % (y, at(y)))
chi = lambda f: sum(((a["main_depth_percent"] - f(a["year_middle"])) / a["error_percent"]) ** 2 for a in A)
print("ASAS seasons, chi2 for 7 points: model %.1f, no eclipses %.1f, always 6.4%% %.1f" % (chi(at), chi(lambda y: 0), chi(lambda y: 6.4)))
