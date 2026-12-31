"""The acceptance rule of amendment A2, in one place. usage: accept.py <free.json from freedist.py> [<plant.json> <asteroid plant.json> ...]"""
import json
import sys


def tier(n, nep, chi2dof, free_lo):
    if n < 6 or nep < 3 or chi2dof >= 4.5 or free_lo < 8:
        return "rejected"
    return "accepted" if n >= 8 or nep >= 4 else "provisional"


if __name__ == "__main__":
    from collections import Counter
    r = json.load(open(sys.argv[1]))
    print("chains", Counter(tier(q["n"], len(q["epochs"]), q["chi2"] / q["dof"], q["free"]["lo"]) for q in r if len(q["epochs"]) >= 3))
    if len(sys.argv) > 2:
        p = json.load(open(sys.argv[2])); cov = [sum(c >= 2 for c in e) for e in p["cover"]]
        for lo, hi in ((24, 25), (25, 26), (26, 26.5), (26.5, 27)):
            z = [i for i, m in enumerate(p["mag"]) if lo <= m < hi and cov[i] >= 4]
            print(f"planted distant AB {lo}-{hi}, 4+ epochs covered: {sum(p['rec'][i] >= 6 and (p['rec'][i] >= 8 or p['nep'][i] >= 4) and p['chi2dof'][i] < 4.5 for i in z)} of {len(z)} pass (distance range not applied here)")
        for f in sys.argv[3:]:
            q = [a for a in json.load(open(f)) if a["n"] >= 6 and a["nep"] >= 3]
            print("planted asteroids", f.replace("\\", "/").split("/")[-1], dict(Counter(tier(a["n"], a["nep"], a["chi2dof"], a["free"]["lo"]) for a in q)))
