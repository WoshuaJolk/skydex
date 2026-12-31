#!/usr/bin/env python3
"""Counts the numbers of the entry again from the tables beside it. Plain Python 3, no packages, no network, a few seconds.
Run: python3 check.py     Every line ends with "ok" or "DIFFERS"; the program ends with an error if one differs."""
import csv, math, os, sys
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
YEAR = 365.25                    # days
C_KMS = 299792.458
LY_PER_PC = 3.261563777
TDB = timedelta(seconds=65)      # clock of the planet tables minus UTC, good to 25 s for 1972 to 2033
bad = 0


def table(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def show(text, ok):
    global bad
    bad += not ok
    print("%s  ->  %s" % (text, "ok" if ok else "DIFFERS"))


def utc(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S" if s.count(":") == 2 else "%Y-%m-%d %H:%M")


def year_of(t):                  # decimal Julian year
    return 2000.0 + ((t + TDB) - datetime(2000, 1, 1, 12)).total_seconds() / 86400 / YEAR


class Star:
    """Straight motion in space. Units: light-years, years."""
    def __init__(self, r, plx=None):
        a, d = math.radians(float(r["ra"])), math.radians(float(r["dec"]))
        p = plx or float(r["plx"])
        self.dist = 1000 / p * LY_PER_PC
        self.epoch = float(r["epoch"])
        u = (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))
        e = (-math.sin(a), math.cos(a), 0.0)
        n = (-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d))
        k = self.dist * math.radians(1 / 3.6e6)
        w = float(r["rv"] or 0) / C_KMS
        self.p0 = [self.dist * x for x in u]
        self.v = [k * (float(r["pmra"]) * e[i] + float(r["pmdec"]) * n[i]) + w * u[i] for i in range(3)]

    def place(self, t):          # t: decimal year at the star. The catalog's picture left it self.dist years before the epoch
        s = t - self.epoch + self.dist
        return [self.p0[i] + self.v[i] * s for i in range(3)]

    def meet(self, sent):        # a signal sent in the year `sent` meets the star: when, where, how far
        t = sent + self.dist
        for _ in range(8):
            q = self.place(t)
            n = math.sqrt(sum(x * x for x in q))
            t = sent + n
        return t, q, n

    def answer(self, sent):      # way out, turned round at once, way back from the same place (Earth's own place left out: a quarter of an hour at most)
        t, _, n = self.meet(sent)
        return t, t + n


def when(sent, start_year, end_year):
    return sent + timedelta(days=(end_year - start_year) * YEAR)


def apart(a, b):                 # arcminutes between two directions
    na, nb = (math.sqrt(sum(x * x for x in v)) for v in (a, b))
    d = math.sqrt(sum((x / na - y / nb) ** 2 for x, y in zip(a, b)))
    return math.degrees(2 * math.asin(d / 2)) * 60


def vector(ra, dec):
    a, d = math.radians(ra), math.radians(dec)
    return (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))


stars = {r["name"]: r for r in table("stars.csv")}
passes = table("passes.csv")

print("1. The passes and their days")
show("stars in the list: %d" % len(stars), len(stars) == 135)
show("passes: %d, from %s to %s" % (len(passes), min(r["pass_utc"] for r in passes)[:4], max(r["pass_utc"] for r in passes)[:4]), len(passes) == 89)
worst = worst_e = 0
for r in passes:
    s = stars[r["catalog_name"]]
    st = Star(s)
    sent = utc(r["pass_utc"])
    y = year_of(sent)
    t, back = st.answer(y)
    day = when(sent, y, back)
    worst = max(worst, abs((day - utc(r["answer_day"] + " 12:00")).total_seconds()) / 86400 - 0.5)
    # one error: distance (at least 0.02 thousandths of an arcsecond) and speed (50 km/s where none is known)
    e = 2 * st.dist * YEAR * math.hypot(float(s["e_plx"]), 0.02) / float(s["plx"])
    ev = 2 * YEAR * abs(t - (st.epoch - st.dist)) * (float(s["e_rv"] or 0) or 50) / C_KMS
    worst_e = max(worst_e, abs(math.hypot(e, ev) - float(r["error_days"])) / float(r["error_days"]))
show("our answer days against the table: at most %.2f days outside the printed day" % worst, worst < 0.05)
show("the errors against the table: at most %.0f in 100 apart" % (100 * worst_e), worst_e < 0.25)
early = [r for r in passes if r["answer_day"] < "2040"]
coming = [r for r in early if r["answer_day"] > "2026-12-31"]
kinds = {k: sum(r["class"] == k for r in early) for k in ("A", "B1", "B2", "C")}
show("answer day before 2040: %d, by class %s" % (len(early), kinds), len(early) == 28 and kinds["A"] == 4)
show("still to come: %d, proven among them: %s" % (len(coming), [r["star"] for r in coming if r["class"] == "A"]), len(coming) == 13 and [r["star"] for r in coming if r["class"] == "A"] == ["TZ Arietis"])
beside = [r["star"] for r in coming if r["class"] == "B1" or "outside every circle" in r["record"]]
show("coming days where the star stood outside the beam: %s" % beside, len(beside) == 3)

print("\n2. The missed test: the second program's own star lists")
out = [r for r in passes if abs(float(r["second_minus_first_days"])) > float(r["error_days"])]
by = sorted(abs(float(r["second_minus_first_days"])) - float(r["error_days"]) for r in out)
show("days outside our error after the repair: %d of %d, by %s days" % (len(out), len(passes), ", ".join("%.1f" % x for x in by)), len(out) == 7 and sum(x < 1 for x in by) == 6)

print("\n3. TZ Arietis, sent on 7 February 2004 at 10:48 UTC")
tz = stars["76868614540049408"]
sent = utc("2004-02-07 10:48")
y = year_of(sent)
for name, plx, want in (("Gaia's fourth list, with its tentative correction", None, "2033-04-05"), ("the fourth list without it (223.623)", 223.623, "2033-04-08"), ("Gaia's third list (223.772)", 223.772, "2033-04-01")):
    st = Star(tz, plx)
    t, back = st.answer(y)
    d = when(sent, y, back)
    show("%s: there on %s, answer on %s" % (name, when(sent, y, t).date(), d.date()), str(d.date()) == want)
st = Star(tz)
msg = utc("2009-11-08 00:00")
ym = year_of(msg)
d = when(msg, ym, st.answer(ym)[1])
show("RuBisCo Stars, sent 7 or 8 November 2009: answer about %s" % d.date(), "2039-01-03" <= str(d.date()) <= "2039-01-06")

print("\n4. Minutes: the dish was sending and the star stood in the beam, wherever the craft was on its orbit")
SENDING = [  # pass, star, radius of the beam, farthest place of the craft (km from the middle of Mars), sending from, to, minutes on the page
    ("2004-02-07 TZ Arietis", "76868614540049408", 2.3, 4000, "2004-02-07 09:47:09", "2004-02-07 11:10:03", 76),
    ("1972-02-13 TZ Arietis", "76868614540049408", 10.3, 20500, "1972-02-13 12:23", "1972-02-13 20:15", 217),
    ("1972-01-15 HD 4628", "2552925644460225152", 10.3, 20500, "1972-01-15 07:48", "1972-01-15 12:45", 297),
    ("1972-01-15 van Maanen's star", "2552928187080872832", 10.3, 20500, "1972-01-15 21:51", "1972-01-16 05:26", 171)]
mars = {}
for r in table("mars-places.csv"):
    mars.setdefault(r["pass_id"], []).append((utc(r["utc"]), vector(float(r["ahead_ra_deg"]), float(r["ahead_dec_deg"])), vector(float(r["seen_ra_deg"]), float(r["seen_dec_deg"])), float(r["distance_au"])))
for pid, name, beam, far, a, z, want in SENDING:
    rows, st, t, z = mars[pid], Star(stars[name]), utc(a), utc(z)
    minutes, near = 0, (99, None)
    m = rows[0][0]
    while m <= rows[-1][0]:
        i = min(int((m - rows[0][0]).total_seconds() // 300), len(rows) - 2)
        f = (m - rows[i][0]).total_seconds() / 300
        ahead, seen = ([p + f * (q - p) for p, q in zip(rows[i][k], rows[i + 1][k])] for k in (1, 2))
        _, q, _ = st.meet(year_of(m))
        r1, r2 = apart(ahead, q), apart(seen, q)
        near = min(near, (r1, m))
        limit = beam - math.degrees(far / (rows[i][3] * 149597870.7)) * 60
        minutes += r1 < limit and r2 < limit and t <= m <= z
        m += timedelta(minutes=1)
    show("%s: %d minutes; nearest %.2f arcminutes at %s" % (pid, minutes, near[0], near[1].strftime("%H:%M")), abs(minutes - want) <= 1)

print("\n5. How loud? A twin of the 100 m telescope at Green Bank, 5 minutes")


def loud(kilowatt, gain_db, off, width, ly, noise_jy=10.0, seconds=300.0, hz=2.7):
    watt = kilowatt * 1e3 * 10 ** (gain_db / 10) * math.exp(-4 * math.log(2) * (off / width) ** 2)
    flux = watt / (4 * math.pi * (ly * 9.4607e15) ** 2) * 1e26           # jansky times hertz
    return flux / (hz * noise_jy / math.sqrt(2 * hz * seconds))          # two polarizations


v = loud(10.0 / 2, 66.9, 1.14, 4.66, 14.58)                              # 10 kW, half of it in the measuring tone; gain 67.1 dB less 0.25 lost on the way
reach = 14.58 * math.sqrt(v / 10)
show("2004: %.0f times the noise; ten times out to %.0f light-years" % (v, reach), round(v) == 13 and round(reach) == 17)
v34 = loud(10.0 / 2, 66.9, 1.14, 4.66, 14.58, noise_jy=2 * 1380.65 * 21 / (0.70 * math.pi * 17 ** 2))
hours = 300 * (10 / v34) ** 2 / 3600
show("a 34 m dish (noise 21 kelvin, 70 in 100 of its area) needs %.1f hours for ten times the noise" % hours, 3.5 < hours < 4.6)
w = loud(0.010 / 2, 66.9, 1.14, 4.66, 14.58)
show("with 10 watts instead of 10 kilowatts: %.2f times the noise" % w, w < 0.1)
far = [ly * math.sqrt(loud(10.0, 51.8, off, 21.6, ly) / 10) for off, ly in ((8.86, 14.58), (4.31, 24.22), (2.81, 14.05))]
show("1972: ten times the noise out to %s light-years" % ", ".join("%.1f" % x for x in far), all(3 < x < 5 for x in far))

print("\n6. The spring of 2033: how far does the star stand from the Sun?")


def sun(t):                      # low-precision place of the Sun, good to 0.02 degrees
    n = (t - datetime(2000, 1, 1, 12)).total_seconds() / 86400
    g = math.radians(357.528 + 0.9856003 * n)
    lam = math.radians(280.460 + 0.9856474 * n + 1.915 * math.sin(g) + 0.020 * math.sin(2 * g) - 0.01397 * n / YEAR)   # back to the equinox of 2000
    eps = math.radians(23.4393)
    return (math.cos(lam), math.cos(eps) * math.sin(lam), math.sin(eps) * math.sin(lam))


for d, want in (("2033-03-24 12:00", 29), ("2033-04-05 12:00", 17), ("2033-04-17 12:00", 6)):
    a = apart(sun(utc(d)), vector(float(tz["ra"]), float(tz["dec"]))) / 60
    show("%s: %.0f degrees" % (d[:10], a), abs(a - want) < 1)

print("\n7. The days that are over")
p = table("pictures-on-past-days.csv")
used = [r for r in p if not r["archive"].startswith("not used")]
hits = [r for r in used if not r["archive"].startswith("none")]
show("windows shorter than three weeks with a picture: %d" % sum(float(r["window_days"]) < 21 for r in hits), not any(float(r["window_days"]) < 21 for r in hits))
show("pictures in the wider windows: %d" % len(hits), len(hits) == 5)

print("\n%s" % ("All numbers agree." if not bad else "%d lines differ." % bad))
sys.exit(1 if bad else 0)
