"""Was it night at the telescope? Checks the clock of a table by the height of the sun. Python 3 alone, nothing to install.

1. Check your own table (text with commas, semicolons, tabs, | or spaces; or as VizieR sends it):
     python3 sun_check.py mytable.csv --column HJD --add 2400000 --lon -70.73 --lat -29.26
     --column  name of the time column, or its number (1 is the first)
     --add     what the label says has to be added to get a Julian date: 0 for JD, 2400000.5 for MJD,
               2400000 for "JD-2400000", 2450000 for "HJD-2450000"
     --lon --lat   place of the telescope in degrees, east and north are positive
     --only COLUMN=TEXT   only rows with this text in this column, for example Tel=Euler (one telescope at a time!)
     --star RA DEC   place of the star in degrees; then a second line counts only times when the star, too,
                     stood more than 15 degrees high. This helps to tell 8 hours from 12
   It prints how many of 100 times lie at night, as labeled and at every shift from -14 to +14 hours.

2. Without a file it recomputes the numbers of this entry from tables.csv and times.csv
   and ends with an error if one doesn't fit:
     python3 sun_check.py

"Night" means: the sun is more than 6 degrees below the horizon. Half a day forward and half a day back look
alike to the sun, so it can't tell whether to add or to take off. A suspicion is no proof. The place may be wrong,
the rows may come from several telescopes, and the times may be averages. Look for a second sign without the sun."""
import argparse
import csv
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SHIFTS = range(-14, 15)


def sun(jd, lon, lat):
    """Height of the sun in degrees, good to a few hundredths of a degree (formula of the Astronomical Almanac)"""
    d = jd - 2451545.0
    g = math.radians(357.528 + 0.9856003 * d)
    length = math.radians(280.460 + 0.9856474 * d + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    tilt = math.radians(23.439 - 0.0000004 * d)
    ra = math.atan2(math.cos(tilt) * math.sin(length), math.cos(length))
    dec = math.asin(math.sin(tilt) * math.sin(length))
    hour = math.radians(280.46061837 + 360.98564736629 * d + lon) - ra
    la = math.radians(lat)
    return math.degrees(math.asin(math.sin(la) * math.sin(dec) + math.cos(la) * math.cos(dec) * math.cos(hour)))


def star(jd, lon, lat, ra, dec):
    """Height of a star in degrees"""
    hour = math.radians(280.46061837 + 360.98564736629 * (jd - 2451545.0) + lon - ra)
    la, de = math.radians(lat), math.radians(dec)
    return math.degrees(math.asin(math.sin(la) * math.sin(de) + math.cos(la) * math.cos(de) * math.cos(hour)))


def night(times, hours=0):
    """How many of 100 times lie at night; times is a list of (Julian date, longitude, latitude)"""
    return 100 * sum(sun(jd + hours / 24, lon, lat) < -6 for jd, lon, lat in times) / len(times)


def rows_of(path):
    """Head and rows of a text table; lines that begin with # are skipped"""
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError as e:
        sys.exit(f"can't read {path}: {e.strerror}")
    lines = [l for l in text.splitlines() if l.strip() and l[0] != "#"]
    if not lines:
        sys.exit("no lines in " + path)
    for sep in "\t;|,":
        if sep in lines[0]:
            return [[x.strip() for x in r] for r in csv.reader(lines, delimiter=sep)]
    return [l.split() for l in lines]


def column(head, name):
    if name in head:
        return head.index(name)
    if name.isdigit() and 1 <= int(name) <= len(head):
        return int(name) - 1
    sys.exit(f"no column {name}; there are: {', '.join(head)}")


def own_table(a):
    rows = rows_of(a.file)
    j = column(rows[0], a.column)
    if a.only:
        name, _, text = a.only.partition("=")
        k = column(rows[0], name)
        rows = [r for r in rows if len(r) > k and text.lower() in r[k].lower()]
    values, skipped = set(), 0
    for r in rows:
        try:
            values.add(float(r[j]))
        except (ValueError, IndexError):
            skipped += 1
    if not values:
        sys.exit("no numbers in this column")
    times = [(v + a.add, a.lon, a.lat) for v in sorted(values)]
    first, last = times[0][0], times[-1][0]
    print(f"{len(times)} different times ({skipped} lines without a number, heads included), JD {first:.3f} to {last:.3f} as labeled")
    if not 2411000 < first <= last < 2470000:
        sys.exit("These aren't Julian dates of 1889 to 2050. Look at --add again.")
    nights = len({math.floor(t[0] + a.lon / 360) for t in times})
    rounded = sum(abs(t[0] * 2 - round(t[0] * 2)) < 1e-4 for t in times)
    share = {h: night(times, h) for h in SHIFTS}
    print("shift in hours   " + " ".join(f"{h:4d}" for h in SHIFTS))
    print("night, of 100    " + " ".join(f"{share[h]:4.0f}" for h in SHIFTS))
    if a.star:
        up = {h: 100 * sum(sun(t + h / 24, a.lon, a.lat) < -6 and star(t + h / 24, a.lon, a.lat, *a.star) > 15 for t, _, _ in times) / len(times) for h in SHIFTS}
        print("and the star up  " + " ".join(f"{up[h]:4.0f}" for h in SHIFTS))
    fits = [h for h in SHIFTS if h and share[h] >= 95]
    if rounded > len(times) / 2:
        print("Most times are whole or half days, so they are rounded or averages. This check says nothing about them.")
    elif len(times) < 30 or nights < 3:
        print("Fewer than 30 times or three nights: too few for a verdict.")
    elif share[0] >= 95:
        print("As labeled it was night. The label looks right. An error of less than some hours or of whole days can still hide.")
    elif share[0] < 50 and fits:
        print("Suspicious: as labeled the sun was mostly up, and at these shifts it was night: " + ", ".join(f"{h:+d}" for h in fits) + " hours.")
        print("If 12 is among them, JD and MJD may be mixed up. Else it may be local time.")
        print("The sun can't tell forward from back. Look for a second proof without the sun before you change a time.")
    else:
        print("Can't tell. Perhaps several telescopes, averages or the wrong place. Try one telescope at a time with --only.")


# ---- the numbers of the entry ----
wrong = []


def check(what, value, text, digits=1):
    ok = f"{value:.{digits}f}" == f"{text:.{digits}f}"
    if not ok:
        wrong.append(what)
    print(f"   {'ok   ' if ok else 'WRONG'} {what}: {value:.{digits}f}  [text: {text}]")


def at_most(k, n, p):
    """Chance of k or fewer out of n"""
    s, term = 0.0, (1 - p) ** n
    for i in range(k + 1):
        s += term
        term *= (n - i) / (i + 1) * p / (1 - p)
    return s


def solve(f):
    """The place where f turns from true to false"""
    a, b = 1e-9, 0.5
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if f(m) else (a, m)
    return a


def share(faults, right, seen):
    """Share of wrong clocks with its 95% range, allowing for the faults that the program doesn't notice"""
    n = faults + right
    low = solve(lambda p: 1 - at_most(faults - 1, n, p) < 0.025)
    high = solve(lambda p: at_most(faults, n, p) > 0.025)
    turn = lambda p: 100 * (p / (1 - p) / seen) / (1 + p / (1 - p) / seen)
    return [turn(p) for p in (faults / n, low, high)]


def entry():
    tables = list(csv.DictReader(open(HERE / "tables.csv", encoding="utf-8", newline="")))
    listed = {}
    for r in csv.DictReader(open(HERE / "times.csv", encoding="utf-8", newline="")):
        listed.setdefault(r["catalog"], []).append((float(r["number_in_the_table"]), float(r["longitude_east"]), float(r["latitude"])))
    print("1. Up to 100 times of each table: at night as labeled, and corrected, of 100   [all times of the table]")
    for t in tables:
        add, hours = float(t["days_to_add_by_the_label"]), float(t["hours_to_add_on_top"])
        times = [(v + add, lon, lat) for v, lon, lat in listed[t["catalog"]]]
        before, after = night(times), night(times, hours)
        a, b = float(t["night_as_listed_percent"]), float(t["night_corrected_percent"])
        fits = abs(before - a) < 5 and abs(after - b) < 5
        if not fits:
            wrong.append(t["catalog"])
        print(f"   {'ok   ' if fits else 'WRONG'} {t['catalog']:20s} {len(times):4d} times  {before:3.0f} -> {after:3.0f}   [{a:.1f} -> {b:.1f}]  {hours:+.0f} h")
    print("2. Counts")
    count = lambda key, word: sum(t[key].startswith(word) for t in tables)
    check("tables", len(tables), 23, 0)
    check("off by half a day", sum(abs(int(t["hours_to_add_on_top"])) == 12 for t in tables), 21, 0)
    check("off by 8 hours", sum(abs(int(t["hours_to_add_on_top"])) == 8 for t in tables), 2, 0)
    check("paper right, label at VizieR wrong", count("where_the_mistake_stands", "label at VizieR"), 5, 0)
    check("mistake in the paper itself", count("where_the_mistake_stands", "in the paper"), 5, 0)
    check("not known where", count("where_the_mistake_stands", "not known"), 13, 0)
    check("other rows look off, too", count("other_rows_look_off_too", "yes"), 5, 0)
    check("second proof of a kind added after the plan", count("second_proof_foreseen_in_the_plan", "no"), 7, 0)
    main, practice = count("counted_in_the_share", "yes, main"), count("counted_in_the_share", "yes, practice")
    check("in the share, main search", main, 15, 0)
    check("in the share, practice part", practice, 4, 0)
    planned = sum(t["counted_in_the_share"].startswith("yes") and t["second_proof_foreseen_in_the_plan"] == "yes" for t in tables)
    check("in the share with a planned second proof", planned, 13, 0)
    print("3. The share, of 100 catalogs. Taken as given: 632 and 102 right ones; the program notices 75.1 and 80.4 of 100 planted faults")
    seen = (0.751 * 632 + 0.804 * 102) / 734
    for name, faults, right, s, text in (("main search", main, 632, 0.751, (3.1, 1.7, 5.0)), ("practice part", practice, 102, 0.804, (4.7, 1.3, 11.4)),
                                         ("both", main + practice, 734, seen, (3.3, 2.0, 5.1)), ("both, only planned kinds of second proof", planned, 734, seen, (2.3, 1.2, 3.9)),
                                         ("main search without the three lucky ones", main - 3, 632, 0.751, (2.5, 1.3, 4.3))):
        for part, value, t in zip(("", ", low end", ", high end"), share(faults, right, s), text):
            check(name + part, value, t)
    if wrong:
        sys.exit("These don't fit the text: " + "; ".join(wrong))
    print("All numbers fit the text.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", nargs="?")
    p.add_argument("--column")
    p.add_argument("--add", type=float)
    p.add_argument("--lon", type=float)
    p.add_argument("--lat", type=float)
    p.add_argument("--only")
    p.add_argument("--star", type=float, nargs=2, metavar=("RA", "DEC"))
    args = p.parse_args()
    if not args.file:
        entry()
    elif None in (args.column, args.add, args.lon, args.lat):
        p.error("a table of your own needs --column, --add, --lon and --lat")
    else:
        own_table(args)
