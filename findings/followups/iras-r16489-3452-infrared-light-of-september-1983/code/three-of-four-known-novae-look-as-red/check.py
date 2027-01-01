"""How much brighter in red than an ordinary star? Counts the page's numbers again from lines.csv. Plain Python 3, no packages, no network.
It starts from the straight lines through the ordinary stars of each photograph; it doesn't measure the photographs again.
  measured - V = zero + color x (B-V)   for ordinary stars, on a red and on a blue photograph of the same days
A nova has B-V = its dust + 0.1. Its blue (or published yellow) brightness gives V, V gives the red an ordinary star would have. Extra light = that minus the measured red."""
import csv, math, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lines.csv")))); BAD = []
def say(ok, text): print(("  as on the page   " if ok else "  DIFFERENT        ") + text); BAD.extend([] if ok else [text])
def good(r, c): return int(r[c + "_stars"]) >= 8 and float(r[c + "_scatter"]) <= .35 and int(r[c + "_near"]) >= 5 and abs(float(r[c + "_off"])) <= .2
def extra(r, dust, V=None):
    n = lambda k: float(r[k]); c = dust + .1; V = V if V is not None else n("blue") - n("blue_zero") - n("blue_color") * c
    return V + n("red_zero") + n("red_color") * c - n("red")
best = {}
print("Known novae")
for r in R:
    if r["star"].startswith("the light") or r["use"] == "practice": continue
    same = r["blue"] and good(r, "blue"); V = float(r["published_yellow"]) if r["published_yellow"] and not same else None        # rule: the blue photograph if it meets its marks, else the published brightness
    x = extra(r, float(r["dust"]), V); counts = good(r, "red") and bool(same or V is not None); err = math.hypot(float(r["red_scatter"]), float(r["blue_scatter"]) if V is None else .15)
    say(counts == (r["counts"] == "yes") and abs(x - float(r["extra_as_printed"])) < .016, "%-9s day %2s  %5.2f +- %.1f  %s" % (r["star"], r["day"], x, err, "counts" if counts else "missed a mark"))
    if counts: best.setdefault(r["star"], []).append(x)
top = max(max(v) for v in best.values()); n = sum(map(len, best.values())); say(n == 5 and len(best) == 4, "%d photographs of %d novae count (5 of 4 needed)" % (n, len(best)))
say(sum(min(v) > .95 and max(v) < 1.45 for v in best.values()) == 3, "three of them lie between 1.0 and 1.4")
print("The star-like light of 4 August 1983"); L = next(r for r in R if r["star"].startswith("the light")); say(good(L, "red") and good(L, "blue"), "both photographs meet the marks")
for d, page, what in ((.76, 1.3, "all the dust of the map"), (.61, 1.55, "map 0.15 too high"), (.91, 1.06, "map 0.15 too low"), (.38, 1.9, "half of it"), (0, 2.55, "no dust"), (1.5, .1, "dust of the star cluster 98 arcseconds away")):
    say(abs(extra(L, d) - page) < .051, "dust %.2f  %5.2f  %s" % (d, extra(L, d), what))
say(abs(math.hypot(float(L["red_scatter"]), float(L["blue_scatter"])) - .3) < .01, "error of one value: 0.3"); a, b = extra(L, 0), extra(L, 1) - extra(L, 0); cross = lambda v: (v - a) / b
say(abs(cross(top) / .76 - .9) < .05, "its value passes the largest known nova (%.2f) when less than %.2f of dust lies in front: nine tenths of the map's" % (top, cross(top)))
say(abs(cross(top + .5) / .76 - .5) < .05, "and by 0.5 when less than %.2f does: about half" % cross(top + .5))
print("everything as on the page" if not BAD else "%d differences" % len(BAD))
