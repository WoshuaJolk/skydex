"""Counts the stars from the public lists themselves and writes listed-in-1983.csv and other-stars.csv.

    python3 recount.py LISTS OUT        (needs numpy and scipy, about 20 seconds)

LISTS is a folder with these files; the README says where they come from:
akari9.tsv, akari18all.tsv, iras_psc.tsv, iras_fsc.tsv, pscr.csv, fscr.csv, sss.csv, msx6_gp.tsv, msx6_main.tsv, msx6_s.tsv, msx6_lr.tsv,
irsa_allwise_bright.csv, irsa_allsky_bright.csv, and after-step-3.csv, the search's own list of places that went on to WISE.
It is a second program, written apart from the one that made the search. It repeats the comparison of the lists, not the fits in the maps."""
import csv
import math
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

LISTS, OUT = Path(sys.argv[1]), Path(sys.argv[2])


def number(text):
    try:
        return float(text)
    except ValueError:
        return math.nan


def flag(text):
    return int(text) if text.strip() else 0


def rows(name, first=0):
    with open(LISTS / name) as f:
        for line in f:
            c = line.rstrip("\n").split("\t")
            if line[0] != "#" and len(c) > first and not math.isnan(number(c[first])):
                yield c


def table(name):
    with open(LISTS / name, newline="") as f:
        return list(csv.DictReader(f))


def arrow(ra, dec):
    ra, dec = np.radians(ra), np.radians(dec)
    return np.c_[np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)]


def width(arcsec):
    return 2 * math.sin(math.radians(arcsec / 3600) / 2)


def galactic(ra, dec):
    turn = np.array([[-0.0548755604, -0.8734370902, -0.4838350155], [0.4941094279, -0.4448296300, 0.7469822445], [-0.8676661490, -0.1980763734, 0.4559837762]])
    g = arrow(ra, dec) @ turn.T
    return np.degrees(np.arctan2(g[:, 1], g[:, 0])) % 360, np.degrees(np.arcsin(g[:, 2]))


def brightest(places, sources, arcsec):
    """the brightest source within a circle, or nothing"""
    tree = cKDTree(arrow(sources[:, 0], sources[:, 1]))
    return np.array([sources[k, 2].max() if k else math.nan for k in tree.query_ball_point(places, width(arcsec))])


# the stars of 2006 and 2007
nine = [c for c in rows("akari9.tsv", 1) if number(c[3]) >= 3]
single = [(int(c[0]), number(c[1]), number(c[2]), number(c[3]), number(c[6])) for c in nine if not flag(c[8]) and not flag(c[9])]
rest = [c for c in rows("akari18all.tsv", 1) if math.isnan(number(c[3])) and number(c[6]) > 0]
only18 = [(int(c[0]), number(c[1]), number(c[2]), math.nan, number(c[6])) for c in rest if not flag(c[10]) and not flag(c[11])]
print("AKARI, 3 janskys or more at 9 micrometers:", len(nine), "| single points:", len(single), "| without a value there:", len(rest), "| single points:", len(only18))

# IRAS 1983: five lists, only what was measured
iras = [(number(c[1]), number(c[2]), number(c[6]), 0) for c in rows("iras_psc.tsv", 1) if flag(c[8]) > 1]
iras += [(number(c[1]), number(c[2]), number(c[3]), 1) for c in rows("iras_fsc.tsv", 1) if flag(c[4]) > 1]
iras += [(float(r["ra"]), float(r["dec"]), number(r["fnu_12"]), 2) for r in table("pscr.csv") if r["fqual_12"].strip() not in ("", "1") or r["cc_12"].strip()]
iras += [(float(r["ra"]), float(r["dec"]), number(r["fnu_12"]), 3) for r in table("fscr.csv") if r["fqual_12"].strip() not in ("", "1") or number(r["snr_12"]) >= 3]
iras += [(float(r["ra"]), float(r["dec"]), number(r["fnu_12"]), 4) for r in table("sss.csv") if number(r["fnu_12"]) > 0]
iras = np.array([r for r in iras if r[2] == r[2]])
msx = np.array([(number(c[0]), number(c[1]), number(c[2])) for t in ("gp", "main", "s", "lr") for c in rows("msx6_%s.tsv" % t) if number(c[2]) == number(c[2])])
wise = np.array([(float(r["ra"]), float(r["dec"]), 31.7 * 10 ** (-0.4 * float(r["w3mpro"]))) for t in ("allwise", "allsky") for r in table("irsa_%s_bright.csv" % t)])

T = np.array(single + only18)
P = arrow(T[:, 1], T[:, 2])
lon, lat = galactic(T[:, 1], T[:, 2])
w12 = brightest(P, wise, 5)
today = np.where(np.isfinite(T[:, 3]), T[:, 3], w12)
use = np.isfinite(T[:, 3]) | (w12 >= 3)
T, P, lon, lat, w12, today = T[use], P[use], lon[use], lat[use], w12[use], today[use]
i30, i60, i120, m15 = brightest(P, iras, 30), brightest(P, iras, 60), brightest(P, iras, 120), brightest(P, msx, 15)

# comparison stars for the last step: IRAS stars of 1 jansky or more, 4 to 60 arcminutes away, no two within 72 arcseconds
bright = iras[(iras[:, 2] >= 1) & (iras[:, 3] < 4)]
B = arrow(bright[:, 0], bright[:, 1])
near = cKDTree(B).query_ball_point(P, width(3600))
two = np.zeros(len(T), int)
for n, k in enumerate(near):
    k = np.array(k, int)
    d = np.linalg.norm(B[k] - P[n], axis=1)
    k = k[d >= width(240)]
    two[n] = len(k) > 1 and np.linalg.norm(B[k] - B[k[0]], axis=1).max() >= width(72)
opened = ~((lon >= 60) & (lon < 150))

went_on = {int(r["id"]): r for r in table("after-step-3.csv")}
text = lambda v, form="%.4g": "" if math.isnan(v) else form % v
has9 = np.isfinite(T[:, 3])
in83 = has9 & (i30 >= today / 5)
with open(OUT / "listed-in-1983.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["today", "in_1983", "latitude", "opened", "two_beside"])
    for n in np.where(in83)[0]:
        w.writerow([text(today[n]), text(i30[n]), "%.2f" % abs(lat[n]), int(opened[n]), two[n]])
with open(OUT / "other-stars.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow("akari_id ra dec longitude latitude akari9 akari18 wise12 iras30 iras60 iras120 msx15 opened two_beside asked_2010 kept_2010".split())
    for n in np.where(~in83)[0]:
        r = went_on.get(int(T[n, 0]))
        w.writerow([int(T[n, 0]), "%.4f" % T[n, 1], "%.4f" % T[n, 2], "%.2f" % lon[n], "%.2f" % lat[n]] + [text(v) for v in (T[n, 3], T[n, 4], w12[n], i30[n], i60[n], i120[n], m15[n])]
                   + [int(opened[n]), two[n], int(r is not None), int(r is not None and r["passes"] == "1")])
print("written:", in83.sum(), "and", (~in83).sum())
