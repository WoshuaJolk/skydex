"""Put the results together: corrections.csv (missing, or more than 10 minutes off), minutes_off.csv (a few minutes off) and passed.csv (the rest).
Run after compare_lists.py, asteroid_test.py, trail_test.py, trail_times.py and quick_v_images.py."""
import csv, math, os, statistics
from collections import Counter, defaultdict
from plates import *
from reported import before

read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), newline=""))); C, P = read("corrections.csv"), read("passed.csv")
if "star_time_slip" not in P[0] or "asteroid_on_listed_day" not in P[0]: raise SystemExit("run compare_lists.py and asteroid_test.py first")
T = {(t["survey"], t["plate_label"]): t for t in read("trail_times.csv")}; Q = {(q["survey"], q["plate_label"], q["when"]): q for q in read("quick_v_images.csv")}; minutes = defaultdict(list)
for a in read("quick_v_asteroids.csv"):
    if a["survey"] == "Pal-QV" and a["when"] == "listed" and a["found"] == "1": minutes[a["plate_label"]].append(float(a["minutes"]))
NOTE = {"I17105": "the trail of the only asteroid looks broken in two; the exposure may have been interrupted", "ST142": "perhaps 6 minutes early: a faint asteroid among stars and the spacing of the photographs say so",
        "I15049": "the trails fade 52 minutes after the beginning, 18 before the logged end, probably behind clouds: the middle of the light is some 8 minutes before the log's middle",
        "OR12630": "the trails fade 57 minutes after the beginning and are gone after 70 of the logged 93: clouds, or the exposure ended early; the middle of the light is some 15 minutes before the log's middle"}      # by eye
DOUBT = {"I17105": "20", "OR12630": "15"}                              # minutes: how far the middle may be off if these notes are right
ONE_TRAIL = {"ST70": "-5.7", "ST686": "-9.1"}                          # a single asteroid, but a clear trail, looked at by eye (on ST686 a star hides its beginning)
rows = {(r["Survey"], r["plateLabel"]): r for r in stsci()}; log = ukst_log(); key = lambda x: (x["survey"], x["plate_label"]); num = lambda x, k: int(x[k]) if x else 0
clock = lambda s: parse(s) if "T" in s else None; credit = lambda x, cause="": dict(zip(("reported_before", "new_here"), before(x["plate_label"], x["plate_id"], cause)))

# --- Quick V: what the asteroids on the images say about the corrections
qv = [c for c in C if c["survey"] == "Pal-QV"]
for c in qv:
    a, b = Q.get((*key(c), "corrected")), Q.get((*key(c), "listed")); n, m, n0, m0 = num(a, "found"), num(a, "asteroids"), num(b, "found"), num(b, "asteroids")
    seen = " and ".join(x for x in (f"{n} of {m} asteroids stand where the corrected time puts them" if m else "", (f"{n0} of {m0} where the listed time does" if m else f"{n0} of {m0} asteroids stand where the listed time puts them") if m0 else "") if x)
    c["evidence"] = "; ".join(x for x in (("on the image " + seen + " (quick_v_asteroids.csv)") if seen else "the image server has no scan of it" if c["plate_label"] in ("ST48", "ST109") else "no asteroid to test it", c["evidence"]) if x)
    c["_strong"] = n >= 2 and n >= 0.5 * m and n0 <= 0.3 * m0; c["_weak"] = n > n0
    c["status"] = "confirmed" if c["_strong"] or "has the corrected time" in c["evidence"] else "provisional"
for c in qv:                                                          # fewer asteroids are enough if a photograph of that night or the next has the same error and enough of them
    if c["_weak"] and any(o["_strong"] and o["problem"] == c["problem"] and abs(clock(o["corrected_UT_middle"]) - clock(c["corrected_UT_middle"])) < 1.6 for o in qv if clock(o["corrected_UT_middle"]) and clock(c["corrected_UT_middle"])): c["status"] = "confirmed"
for c in qv:
    if c["_strong"]: c["uncertainty_min"] = "2"
    del c["_strong"], c["_weak"]
# --- UK Schmidt: corrections from the log that the images confirm, or change again
KIND = lambda t: "the exposure was interrupted" if t["verdict"] == "interrupted" else "the exposure was begun again" if ";" in t["open_UT"] else "wrong in the log, too"
AGAINST = ("moved", "interrupted", "minutes off")                     # verdicts that overrule the log
for c in C:
    t = T.get(key(c)); q = Q.get((*key(c), "corrected"))
    if c["survey"] != "Pal-QV":
        if t and t["verdict"] in ("moved", "interrupted"):
            right = log_middle(log[rows[key(c)]["number"]]) + float(t["middle_minus_log_min"]) / 1440; error = (parse(c["listed_UT"]) - right) * 1440; assert abs(error) > 10 and "since a later update" in c["problem"]
            c["corrected_UT_middle"] = cal(right); c["uncertainty_min"] = 4; c["problem"] = f"{abs(error):.0f} minutes {'late' if error > 0 else 'early'} since a later update of the list, and {KIND(t)}"
            c["evidence"] += f"; trails of {t['asteroids']} asteroids: shutter open {' and '.join(t['open_UT'].split('; '))} UT (trail_times.csv)"
        elif t and t["verdict"] == "as logged":
            c["uncertainty_min"] = max(int(c["uncertainty_min"]), math.ceil(abs(float(t["middle_minus_log_min"]))) if abs(float(t["middle_minus_log_min"])) > 2 else 0)
            c["evidence"] += ("; the trail of 1 asteroid on the image fits" if t["asteroids"] == "1" else f"; the trails of {t['asteroids']} asteroids on the image fit") + " (trail_times.csv)"
        elif q and int(q["found"]): c["evidence"] += f"; on the image {q['found']} of {q['asteroids']} asteroids stand in the right place (quick_v_asteroids.csv)"
# --- UK Schmidt: photographs whose trails contradict the log
moved = {}
for p in P:
    t = T.get(key(p))
    if t and t["verdict"] in AGAINST: j = log_middle(log[rows[key(p)]["number"]]); moved[key(p)] = (float(t["middle_minus_log_min"]), j, t)
new, stay, off = [], [], []
for p in P:
    k = key(p); listed = parse(rows[k]["listed"]); t = T.get(k); q = Q.get((*k, "listed")); cause, evidence, status, error, unsure = [], [], "confirmed", None, "2"
    if p["minutes_from_log"]:                                         # the right time is the log's, unless the trails overrule it
        right = log_middle(log[rows[k]["number"]])
        if p["star_time_slip"] == "yes": cause.append("star time slip")
        if p["note"].startswith("changed by a later update"): cause.append("later update of the list")
        if cause or k not in moved: evidence.append("UK Schmidt log")
        if k in moved:
            shift, j, t = moved[k]; right = j + shift / 1440; n = int(t["asteroids"]); parts = [x for x in t["open_UT"].split("; ") if x]; whole = t["verdict"] == "minutes off"
            same = sorted(o[1] for o, v in moved.items() if o != k and v[2]["verdict"] == t["verdict"] == "moved" and abs(v[1] - j) < 1.6 and abs(v[0] - shift) < 6)
            ev = f"trails of {n} asteroids" if n > 1 else "trail of one asteroid"; ev += f": shutter open {' and '.join(parts)} UT" if parts else f": middle {shift:+.1f} minutes from the log's"; ev += f"; same shift on {' and '.join(same)}" if same else ""
            unsure = "4" if len(parts) > 1 else str(max(2 if n >= 3 else 3, math.ceil(max(2 * float(t["error_min"] or 0), abs(float(t["across_arcsec"] or 0)) * float(t["minutes_per_arcsec"]))))); status = "confirmed" if n > 1 or same else "provisional"; evidence.append(ev + " (trail_times.csv)")
            cause.append("a few minutes off in the log, too" if whole else KIND(t).replace("the exposure was ", ""))
        elif t and t["middle_minus_log_min"] and abs(float(t["middle_minus_log_min"])) > 2: unsure = str(math.ceil(abs(float(t["middle_minus_log_min"]))))      # the trails and the log differ a little: both numbers are in the table
        error = (listed - right) * 1440
        if not cause: cause.append("star time of the next day" if p["listed_UT"] < "1989" and p["listed_UT"] > "1988" else "unknown")
    if k in moved and round(abs(error)) > 10:
        new.append(dict(archive=C[0]["archive"], survey=k[0], plate_id=p["plate_id"], plate_label=k[1], region=rows[k]["Region"], listed_UT=p["listed_UT"], read_on="2026-12-28", corrected_UT_middle=cal(right), uncertainty_min=unsure,
                        problem=f"{abs(error):.0f} minutes {'late' if error > 0 else 'early'}, {KIND(moved[k][2])}", status=status, evidence=evidence[-1], **credit(p))); continue
    if k[0] == "Pal-QV" and minutes[k[1]]:                             # the images of the four-minute exposures from the UK Schmidt are off by up to 1.5 arcsec, too much for this
        late = statistics.median(minutes[k[1]]); agree = sum(abs(m - late) <= 2 for m in minutes[k[1]])
        if abs(late) > 3 and agree >= max(2, 0.6 * len(minutes[k[1]])): error = -late; right = listed + late / 1440; cause = ["unknown"]; evidence = [f"{agree} asteroids on the image (quick_v_asteroids.csv)"]
    if k[1] in ONE_TRAIL: error = -float(ONE_TRAIL[k[1]]); right = listed - error / 1440; cause = ["unknown"]; evidence = ["the trail of one asteroid on the image"]; status = "provisional"; unsure = "3"
    image = f"{t['verdict']} ({t['asteroids']} asteroid{'s' * (t['asteroids'] != '1')})" if t else f"{q['found']} of {q['asteroids']} asteroids in place" if q and int(q["asteroids"]) else ""
    shift = f"{float(t['middle_minus_log_min']) - float(p['minutes_from_log']):+.1f}" if t and t["middle_minus_log_min"] else ONE_TRAIL.get(k[1]) or q["minutes"] if q else ""
    if any(l[1].endswith(p["note"].split("plate ")[1].split(" ")[0]) for l, v in moved.items() if abs(v[0]) > 10) if p["note"].startswith("in the log this") else False: p["note"] = ""      # the clash is resolved: the other time was wrong
    elif p["note"].startswith("in the log this") and t and t["verdict"] == "as logged": p["note"] = f"asteroids confirm this time; the log has plate {p['note'].split('plate ')[1].split(' ')[0]} at the same time"
    if k[1] in NOTE: p["note"] = NOTE[k[1]]; unsure = DOUBT.get(k[1], unsure)
    if error is not None and (abs(error) > 3.5 or error > 2 and "star time slip" in cause or abs(error) > 2 and "later update of the list" in cause or k[0] == "Pal-QV"):
        off.append(dict(archive=C[0]["archive"], survey=k[0], plate_id=p["plate_id"], plate_label=k[1], listed_UT=p["listed_UT"], read_on="2026-12-28", corrected_UT_middle=cal(right), uncertainty_min=unsure, minutes_off=f"{error:+.1f}", cause="; ".join(cause), status=status, evidence="; ".join(evidence), image=image, image_minus_listed_min=shift, note=p["note"], **credit(p, "; ".join(cause))))
    else:
        if k in moved: p["note"] = "; ".join(x for x in (p["note"], f"{'two errors that nearly cancel out: ' + ' and '.join(cause) if len(cause) > 1 else cause[0]}; {evidence[-1]}; the listed time is {error:+.1f} minutes off") if x)
        stay.append(dict(survey=k[0], plate_id=p["plate_id"], plate_label=k[1], listed_UT=p["listed_UT"], check=p["check"], minutes_from_log=p["minutes_from_log"], log_middle_UT=p["log_middle_UT"], asteroid_on_listed_day=p["asteroid_on_listed_day"], image=image, image_minus_listed_min=shift, note=p["note"]))
C += sorted(new, key=lambda c: c["listed_UT"])
for name, t in (("corrections.csv", C), ("passed.csv", stay), ("minutes_off.csv", off)):
    with open(os.path.join(HERE, name), "w", newline="") as f: w = csv.DictWriter(f, t[0].keys()); w.writeheader(); w.writerows(t)
print(len(C), "corrections", dict(Counter(c["status"] for c in C)), "|", len(off), "a few minutes off", dict(Counter(o["cause"] for o in off)), "|", len(stay), "passed")
