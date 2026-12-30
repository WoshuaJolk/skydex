"""Counts the numbers of the follow-up again from the tables here. Plain Python, no network, a second."""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


five = {r["name"]: r for r in rows("delays.csv")}
print("THREE ALREADY PRINTED (Raiteri and others 2026, Table D.1)")
for n, r in five.items():
    if r["raiteri_days"]:
        d = abs(float(r["page_days"]) - float(r["raiteri_days"]))
        e = math.hypot(float(r["page_error"]), float(r["raiteri_error"]))
        print("  %-16s page %6s +- %-4s Raiteri %6s +- %-4s difference %4.1f days, %.1f combined errors"
              % (n, r["page_days"], r["page_error"], r["raiteri_days"], r["raiteri_error"], d, d / e))

print("\nSECOND PROGRAM")
for n, r in five.items():
    d = abs(float(r["page_days"]) - float(r["second_program_days"]))
    print("  %-16s %6s +- %-4s gain %5s | page minus this %5.1f days, %.1f combined errors" % (
        n, r["second_program_days"], r["second_program_error"], r["second_program_gain"], d,
        d / math.hypot(float(r["page_error"]), float(r["second_program_error"]))))

print("\nMEMORY FIXED AT 150 TO 2,000 DAYS (five.py)")
memory = rows("memory.csv")
for n in five:
    b = [int(m["best"]) for m in memory if m["name"] == n and m["memory_days"] != "all"]
    print("  %-16s best delays %d to %d" % (n, min(b, key=abs), max(b, key=abs)), "| all together:",
          ["%s: %s (68 in 100: %s to %s, 95: %s to %s)" % (m["drift"], m["best"], m["low68"], m["high68"], m["low95"], m["high95"])
           for m in memory if m["name"] == n and m["memory_days"] == "all"])

print("\nHOW MUCH WORSE THAN THE BEST DELAY (ln likelihood, straight line and curve as slow drift)")
profile = rows("profile.csv")
at = lambda n, d, k: next(float(p[k]) for p in profile if p["name"] == n and int(p["delay_days"]) == d)
for n, days in (("J1206-2543", (0, 50, 64, 80, 96, 110)), ("J0504-2446", (-34, -40, 0)), ("PS J2244-0550", (0, 36)),
                ("GraL J0045-3937", (0, 24, 34)), ("J0209-3841", (0, 48, 58))):
    print("  %-16s" % n, "; ".join("%d days: %.1f, %.1f" % (d, at(n, d, "ln_likelihood_line"), at(n, d, "ln_likelihood_curve"))
                                  for d in days))

print("\nHUBBLE CONSTANT, lens model unchanged: goes as one over the delay")
for n, other in (("J0504-2446", "raiteri_days"), ("J1206-2543", "second_program_days")):
    r = five[n]
    h = float(r["page_h0"]) * float(r["page_days"]) / float(r[other])
    print("  %-16s page %s, with %s days %.0f (%+.0f in 100)" % (n, r["page_h0"], r[other], h, 100 * (h / float(r["page_h0"]) - 1)))
