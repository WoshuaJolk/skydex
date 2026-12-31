"""Step 8 (check 5). Do the wrong labels come in batches with a shared cause? Run final.py first.

Groups the flagged plates of one camera that are at most 30 days apart (at least 10 plates) and counts, for the
same camera and dates, what else is there. Columns of derived/batches.csv:
  flagged                     claim A: filed blue, stars say yellow or red. Claim C: filed yellow or red, stars say blue
  confirmed, provisional, disputed      how many of those are which
  filed_yellow_or_red_and_so  plates filed yellow or red whose stars agree. 0 means that no decidable one was filed right
  no_class_and_not_blue       claim A only: plates without a class whose stars say yellow or red
  same_label_but_unclear      plates with the flagged plates' label whose stars settle nothing
Claim C was added after the freeze; the grouping rule is the same. Plates from before 1910 are left out of claim C.
Also writes derived/by_year.csv.
"""
import csv, gzip
from collections import Counter, defaultdict
from datetime import date
from plates import *
from rules import *

GAP, SMALLEST = 30, 10


def main():
    rows = [r for r in csv.DictReader(gzip.open(DERIVED / "plates.csv.gz", "rt", encoding="utf-8")) if r["date"]]; cam = defaultdict(list)
    status = {r["plate"]: r["status"] for f in ("corrections.csv", "disputed.csv") for r in csv.DictReader(open(DERIVED / f, encoding="utf-8"))}
    for r in rows: cam[r["camera"]].append(r)
    out = []
    for c, v in cam.items():
        v.sort(key=lambda r: (r["date"], int(r["number"])))
        for claim_ in "AC":
            groups = []; label = ("blue",) if claim_ == "A" else ("yellow", "red")
            for r in (r for r in v if r["claim"] == claim_ and r["plate"] in status):
                if groups and (date.fromisoformat(r["date"]) - date.fromisoformat(groups[-1][-1]["date"])).days <= GAP: groups[-1].append(r)
                else: groups.append([r])
            for g in groups:
                if len(g) < SMALLEST: continue
                a, b = g[0]["date"], g[-1]["date"]; inside = [r for r in v if a <= r["date"] <= b]; s = Counter(status[r["plate"]] for r in g)
                out.append(dict(claim=claim_, camera=c, first_date=a, last_date=b, first_plate=g[0]["plate"], last_plate=g[-1]["plate"], flagged=len(g), confirmed=s["confirmed"], provisional=s["provisional"], disputed=s["disputed"],
                                filed_yellow_or_red_and_so=sum(r["filed"] in ("yellow", "red") and r["measured"] == "not blue" for r in inside),
                                no_class_and_not_blue=sum(r["claim"] == "B" for r in inside) if claim_ == "A" else "",
                                same_label_but_unclear=sum(r["filed"] in label and r["measured"] == "unclear" for r in inside)))
    out.sort(key=lambda r: (r["claim"], -r["flagged"]))
    with open(DERIVED / "batches.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(out[0]), lineterminator="\n"); w.writeheader(); w.writerows(out)
    for c in "AC":
        mine = [r for r in out if r["claim"] == c]; whole = [r for r in mine if r["filed_yellow_or_red_and_so"] == 0]
        print(f"claim {c}: {len(mine)} batches hold {sum(r['flagged'] for r in mine)} of {sum(r['claim'] == c and r['plate'] in status for r in rows)} plates; in {len(whole)} of them ({sum(r['flagged'] for r in whole)} plates) no decidable plate filed yellow or red is right")
        for r in mine[:14]: print("  ", " ".join(str(x) for x in list(r.values())[1:]))
    yr = defaultdict(Counter)
    for r in rows:
        if r["measured"] == "not blue" and r["camera"] not in NAMED:
            yr[int(r["date"][:4])]["filed yellow or red" if r["filed"] in ("yellow", "red") else "filed blue" if r["filed"] == "blue" else "no class" if r["filed"] == "none" else "other code"] += 1
    with open(DERIVED / "by_year.csv", "w", newline="", encoding="utf-8") as f:
        k = ["filed yellow or red", "filed blue", "no class", "other code"]; w = csv.writer(f, lineterminator="\n"); w.writerow(["year"] + k)
        for y in sorted(yr): w.writerow([y] + [yr[y][x] for x in k])


if __name__ == "__main__":
    main()
