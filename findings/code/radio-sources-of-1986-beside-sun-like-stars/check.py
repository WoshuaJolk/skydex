"""Counts the main numbers of the entry again from stars.csv and places.csv. Plain Python, no packages, no network, under a second.
python3 check.py"""
import csv, math, os
here = os.path.dirname(os.path.abspath(__file__))
rows = lambda name: list(csv.DictReader(open(os.path.join(here, name), encoding="utf-8")))
STARS = {r["star"]: r for r in rows("stars.csv")}
PLACES = {(r["star"], r["source"], r["list"]): r for r in rows("places.csv")}
MAP, PATH = 0.7, 1.0        # errors added in each direction: one map against another, and a path around the star
num = lambda r, k: float(r[k])


def step(star, source, old, new, year=None):
    """How far source and star moved from the old list to the new one, in arcseconds, and how many errors lie between."""
    s, a, b = STARS[star], PLACES[star, source, old], PLACES[star, source, new]
    c = math.cos(math.radians(num(a, "dec_deg")))
    x = (num(b, "ra_deg") - num(a, "ra_deg")) * 3600 * c
    y = (num(b, "dec_deg") - num(a, "dec_deg")) * 3600
    t = num(b, "year") - (year or num(a, "year"))
    X, Y = num(s, "motion_east_mas_a_year") * t / 1000, num(s, "motion_north_mas_a_year") * t / 1000
    ex = math.hypot(num(a, "error_east_arcsec"), num(b, "error_east_arcsec"), MAP, PATH)
    ey = math.hypot(num(a, "error_north_arcsec"), num(b, "error_north_arcsec"), MAP, PATH)
    size = (X / ex) ** 2 + (Y / ey) ** 2
    return dict(source=math.hypot(x, y), star=math.hypot(X, Y), still=math.hypot(x / ex, y / ey), along=math.hypot((x - X) / ex, (y - Y) / ey),
                share=(x * X / ex ** 2 + y * Y / ey ** 2) / size, share_error=1 / math.sqrt(size), light="%.1f" % (num(b, "brightness_mJy") / num(a, "brightness_mJy")) if abs(num(b, "frequency_MHz") / num(a, "frequency_MHz") - 1) < 0.05 else "-")


PAIRS = [("HD 100623", "main", "NVSS", "RACS-mid", "planned"), ("HD 100623", "main", "NVSS", "RACS-low", "later"), ("HD 100623", "main", "Texas", "RACS-low", "later"),
         ("HD 187691", "main", "NVSS", "RACS-mid", "planned"), ("HD 187691", "main", "NVSS", "RACS-low", "later"), ("HD 187691", "main", "Texas", "RACS-low", "later"),
         ("HD 21899", "main", "SUMSS", "RACS-mid", "planned"), ("HD 21899", "southern part", "ATPMN", "RACS-low", "later"),
         ("HD 187923", "main", "NVSS", "RACS-mid", "later"), ("PSR B1133+16", "itself", "NVSS", "RACS-mid", "planned check")]


def place_of_star(star, year):
    s = STARS[star]
    t, d = (year - 2016) / 3.6e6, num(s, "dec_2016_deg")
    return num(s, "ra_2016_deg") + num(s, "motion_east_mas_a_year") * t / math.cos(math.radians(d)), d + num(s, "motion_north_mas_a_year") * t


def main():
    print("1. STEPS. 'Still' and 'with the star': how many errors away from each. Our rule: stays if under 3 and over 5\n")
    print("%-13s %-18s %-14s %6s %7s %6s %14s %8s" % ("star", "lists", "", "star", "source", "still", "with the star", "light"))
    for star, source, old, new, plan in PAIRS:
        r = step(star, source, old, new)
        a = PLACES[star, source, old]
        lo, hi = sorted(step(star, source, old, new, num(a, k))["along"] for k in ("year_first", "year_last"))
        print("%-13s %-18s %-14s %5.1f\" %6.1f\" %6.1f %5.1f (%.1f-%.1f) %6s" % (star, old + ">" + new, plan, r["star"], r["source"], r["still"], r["along"], lo, hi, r["light"]))
    print("\n   In brackets: for any year in which the old list may have seen the source. Light: new against old, only where both lists use nearly the same wavelength")

    # RACS-mid lies 1.20" too far north and 0.28" too far west around HD 187691 (median of 26 neighboring sources, see README)
    p = PLACES["HD 187691", "main", "RACS-mid"]
    keep = dict(p)
    p["ra_deg"] = num(p, "ra_deg") + 0.28 / 3600 / math.cos(math.radians(10.42))
    p["dec_deg"] = num(p, "dec_deg") - 1.20 / 3600
    r = step("HD 187691", "main", "NVSS", "RACS-mid")
    print("   HD 187691 with the shift of that map taken out: source %.1f\", %.1f errors from still, %.1f from the star's step" % (r["source"], r["still"], r["along"]))
    p.update(keep)

    print("\n2. THE SAME SOURCES AS IN 1973? Light at 408 MHz, between the lists at 150 and 887.5 MHz, against the Molonglo list")
    for star in ("HD 100623", "HD 187691", "HD 21899", "HD 187923"):
        f = lambda name: sum(num(r, "brightness_mJy") for (s, _, l), r in PLACES.items() if s == star and l == name and r["source"] != "southern part")
        slope = math.log(f("TGSS") / f("RACS-low")) / math.log(887.5 / 150)
        between = f("TGSS") * (150 / 408) ** slope
        m, y = PLACES[star, "main", "MRC"], {}
        for year in (1950, 1973):
            a, d = place_of_star(star, year)
            y[year] = math.hypot((num(m, "ra_deg") - a) * 3600 * math.cos(math.radians(d)), (num(m, "dec_deg") - d) * 3600)
        print("   %-10s expected %5.0f mJy, seen %5.0f. %4.0f\" from the star's place of 1973, %4.0f\" from that of 1950" % (star, between, num(m, "brightness_mJy"), y[1973], y[1950]))
    w1, w2 = (PLACES["HD 100623", k, "NVSS"] for k in ("main", "second"))
    share = num(w2, "brightness_mJy") / (num(w1, "brightness_mJy") + num(w2, "brightness_mJy"))
    mid = num(w1, "dec_deg") + share * (num(w2, "dec_deg") - num(w1, "dec_deg"))
    print("   HD 100623: the middle of both sources seen in 1995 lies %.0f\" from the Molonglo place, north to south (error 4\")" % abs((mid - num(PLACES["HD 100623", "main", "MRC"], "dec_deg")) * 3600))

    print("\n3. CHANCE")
    sources, area, stars, seen = 12070, 25772.0, 2803, 6     # Molonglo sources and square degrees from -85 to +18.5 degrees, without 3 degrees on both sides of the Milky Way's middle line
    one = sources / area * math.pi * (130 / 3600) ** 2
    lam = one * stars
    at_least = lambda n: 1 - sum(math.exp(-lam) * lam ** k / math.factorial(k) for k in range(n))
    print("   one star: 1 in %.0f. %d stars: %.1f expected, %d seen. That many or more: %.0f times in 100" % (1 / one, stars, lam, seen, 100 * at_least(seen)))


if __name__ == "__main__":
    main()
