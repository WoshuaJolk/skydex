"""Moon ages for the twelve De la Rue pictures, and how much of the Moon was lit on other listed dates.
Python 3, no packages, no network. Moon and Sun from the main terms of Meeus, Astronomical Algorithms."""
import csv, os, re, datetime as dt
from math import sin, cos, radians as r
def jd(t): return t.toordinal() + 1721424.5 + (t.hour + t.minute / 60) / 24
def elong(j):
    T = (j - 2451545) / 36525
    D, M, N, F = 297.8501921 + 445267.1114034 * T, 357.5291092 + 35999.0502909 * T, 134.9633964 + 477198.8675055 * T, 93.272095 + 483202.0175233 * T
    a = sum(c * sin(r(x)) for c, x in ((6.288774, N), (1.274027, 2*D-N), (.658314, 2*D), (.213618, 2*N), (-.185116, M), (-.114332, 2*F), (.058793, 2*D-2*N), (.057066, 2*D-M-N), (.053322, 2*D+N), (.045758, 2*D-M), (-.040923, M-N), (-.03472, D), (-.030383, M+N)))
    return (D + a - 1.9146 * sin(r(M)) - .02 * sin(r(2 * M))) % 360
def age(t):
    j = k = jd(t)
    while not (elong(k - .02) > 300 and elong(k) < 60): k -= .02
    return j - k + elong(k) / 12.19
def lit(t): return 50 * (1 - cos(r(elong(jd(t)))))
def cards():
    here = os.path.dirname(os.path.abspath(__file__)); out = []
    for c in csv.DictReader(open(os.path.join(here, "cards.csv"), encoding="utf8")):
        h, m = map(int, re.findall(r"\d+", c["printed_hour"]))
        right = dt.datetime.fromisoformat(c["printed_date"]) + dt.timedelta(hours=12 + h, minutes=m)  # hours counted from noon
        listed = dt.datetime.fromisoformat(c["museum_listing"]); p = float(c["printed_age_days"])
        out.append((c["card"], c["side"], listed, right, p, age(listed) - p, age(right) - p))
    return out
if __name__ == "__main__":
    print("card  museum listing     hours from noon    printed age  listing minus card  noon reading minus card")
    for c in cards(): print("%-4s %-5s %s  %s  %5.1f  %+5.1f  %+5.1f%s" % (*c[:2], *(x.strftime("%Y-%m-%d %H:%M") for x in c[2:4]), *c[4:], "   <- differs" if c[2] != c[3] else ""))
    for n, t in (("Draper, 11 July 1873, 1.30 a.m. New York", dt.datetime(1873, 7, 11, 6, 26)), ("  17 July 1873, same hour", dt.datetime(1873, 7, 17, 6, 26)), ("Whipple, 14 March 1851, 9 p.m. Boston", dt.datetime(1851, 3, 15, 1, 44)), ("  9 April 1851, same hour", dt.datetime(1851, 4, 10, 1, 44))):
        print("%-44s %3.0f%% lit" % (n, lit(t)))
