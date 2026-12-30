"""Offline arithmetic check of M33 group totals. Python 3.11+ standard library."""
import csv
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def require(ok, message):
    if not ok:
        raise ValueError(message)

def load():
    with (ROOT / "retention.csv").open(encoding="ascii", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require([r["w1_rank"] for r in rows] == ["high", "low"], "Expected two rank groups")
    values = []
    for row in rows:
        n = int(row["visits_per_arm"])
        require(n == 4 * int(row["pairs"]) == 292, "Two ranks in each of two scans per tail")
        for column in ("variable_retained", "unflagged_retained"):
            count = int(row[column])
            require(0 <= count <= n, "Impossible retention count")
            values.append(count)
    meta = json.loads((ROOT / "reported.json").read_text(encoding="utf8"))
    return n, *values, meta

def main():
    n, vh, uh, vl, ul, meta = load()
    for rank, v, u in (("High", vh, uh), ("Low", vl, ul)):
        print(f"{rank} W1 rank: V {v}/{n} ({100*v/n:.1f}%), U {u}/{n} ({100*u/n:.1f}%)")
    net = (vh - vl) - (uh - ul)
    require(net == (vh - uh) - (vl - ul), "Contrasts disagree")
    require((vh - uh, vl - ul, net) == (90, 3, 87), "Frozen contrasts changed")
    delta = Fraction(net, n)
    require(delta == Fraction(87, 292), "Unexpected net retention")
    print(f"High minus low: V {vh-vl}/{n}, U {uh-ul}/{n}")
    print(f"Interaction: {delta} = {float(delta*100):+.1f} percentage points")
    print("Below: reported endpoints converted to percentage points only.")
    ci = meta["interval"]
    require(ci["lower_fraction"] < ci["upper_fraction"], "Invalid interval")
    print("Reported 95% cell interval", *(f"{100*ci[k+'_fraction']:+.1f}" for k in ("lower","upper")))
    for key, (a,b) in meta["reported_net_visits"].items():
        require(-2*n <= a <= b <= 2*n, "Invalid sensitivity endpoints")
        print(f"{key}: {100*a/n:+.1f} to {100*b/n:+.1f}")
    small = meta["smaller_match"]
    print("Reported smaller-match minimum", small["minimum_net_visits"], "/", 4*small["pairs"])
    print("No photometry, matching, resampling, or optimization performed.")

if __name__ == "__main__":
    main()
