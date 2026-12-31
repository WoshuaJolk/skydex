"""Step 3. Compare filed colour with measured colour for every plate, using the frozen rules.

Reads cache/records (step 1a) and cache/exposures (step 2).
Writes derived/plates.csv.gz (every measured plate) and derived/summary.json (every count quoted).
"""
import csv, gzip, json
from collections import Counter, defaultdict
from scipy.stats import beta
from plates import *
from rules import *


def upper95(k, n):
    """One-sided 95% upper limit on a rate after k hits in n tries (Clopper-Pearson)."""
    return 1.0 if n == 0 or k == n else float(beta.ppf(0.95, k + 1, n - k))


def practice_plates():
    return {row_plate(r) for r in exposure_rows(CACHE / "practice_crab.json") if r["medianColortermApass"] or r["medianColortermAtlas"]}


def load_measured():
    """plate id -> {(scan, mosaic, APASS term, ATLAS term): (date, solution, ra, dec, faint limit)}."""
    got = defaultdict(dict)
    for f in sorted(EXPS.glob("*.csv.gz")):
        for r in csv.DictReader(io.StringIO(gzip.decompress(f.read_bytes()).decode())):
            d = got[row_plate(r)]; k = (r["scannum"], r["mosnum"], r["medianColortermApass"], r["medianColortermAtlas"])
            v = (r["expdate"][:10], r["solnum"], r["ra"], r["dec"], r["limMagAtlas"] or r["limMagApass"])
            if k not in d or num(v[1]) < num(d[k][1]): d[k] = v
    return got


def main():
    rec, meas, practice = read_records(), load_measured(), practice_plates()
    fields = len(list(EXPS.glob("*.csv.gz"))); out = []
    for p, ms in meas.items():
        states = {measured(a, t) for (_, _, a, t) in ms}
        state = states.pop() if len(states) == 1 else "unclear"      # scans that disagree are not used
        (_, _, a, t), (exp, sol, ra, dec, lim) = next(iter(ms.items()))
        q = rec.get(p); cls = (q["plate_class"] or "").strip() if q else ""
        day = (mjd_day(q["t_min"]) if q else "") or exp
        ser, n = split_id(p); f = filed_as(cls, day) if q else "not listed"
        out.append(dict(plate=p, camera=ser, number=n, date=day, filed_class=cls, filed=f, apass=a, atlas=t, measured=state,
                        shade=shade(a, t) if state == "not blue" else "", claim=claim(f, state, ser), practice=int(p in practice), scans=len(ms), solution=sol, ra=ra, dec=dec, limit=lim))
    out.sort(key=lambda r: (r["camera"], r["number"]))
    with gzip.open(DERIVED / "plates.csv.gz", "wt", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, list(out[0])); w.writeheader(); w.writerows(out)

    S = {"positions": fields, "plates measured": len(out)}
    new = [r for r in out if not r["practice"]]
    S["filed x measured"] = {f: dict(Counter(r["measured"] for r in out if r["filed"] == f)) for f in sorted({r["filed"] for r in out})}
    S["claims"] = {c: {"all": sum(r["claim"] == c for r in out), "outside practice field": sum(r["claim"] == c for r in new)} for c in "ABC"}
    # check 1: false alarms
    early = [r for r in new if r["filed"] == "blue" and r["date"] and r["date"] < FIRST_CODE]
    named = [r for r in new if NAMED.get(r["camera"]) == "blue"]
    fa = {}
    for name, g in (("filed blue before " + FIRST_CODE, early), ("Damon cameras named blue", named)):
        c = Counter(r["measured"] for r in g); judged = c["blue"] + c["not blue"]
        fa[name] = dict(c, rate=c["not blue"] / max(judged, 1), upper95=upper95(c["not blue"], judged))
    S["check 1, false alarms"] = fa
    # check 2: detection
    det = {}
    for name, g in [(f"camera {s}", [r for r in new if r["camera"] == s]) for s in ("dny", "dsy", "dnr", "dsr")] + \
                   [(f"filed {c}", [r for r in new if r["filed"] == c]) for c in ("yellow", "red")]:
        c = Counter(r["measured"] for r in g); det[name] = dict(c, found=c["not blue"] / max(sum(c.values()), 1), wrong_side=c["blue"] / max(sum(c.values()), 1))
    S["check 2, detection"] = det
    old = [r for r in out if r["date"] and r["date"] < SCHEME and re.match(r"[CT]1", r["filed_class"])]
    S["C1/T1 before 1934"] = dict(Counter(r["measured"] for r in old))
    S["claim A by camera"] = dict(Counter(r["camera"] for r in out if r["claim"] == "A").most_common())
    S["claim B by camera"] = dict(Counter(r["camera"] for r in out if r["claim"] == "B").most_common())
    S["claim C by camera"] = dict(Counter(r["camera"] for r in out if r["claim"] == "C").most_common())
    S["claim A by shade"] = dict(Counter(r["shade"] for r in out if r["claim"] == "A"))
    judged_blue = sum(r["filed"] == "blue" and r["measured"] != "unclear" for r in new)
    S["expected false alarms in claim A (95% upper)"] = {k: round(v["upper95"] * judged_blue, 1) for k, v in fa.items()}
    json.dump(S, open(DERIVED / "summary.json", "w"), indent=1); print(json.dumps(S, indent=1))


if __name__ == "__main__":
    main()
