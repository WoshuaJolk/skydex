"""Recalculates what can be recalculated from the printed numbers of the two public pages, and compares it with the entry.
Standard Python, no network:  python3 numbers.py
Taken from the pages and NOT recalculated here: the 24 (18 to 32) and 22 (17 to 28) a year, their shares, and the ranges for Andromeda.
They need the simulation (programs and printouts: https://setiswarm.com/#notes/research/nova_rate_four_lists/README.md
and https://setiswarm.com/#notes/research/novae_in_andromeda/README.md)."""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "rates.csv"))))
ok = True
def check(text, value, printed, within):
    global ok
    good = abs(value - printed) <= within; ok &= good
    print(f"{text}: {value:.1f}, printed {printed} ->", "fits" if good else "DOES NOT FIT")

# Andromeda: (hits - something else) / (share caught x years watched), two zones. The shares are printed rounded.
years = 4.71
center, outside = (28 - 1.0) / (0.33 * years), (50 - 5.4) / (0.60 * years)
check("Andromeda, center, novae a year", center, 17, 1.0)
check("Andromeda, outside, novae a year", outside, 16, 1.0)
check("Andromeda, sum", center + outside, 33, 1.0)
check("Andromeda, share of the hits that are probably something else, percent", 100 * 6.4 / 78, 8, 0.5)
check("Andromeda, listed lights that reached 19, a year", 152 / years, 32, 0.5)

# Milky Way: shares of 24 novae a year
check("Milky Way, seen and confirmed by a spectrum, a year", 24 * 0.46, 11, 0.5)
check("Milky Way, hidden by dust, a year", 24 * 0.38, 9, 0.5)
check("Milky Way, novae in the list of visible light, a year (December 2013 to July 2024)", 113 / 10.6, 11, 0.5)
check("Milky Way, the two programs apart, percent", 100 * (24 - 22) / 22, 10, 1.0)

mine = [r for r in rows if r["who"].startswith("this count (main") and r["range_percent"] == "95"][0]
for r in rows:
    if r["galaxy"] == "Milky Way" and "this count" not in r["who"] and "second" not in r["who"]:
        v = float(r["novae_a_year"]); print(f"{r['who']}: {v:.0f} a year,", "inside" if float(mine["low"]) <= v <= float(mine["high"]) else "outside", "our 95% range 18 to 32")
print("ALL FIT" if ok else "SOMETHING DOES NOT FIT")
