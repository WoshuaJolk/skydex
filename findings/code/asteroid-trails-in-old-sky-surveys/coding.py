"""The packed table of sightings. Each photograph is a line: its plate_id (plates.csv), a space, then 12 characters per asteroid:
4 the asteroid's number (from 10,000,000 on: an asteroid without a number, see unnumbered.csv), 3 + 3 the place of the brightest object of its trail, in tenths of an arcsec east and north of the centre of the photograph
(ra, dec in plates.csv) in the tangent plane, 1 how many objects the archive makes of the trail (1 to 9: that many, 9 also for more; W: one, the whole trail; a to i and w: the same, and the Minor Planet Center has
a position by others from this photograph), 1 the year of the asteroid's first known observation, from 0 for 1948 to ~ for 2026, if the photograph is older than that, else -.
python3 coding.py > sightings.csv     writes them all as an ordinary table"""
import csv, glob, math, os, sys
D = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_~"; I = {c: i for i, c in enumerate(D)}; HERE = os.path.dirname(os.path.abspath(__file__)); AS = 206264.806; OTHERS = dict(zip("abcdefghiw", "123456789W"))


def number(s): return sum(I[c] * 64 ** k for k, c in enumerate(reversed(s)))
def text(n, k): return "".join(D[n >> 6 * i & 63] for i in reversed(range(k)))
def pack(asteroid, x, y, objects, measured, year): return text(asteroid, 4) + text(int(round(x * 10)) + 131072, 3) + text(int(round(y * 10)) + 131072, 3) + ("abcdefghiw"["123456789W".index(objects)] if measured else objects) + (chr(year - 1900) if year else "-")


def tangent(ra, de, ra0, de0):
    """offset from (ra0, de0) in the tangent plane, arcsec east and north"""
    import numpy as np
    a, d, a0, d0 = map(np.radians, (ra, de, ra0, de0)); c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0); return np.cos(d) * np.sin(a - a0) / c * AS, (np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a - a0)) / c * AS


def unpack(s, ra0, de0):
    """12 characters: asteroid, right ascension and declination (J2000, degrees), objects, year of the first known observation if the photograph is older (else None), measured before by others?"""
    x, y = ((number(s[k:k + 3]) - 131072) / 10 / AS for k in (4, 7)); a, d = math.radians(ra0), math.radians(de0); c = math.cos(d) - y * math.sin(d); return number(s[:4]), (math.degrees(math.atan2(x, c)) + ra0) % 360, math.degrees(math.atan2(math.sin(d) + y * math.cos(d), math.hypot(x, c))), OTHERS.get(s[10], s[10]), ord(s[11]) + 1900 if s[11] != "-" else None, s[10] in OTHERS


def everything(folder=HERE):
    """all sightings: (row of plates.csv, asteroid, right ascension, declination, objects, year of the first known observation if the photograph is older, measured before by others?)"""
    P = {r["plate_id"]: r for r in csv.DictReader(open(os.path.join(folder, "plates.csv")))}
    for f in sorted(glob.glob(os.path.join(folder, "sightings_*.txt")), key=lambda n: (len(n), n)):
        for l in open(f): i, s = l.split(); r = P[i]; yield from ((r, *unpack(s[k:k + 12], float(r["ra"]), float(r["dec"]))) for k in range(0, len(s), 12))


if __name__ == "__main__":
    w = csv.writer(sys.stdout, lineterminator="\n"); w.writerow("asteroid plate_id survey plate middle_MJD ra dec objects first_known_later_in measured_by_others".split())
    for r, n, a, d, c, e, m in everything(): w.writerow((n, r["plate_id"], r["survey"], r["plate"], r["middle_MJD"], "%.5f" % a, "%.5f" % d, "whole trail" if c == "W" else c, e or "", "yes" if m else ""))
