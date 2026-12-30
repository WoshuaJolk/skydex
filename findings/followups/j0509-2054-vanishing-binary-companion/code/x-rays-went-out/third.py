"""Star, quasar or a third source that nobody listed? Starting shares from other ROSAT sources with two such rivals (rivals.csv), whose true place eROSITA shows.
Added after the look. Plain Python, a second:   python3 third.py"""
import contextlib, io, math
with contextlib.redirect_stdout(io.StringIO()):
    import check as c

rows = c.table("rivals.csv"); placed = [r for r in rows if r["arcsec_erosita_to_rosat"]]; faded = sum(float(r["erosita_second_list_counts_per_s_within_60_arcsec"]) < .033 for r in rows)
first = [r for r in placed if float(r["arcsec_erosita_to_best_rival"]) < 8]; rest = [r for r in placed if r not in first]
other = [r for r in rest if float(r["arcsec_erosita_to_nearest_other_rival"]) < 8]; third = [r for r in rest if r not in other]
print("%d ROSAT sources with two rivals like ours; %d placed by eROSITA: %d the better rival, %d another listed one, %d neither" % (len(rows), len(placed), len(first), len(other), len(third)))
print("below 0.033 counts/s in the second list: %d of %d" % (faded, len(rows)))
start = {"star": len(other) / len(placed), "quasar": len(first) / len(placed), "third": len(third) / len(placed)}; print("starting shares:", {k: round(v, 2) for k, v in start.items()})


def anywhere(shape, **k):
    "a third source: as far from ROSAT's place as those of the table, in any direction"
    s = n = 0
    for r in third:
        d = float(r["arcsec_erosita_to_rosat"]) / 3600
        for i in range(36):
            a = math.radians(10 * i); s += c.likelihood((c.ROSAT[0] + d * math.cos(a) / math.cos(math.radians(c.ROSAT[1])), c.ROSAT[1] + d * math.sin(a)), shape, **k); n += 1
    return s / n


for text, shape, k in (("blur fixed before the look", [(1, c.BLUR)], {}), ("the same, one photon is background", [(1, c.BLUR)], {"exactly_one": True}),
                       ("blur as measured (spread.py)", [(.7, 3), (.3, 15)], {}), ("the same, one photon is background", [(.7, 3), (.3, 15)], {"exactly_one": True})):
    l = {"star": c.likelihood(c.STAR, shape, **k), "quasar": c.likelihood(c.QUASAR, shape, **k), "third": anywhere(shape, **k)}
    p = {q: start[q] * l[q] for q in l}; t = sum(p.values()); print("\n%s: star against a third source %.0f to 1" % (text, l["star"] / l["third"]))
    print("  after the photons: star %.2f, quasar %.2f, third %.2f" % tuple(p[q] / t for q in ("star", "quasar", "third")))
    for often in (1, .5, .25):
        z = {q: p[q] * (often if q == "star" else faded / len(rows)) for q in p}; print("  and the fading, if such a star loses its X-rays in %3.0f of 100 cases: star %.2f" % (100 * often, z["star"] / sum(z.values())))
