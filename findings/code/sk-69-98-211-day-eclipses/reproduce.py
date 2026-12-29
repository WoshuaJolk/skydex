"""Sk -69 98: what this page says that can be worked out from the two tables beside it. Standard library only.

  python3 reproduce.py

1. The depth of the eclipse of 8 November 2022 in VISTA J, from the 48 frames in eclipse in Sk-69-98-archival-eclipses.csv.
2. The next mid-eclipses, from the period and epoch in Sk-69-98-positions-and-times.csv.
3. Where the eclipse of 22-23 June 2027 can be seen: for each site the hours when the Sun is more than 12 degrees
   below the horizon and the star more than 20 degrees above it. Good to a few minutes; weather, local horizon and
   the limits of a telescope are not in it.
"""
import csv, datetime as dt, math, os, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
rows = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), encoding="utf-8")))
T14, T23 = 1.12, 0.37          # days: whole eclipse, flat bottom (Zenodo record, version 5)
SUN, STAR = -12.0, 20.0        # degrees
SITES = [("La Silla, Chile", -29.26, -70.73), ("Paranal, Chile", -24.63, -70.40), ("Sutherland, South Africa", -32.38, 20.81),
         ("Siding Spring, Australia", -31.27, 149.06), ("Hobart, Tasmania", -42.88, 147.33),
         ("Mount John, New Zealand", -43.99, 170.46), ("Dome C, Antarctica", -75.10, 123.33), ("South Pole", -90.0, 0.0)]

val = {r["item"]: r["value"] for r in rows("Sk-69-98-positions-and-times.csv")}
ra, dec = float(val["RA_deg_ICRS"]), float(val["Dec_deg_ICRS"])
(P, eP), (T0, eT0) = ([float(x) for x in val[k].split("+-")] for k in ("period_days", "T0_BTJD"))

def utc(btjd):                 # the star is close to the ecliptic pole: the light-travel correction is under a minute
    return dt.datetime(2000, 1, 1, 12) + dt.timedelta(days=btjd + 2457000 - 2451545, seconds=-69.2)

def altitude(t, ra_deg, dec_deg, lat, lon):
    d = (t - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400
    ha = math.radians(280.46062 + 360.98564737 * d + lon - ra_deg)
    a, b = math.radians(lat), math.radians(dec_deg)
    return math.degrees(math.asin(math.sin(a) * math.sin(b) + math.cos(a) * math.cos(b) * math.cos(ha)))

def precessed(t):              # mean position of date
    y = (t - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400 / 36525
    a, d = math.radians(ra), math.radians(dec)
    m, n = 1.2812 * y, 0.5567 * y
    return ra + m + n * math.sin(a) * math.tan(d), dec + n * math.cos(a)

def sun(t):
    d = (t - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400
    g = math.radians(357.529 + 0.98560028 * d)
    l = math.radians(280.459 + 0.98564736 * d + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g))
    e = math.radians(23.439 - 0.00000036 * d)
    return math.degrees(math.atan2(math.cos(e) * math.sin(l), math.cos(l))), math.degrees(math.asin(math.sin(e) * math.sin(l)))

def windows(lat, lon, a, b):
    out, t, step = [], a.replace(second=0, microsecond=0), dt.timedelta(minutes=1)
    while t <= b:
        h = altitude(t, *precessed(t), lat, lon)
        if h > STAR and altitude(t, *sun(t), lat, lon) < SUN:
            if out and t - out[-1][1] <= step: out[-1][1] = t; out[-1][2] = min(out[-1][2], h); out[-1][3] = max(out[-1][3], h)
            else: out.append([t, t, h, h])
        t += step
    return out

if __name__ == "__main__":
    v = [r for r in rows("Sk-69-98-archival-eclipses.csv") if r["survey"].startswith("VISTA")]
    f = lambda word: [float(r["rel_flux_flat_fielded"]) for r in v if r["used_as"] == word]
    ins, out = f("in eclipse"), f("out of eclipse")
    print(f"VISTA J: {len(ins)} frames in eclipse, {len(out)} out; depth {100 * (1 - st.mean(ins)):.1f} % (1 minus the mean flux in eclipse)")
    for E in (15, 16):
        m = T0 + E * P
        print(f"cycle {E}: mid-eclipse BTJD {m:.3f} = {utc(m) + dt.timedelta(seconds=30):%Y-%m-%d %H:%M} UTC, +- {24 * math.hypot(eT0, E * eP):.1f} h from the errors of T0 and period (the table of the record leaves out the 69 s between TDB and UTC)")
    m = T0 + 15 * P
    a, b, c, d = (utc(m + x) for x in (-T14 / 2, -T23 / 2, T23 / 2, T14 / 2))
    print(f"June 2027: starts {a:%d %b %H:%M}, flat bottom {b:%d %b %H:%M} to {c:%d %b %H:%M}, ends {d:%d %b %H:%M} UTC")
    with open(os.path.join(HERE, "june-2027-visibility.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["site", "lat_deg", "lon_deg_east", "part", "from_utc", "to_utc", "hours", "star_altitude_min_deg", "star_altitude_max_deg"])
        for name, lat, lon in SITES:
            for part, x, y in (("whole eclipse", a, d), ("flat bottom", b, c)):
                got = windows(lat, lon, x, y)
                for s, e, lo, hi in got: w.writerow([name, lat, lon, part, f"{s:%Y-%m-%d %H:%M}", f"{e:%Y-%m-%d %H:%M}", f"{(e - s).total_seconds() / 3600:.1f}", round(lo), round(hi)])
                if not got: w.writerow([name, lat, lon, part, "never", "", "0.0", "", ""])
    print(open(os.path.join(HERE, "june-2027-visibility.csv"), encoding="utf-8").read())
