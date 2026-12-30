#!/usr/bin/env python3
"""Checks the main numbers of both follow-ups against results.json and second_check.json. Python 3, no packages."""
import json, pathlib
D = pathlib.Path(__file__).resolve().parent; R = json.loads((D/"results.json").read_text(encoding="utf8")); R["second_check.json"] = json.loads((D/"second_check.json").read_text(encoding="utf8")); bad = 0


def j(n): return R[n]
def lines(n): return R[n]


def say(what, value, page, tol):
    global bad; ok = abs(value-page) <= tol*(1+1e-9); bad += not ok; print(("ok   " if ok else "WRONG"), what, "|", f"{value:.9g}", "| page", page)


A, B, C2 = j("checks_t432.json"), j("checks_t329.json"), j("second_check.json"); f, g = j("orbit_t432_432.json"), j("orbit_t329_329.json"); a, b = j("stepA_t432.json"), j("stepA_t329.json")
print("== 432 Hz")
say("spin", f["f0"], 431.70083, 5e-6); say("its error", A["errors"]["f0"], 3e-5, 5e-6); say("orbital period", f["P"], 5655.28, .005); say("its error", A["errors"]["P"], .02, .005)
say("projected size", f["ax"], .07394, 5e-6); say("its error", A["errors"]["ax"], 7e-5, 5e-6); say("chance of a fluke, per million", a["chance"]*1e6, 1.4, .05); say("best window above pass mark", float(a["W"] > a["passmark"]), 1, 0); say("windows searched", (2000-50)/.25-5, 7800, 50)
say("RXTE's motion, light-seconds", A["rxte_delay_amplitude_lts"], .0164, 5e-5); say("orbit size / RXTE's motion", f["ax"]/A["rxte_delay_amplitude_lts"], 4.5, .05); say("RXTE's motion toward the source repeats, s", C2["432"]["RXTE"]["period_toward_source_s"], 5652, .5)
for n in ("plants_t432_00.json", "plants_t432_12.json"): p = j(n)[0]; assert p["kind"] == "onboard"; say("planted on-board signal, period", p["fit_P"], 5652, .5); say("  its size", p["fit_ax"], .0158, 5e-5)
k = {z["k"]: z["power"] for z in lines("spacecraft_factor_t432.jsonl")}; say("power, motion removed", k[1.0], 525, .5); say("power, motion left in", k[0.0], 378, .5)
x, y = [.8, .9, 1.], [k[.8], k[.9], k[1.]]; c = (y[0]+y[2]-2*y[1])/2; m = .9-.1*(y[2]-y[0])/4/c; say("best factor (README)", m, .95, .005); say("its error", .1/(-c)**.5, .05, .005)
for d in ("1", "2"): say(f"detector {d}: log10 chance below -30", float(A["detector "+d]["log10chance"] < -30), 1, 0)
say("above 30 keV: chance not small", float(A["above 30 keV"]["log10chance"] > -2), 1, 0); e = j("elsewhere_432.json"); say("other sources: smallest chance above 0.05", float(min(v["chance"] for q, v in e.items() if "chance" in v) > .05), 1, 0); say("  sources", len({q.split()[0] for q in e}), 3, 0)
s = C2["432"]; say("second check, power", s["fit"]["power"], 528, .5); say("  next best", s["search"]["tried"][1]["power"], 331, .5); say("  period", s["fit"]["period_s"], 5655.28, .005)
u, v, w = j("predict_t432_first.json"), j("predict_t432_even.json")[0], j("predict_t432_even_dense.json")[0]; say("strong half predicts weak: log10 chance below -4", float(u[0]["log10chance_from_null"] < -4), 1, 0)
say("weak half, first try", 10**u[1]["log10chance_from_null"], .03, .005); say("weak half, second try", 10**v["log10chance_from_null"], .25, .005); say("weak half, denser search: log10 chance below -4", float(w["log10chance_from_null"] < -4), 1, 0); say("one stretch left out: all five below 1e-4", sum(q["log10chance_from_null"] < -4 for q in j("predict_t432_loo.json")), 5, 0)
P = j("orbit_j1749_1036.json"); say("SWIFT J1749.4-2807 period", P["P"], 31740.7, 1); say("SAX J1808.4-3658 period", j("orbit_j1808_thin_401.json")["P"], 7249.16, .1)
print("== 329 Hz")
say("spin", g["f0"], 329.063436, 5e-7); say("its error", B["errors"]["f0"], 4e-6, 5e-7); say("orbital period", g["P"], 9958.70, .005); say("its error", B["errors"]["P"], .2, .05); say("projected size", g["ax"], .20777, 5e-6); say("its error", B["errors"]["ax"], 4e-5, 1e-5)
say("score", b["W"], 253, .5); say("pass mark", b["passmark"], 99, .5); say("next window", b["next"], 74, .5); n = j("predict_t329_new.json")[0]; say("later observations, power", n["predicted_at_best_fit"], 602, .5); say("  unrelated, highest", n["null_max"], 28, .5)
k = {z["k"]: z["power"] for z in lines("spacecraft_factor_t329.jsonl")}; say("power, motion removed", g["power"], 2116, .5); say("power, motion left in", k[0.0], 363, .5); s = C2["329"]["fit"]; say("second check, spin", s["spin_hz"], g["f0"], 5e-6); say("  period", s["period_s"], g["P"], .2)
q = j("position_t329.json")["offsets_within_9_of_best"]; say("directions allowed, east-west arcmin", max(z[0] for z in q)-min(z[0] for z in q), 50, 5); say("  north-south", max(z[1] for z in q)-min(z[1] for z in q), 50, 5); r = j("bursts_t329.json"); say("bursts", len(r), 6, 0); z = max(r, key=lambda z: z["best_power"]); say("strongest burst peak (left out), Hz", z["freq"], 324, .1); r = min((z for z in r if abs(z["freq"]-329.06) < 1), key=lambda z: z["chance"]); say("best hint, Hz", r["freq"], 329.6, .05); say("  chance in six bursts", 1-(1-r["chance"])**6, .25, .02)
print("all numbers agree" if not bad else f"{bad} WRONG"); raise SystemExit(bool(bad))
