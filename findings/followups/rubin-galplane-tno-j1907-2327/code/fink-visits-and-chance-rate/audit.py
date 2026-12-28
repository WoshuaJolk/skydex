#!/usr/bin/env python3
"""Recompute the chance-alignment and i-band recovery numbers in this follow-up
from the two attached tables. Standard library only; takes a few seconds."""
import csv, math, pathlib, random

HERE = pathlib.Path(__file__).resolve().parent
RA1, DEC1 = 286.9370991568, -23.4452463694          # the claim's first detection
COS = math.cos(math.radians(DEC1))
CLAIM = {"170644227613001990", "170661895669285725", "170666258647745126"}
VISITS = 2026070800171, 2026071200736, 2026071300475   # 9, 13 and 14 July, r band
SEEDS = 13437                                       # from the parent entry
R = 1800.0                                          # cone radius, arcsec (parent entry)
EDGE = (286.99 - RA1) * COS * 3600                  # no r alert of any kind lies east of this
RING = math.pi * (405 ** 2 - 61 ** 2) / 6           # parent's motion cuts: 61-405 arcsec, 60 deg sector
N_TRIALS = 3000


def read(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def night(rows, visit, faintest=99.0, drop_claim=False):
    return [((float(x["ra_deg"]) - RA1) * COS * 3600, (float(x["dec_deg"]) - DEC1) * 3600)
            for x in rows if int(x["visit"]) == visit and float(x["mag"]) <= faintest
            and not (drop_claim and x["dia_source_id"] in CLAIM)]


def main():
    rows = read("clean_detections.csv")
    t1, t2, t3 = (next(float(x["mjd_tai"]) for x in rows if int(x["visit"]) == v) for v in VISITS)
    frac, span = (t2 - t1) / (t3 - t1), t3 - t1
    h = EDGE / R
    covered = math.pi * R ** 2 - R ** 2 * (math.acos(h) - h * math.sqrt(1 - h * h))
    print(f"share of the 1800 arcsec cone west of the edge of the alerts: {covered / (math.pi * R ** 2):.2f}")

    def middle(a, c):
        """Expected 13 July positions of 9-14 July pairs moving west at 25-140 arcsec/day."""
        return [(p[0] + (q[0] - p[0]) * frac, p[1] + (q[1] - p[1]) * frac) for p in a for q in c
                if q[0] < p[0] and 25 < math.hypot(q[0] - p[0], q[1] - p[1]) / span < 140]

    a, b, c = (night(rows, v) for v in VISITS)
    off = sorted(math.hypot(x - u, y - w) for x, y in b for u, w in middle(a, c))
    print("clean one-time r detections:", len(a), len(b), len(c))
    print(f"triplets within 3 arcsec of a straight line: {sum(d < 3 for d in off)} (offset {off[0]:.2f} arcsec)")
    for drop in (False, True):
        a, b, c = (night(rows, v, drop_claim=drop) for v in VISITS)
        mid, rng, hits, west = middle(a, c), random.Random(1), 0, 3500.0
        for _ in range(N_TRIALS):
            sx, sy = rng.uniform(0, EDGE + west), rng.uniform(0, 6480)
            moved = [((x + sx + west) % (EDGE + west) - west, (y + sy + 3240) % 6480 - 3240) for x, y in b]
            hits += sum(math.hypot(x - u, y - w) < 10 for x, y in moved for u, w in mid)
        print(f"  chance triplets per trial, 13 July shifted within the covered side, claim "
              f"{'removed' if drop else 'kept'}: {hits / N_TRIALS * 0.09:.1e} (counted at 10, scaled to 3 arcsec)")

    print("expected false links over 13,437 seeds, parent's motion cuts, covered area only:")
    tols = 0.15, 0.5, 3.0

    def rate(n2, n3):
        return "  ".join(f"{SEEDS * n2 / covered * RING * n3 / covered * math.pi * t * t:.1e}" for t in tols)
    print("  counts on 13, 14 July          at", *tols, "arcsec")
    print("  parent, strict       (4, 7) ", rate(4, 7))
    print("  parent, r <= 22      (6, 7) ", rate(6, 7))
    for lab, faint in (("mine, r <= 22", 22.0), ("mine, all", 99.0)):
        for drop in (True, False):
            a, b, c = (night(rows, v, faint, drop) for v in VISITS)
            n = [sum(math.hypot(*p) < R for p in q) for q in (b, c)]
            k = 0
            for p in a:
                for q in b:
                    dx, dy = q[0] - p[0], q[1] - p[1]
                    turn = abs((math.degrees(math.atan2(dy, dx)) - 187.4 + 180) % 360 - 180)
                    k += 61 < math.hypot(dx, dy) < 405 and turn < 30
            print(f"  {lab}, claim {'removed' if drop else 'kept'} ({n[0]}, {n[1]}) ", rate(*n),
                  f"  [actual pairs: {k} from {len(a)} seeds]")

    ast = [x for x in read("known_asteroids_14jul.csv") if x["seen_r"] == "1" and x["i_edge_arcsec"]]
    print("known asteroids seen in r on 14 July and seen again in i, 38 minutes later:")
    for lab, edge, lo, hi in (("on a detector", 3, 0, 99), ("more than 60 arcsec inside a detector", 60, 0, 99),
                              ("the same, r 21-22.5", 60, 21, 22.5)):
        s = [x for x in ast if float(x["i_edge_arcsec"]) > edge and lo < float(x["r_mag"]) < hi]
        print(f"  {lab}: {sum(x['seen_i'] == '1' for x in s)} of {len(s)}")


if __name__ == "__main__":
    main()
