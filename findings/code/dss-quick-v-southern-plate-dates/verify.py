"""Offline check: recount the numbers of the entry that rest on the attached tables. Standard library only."""
import csv, os, re, statistics as st
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n + ".csv"), newline=""))); numbers = lambda n: [int(x) for x in re.findall(r"\d+", open(os.path.join(HERE, n + ".txt")).read())]
C, M, P, T, D, E, R, X, L, I, Q, A, S = map(read, ("corrections", "minutes_off", "passed", "asteroid_test", "asteroid_checks", "guide_star_epochs", "trail_test", "trail_times", "list_changes", "image_headers", "quick_v_images", "quick_v_asteroids", "star_time"))
bad = []


def say(name, got, want):
    print(("ok    " if got == want else "WRONG ") + f"{name}: {got}"); bad.extend([name] if got != want else [])


key = lambda r: (r["survey"], r["plate_label"]); is_qv = lambda r: r["survey"] == "Pal-QV"; count = lambda x: dict(sorted(Counter(x).items()))
mins = lambda s: int(s[:2]) * 60 + int(s[3:5]); off = lambda c: mins(c["listed_UT"][11:]) - mins(c["corrected_UT_middle"][11:]); span = lambda v: (min(v), max(v)); within = lambda v, share: sorted(v)[int(len(v) * share)]
qv = [c for c in C if is_qv(c)]; so = [c for c in C if not is_qv(c)]; status = lambda x: (len(x), sum(c["status"] == "confirmed" for c in x), sum(c["status"] == "provisional" for c in x))


def kind(c):
    p = c["problem"]
    if "scan is" in p: return "another photograph"
    if "placeholder" in p or p == "no clock time": return "missing"
    if "since a later update" in p: return "broken by the update"
    if "wrong in the log" in p or "the exposure was" in p: return "against the log"
    return "day, month or year" if re.search("day|month|year|exchanged", p) else "time of day"


print("--- the tables")
say("missing or more than 10 minutes off (all, confirmed, provisional)", status(C), (98, 85, 13)); say("  Quick V", status(qv), (26, 19, 7)); say("  south", status(so), (72, 66, 6))
say("  Quick V by kind", count(map(kind, qv)), {"another photograph": 2, "day, month or year": 8, "missing": 3, "time of day": 13})
say("  south by kind", count(map(kind, so)), {"against the log": 25, "another photograph": 1, "broken by the update": 9, "day, month or year": 14, "missing": 19, "time of day": 4})
wrong = [c for c in so if kind(c) == "against the log"]; trail = [c for c in wrong if "shutter open" in c["evidence"]]; say("  wrong in the log, by the trails: number, minutes off (smallest, largest)", (len(trail), *span([abs(off(c)) for c in trail])), (23, 13, 74))
say("  the other two", {c["plate_label"]: c["problem"].split(",")[0] for c in wrong if c not in trail}, {"I15061": "4 hours late", "OR14347": "63 minutes late"}); say("  of these, interrupted or begun again", sorted(c["plate_label"] for c in trail if "the exposure was" in c["problem"]), ["I12247", "I16106", "OR14553", "OR17036", "OR18204"])
say("  broken by the update: listed minus right, in minutes", span([off(c) for c in so if kind(c) == "broken by the update"]), (-35, -12)); say("  of these, interrupted, too", sorted(c["plate_label"] for c in so if kind(c) == "broken by the update" and "interrupted" in c["problem"]), ["I19342", "I19365"])
say("  time of day (smallest, largest, in minutes)", span([abs(off(c)) for c in C if kind(c) == "time of day"]), (11, 592))
slip = [float(m["minutes_off"]) for m in M if m["cause"] == "star time slip"]; say("a few minutes off (all); by the slip alone: number, minutes late (from, median, to)", (len(M), len(slip), min(slip), round(st.median(slip), 1), max(slip)), (1268, 1235, 2.8, 3.3, 3.9))
rest = [m for m in M if m["cause"] != "star time slip"]; say("  the others (Quick V, south), minutes off (smallest, largest)", (sum(map(is_qv, rest)), sum(not is_qv(m) for m in rest), *span([abs(float(m["minutes_off"])) for m in rest])), (6, 27, 2.3, 10.3))
say("  of these, by cause", count(m["cause"] for m in rest), {"a few minutes off in the log, too": 5, "interrupted": 6, "later update of the list": 4, "star time of the next day": 8, "star time slip; a few minutes off in the log, too": 2, "star time slip; interrupted": 1, "star time slip; later update of the list": 1, "unknown": 6})
say("pass (Quick V, south)", (sum(map(is_qv, P)), sum(not is_qv(p) for p in P)), (581, 1665)); say("  south: listed time minus the log's (from, to), but for those where two errors cancel out", (*span([float(p["minutes_from_log"]) for p in P if not is_qv(p) and "cancel out" not in p["note"]]), sorted(p["plate_label"] for p in P if "cancel out" in p["note"])), (-3.3, 2.2, ["I11367", "I11960", "I15741", "I17480", "J792", "OR12144", "OR14340"]))
say("every entry once (Quick V, south); photographs that are listed twice", (len({r["plate_id"] for r in C + M + P}), sum(map(is_qv, C + M + P)), sum(not is_qv(r) for r in C + M + P), sorted(k for k, n in Counter(r["plate_label"] for r in C + M + P).items() if n > 1)), (3612, 613, 2999, ["R6018", "V10614", "V11293", "V11296", "V4857"]))
say("already found by Bloom 2026: named, one month off, one day off (he counts three of these four, so 13 in all)", tuple(sum(w in c["reported_before"] for c in C) for w in ("Table 3", "one-month", "one-day")), (4, 6, 4))
by = lambda who, x=C: sorted(r["plate_label"] for r in x if any(p.startswith(who) and "found independently" in p for p in r["reported_before"].split("; ")))
say("published first by Keen, 29 December 2026; as open cases", (by("Keen"), sum("left open" in c["reported_before"] for c in C)), (["ST144", "ST147", "ST187", "ST267", "ST276", "ST298", "ST357", "ST781", "ST789", "ST924"], 4))
say("published first by Lyle, 29 December 2026: wrong in the log, too; the list against the log (13 of these 21 were known to Bloom); late by the slip", (sum(kind(c) == "against the log" for c in C if c["plate_label"] in by("Lyle")), sum(kind(c) != "against the log" and "Lyle" in c["reported_before"] and c["new_here"] == "no" for c in C), len(by("Lyle", M))), (10, 21, 1235))

print("--- what is new here (reported.py)")
fresh = lambda x, y="yes": [r for r in x if r["new_here"] == y]
say("nobody had given the right time for this list: missing or more than 10 minutes off, a few minutes off (all, confirmed, provisional)", (*status(fresh(C)), *status(fresh(M))), (52, 40, 12, 33, 31, 2))
say("  Quick V, south", (sum(map(is_qv, fresh(C))), sum(not is_qv(c) for c in fresh(C)), sum(map(is_qv, fresh(M))), sum(not is_qv(m) for m in fresh(M))), (12, 40, 6, 27))
say("  by kind, new here", count(map(kind, fresh(C))), {"against the log": 15, "another photograph": 1, "broken by the update": 9, "day, month or year": 1, "missing": 18, "time of day": 8})
say("  by kind, published by others", count(map(kind, fresh(C, "no"))), {"against the log": 10, "another photograph": 2, "day, month or year": 21, "missing": 4, "time of day": 9})
say("  the right time of the photograph stands in lists for other archives", [sorted(c["plate_label"] for c in fresh(x) if "another archive" in c["reported_before"]) for x in (C, M)], [["I15061", "I19089", "I19100", "I19333", "I19342", "I19344", "I19368"], ["I19086", "I19328", "I19331", "I19348"]])
say("  noticed by Keen, without the right time", sorted(c["plate_label"] for c in fresh(C) if "noticed" in c["reported_before"]), ["ST109", "ST31", "ST48", "ST535", "ST854"])
say("  late in Lyle's list, too, but he gives the log's time, which is wrong (more than 10 minutes, a few minutes)", tuple(sum("the log's time, which" in r["reported_before"] for r in fresh(x)) for x in (C, M)), (11, 3))
logged = [r for r in C + M if "the log's time, which" in r["reported_before"]]; cancel = [p for p in P if "cancel out" in p["note"]]; theirs = fresh(C, "no") + fresh(M, "no"); again = sum("longest piece" in r["reported_before"] for r in theirs)
say("  found by others: all, agree here, differ because the log is wrong, too, or because the exposure was begun again", (len(theirs + logged + cancel), len(theirs) - again, len(logged + cancel), again), (1302, 1279, 21, 2)); say("    by Lyle, by Keen, only by Bloom", (sum("Lyle" in r["reported_before"] and r["plate_label"] != "J7858" for r in theirs) + len(logged + cancel), sum(r["reported_before"].startswith("Keen") for r in theirs), sum(r["plate_label"] == "J7858" for r in theirs)), (1287, 14, 1))
theirs = os.path.join(HERE, "..", "stsci-dss2-ukst-timing-audit", "stsci_ukst_wrap_1263_plates.csv")
if os.path.exists(theirs): say("  photographs with the slip, here (without the 14 changed by the update) and in Lyle's list of 1,263 entries: in both, in one only", (lambda a, b: (len(a & b), len(a ^ b)))({key(s) for s in S if s["listing"] == "with seconds" and s["survey"] != "POSSII-N" and s["passes_0h"] == "yes"}, {key(r) for r in csv.DictReader(open(theirs, newline=""))}), (1262, 0))
else: print("      (Lyle's list isn't here: the two lists of late photographs aren't compared)")
total = lambda col, uk: sum(int(l[col]) for l in L if l["telescope"].startswith("UK") == uk)
say("changes in the list since 2008: minutes converted (Palomar, UK Schmidt)", (total("minutes_converted", False), total("minutes_converted", True)), (4450, 14)); say("  dates changed, other changes", tuple(sum(int(l[k]) for l in L) for k in ("date_changed", "other_change")), (0, 0))
say("corrected Quick V times that the Wide-Field Plate Database repeats, and has right", (sum("repeats the wrong time" in c["evidence"] for c in qv), sum("Database has the corrected" in c["evidence"] for c in qv)), (17, 4))
say("image headers read, with the listed time (corrected here, others)", tuple((sum(i["corrected_here"] == y and i["image_header"] != "" for i in I), sum(i["corrected_here"] == y and i["image_header"][:16] == i["listed_UT"] for i in I)) for y in ("yes", "no")), ((70, 70), (2279, 2279)))
plate = lambda r: (r["survey"], r["plate_id"]); recent = {plate(r) for r in fresh(C) + fresh(M)}; say("  of the entries that are new here: headers read, with the listed time", (sum(plate(i) in recent and i["image_header"] != "" for i in I), sum(plate(i) in recent and i["image_header"][:16] == i["listed_UT"] for i in I)), (49, 49))
late = [e for e in E if float(e["difference_years"]) > 1.5]; say("Guide Star Catalog: entries 2 to 10 years late, and from", (sum(int(e["entries"]) for e in late), sorted(e["plate_label"] for e in late)), (51307, ["J1582", "J2359", "J5384", "ST854"]))
say("  photographs in it with an epoch about a year off", [(e["plate_label"], int(e["entries"]), e["difference_years"]) for e in E if .5 < abs(float(e["difference_years"])) < 1.5], [("J7858", 10019, "-1.28"), ("V12307", 21938, "+0.92")])

print("--- from star time to UT")
new = [s for s in S if s["listing"] == "with seconds"]; old = [s for s in S if s["listing"] != "with seconds"]; same = lambda x, k: sum(s[k] == s["listed"] for s in x)
say("listed times with seconds: all, same minute with the slip, same minute without it", (len(new), same(new, "slip"), same(new, "right")), (2083, 2083, 725)); say("  that needed the extra day, and didn't", (sum(s["passes_0h"] == "yes" for s in new), sum(s["passes_0h"] == "no" for s in new)), (1268, 815))
say("listed times without seconds: all, within a minute of the other rule", (len(old), sum(abs(mins(s["old"]) - mins(s["listed"])) <= 1 for s in old)), (880, 876)); say("  of these, the ones that pass", sum(key(s) in {key(p) for p in P} for s in old), 864); y = {key(p): abs(float(p["minutes_from_log"])) for p in P if not is_qv(p)}; say("    and are more than a minute off", sum(y.get(key(s), 0) > 1 for s in old), 381)

print("--- the day: asteroids in the Guide Star Catalog (rules written before)")
main = [t for t in T if t["pilot"] == "0"]; s = Counter(t["status"] for t in main); say("photographs without the pilots, by outcome", (len(main), count(t["status"] for t in main)), (481, {"NOT IN CATALOGUE": 40, "PASS": 351, "SUSPECT": 11, "UNTESTED": 79})); hits = {k: sum(int(t[f"hits_{k:+d}"]) for t in main) for k in range(-3, 4)}
say("photographs that pass / could be judged", (s["PASS"], s["PASS"] + s["SUSPECT"]), (351, 362)); say("asteroids found on the listed day, on the six days around it", (hits[0], sum(v for k, v in hits.items() if k)), (660, 1)); say("control: displaced places with a false hit", tuple(numbers("control")[:2]), (5, 3720))
found = defaultdict(int)
for d in D: found[(*key(d), d["when"])] += int(d["found"])
fixed = {key(c) for c in C}; miss = [key(t) for t in main if t["status"] == "SUSPECT"]
say("the 11 misses: corrected here, cleared by a fainter asteroid, cleared by the images", (sum(m in fixed for m in miss), sum(m not in fixed and found[(*m, "listed")] > 0 for m in miss), sorted(m[1] for m in miss if m not in fixed and not found[(*m, "listed")])), (7, 2, ["J3861", "V12057"]))

print("--- the four minutes: asteroid trails on the images (rules written before)")
for g, want in (("yes", (60, -3.2, 0.0, 55)), ("no", (42, 0.8, 0.0, 29))):
    x = [r for r in R if r["star_time_slip"] == g]; a, b = ([float(r[k]) for r in x] for k in ("trail_minus_listed_min", "trail_minus_log_min"))
    say(f"slip {g}: photographs, trail minus listed time, trail minus log (medians, minutes), nearer to the log's time", (len(x), round(st.median(a), 1), round(abs(st.median(b)), 1), sum(abs(p) < abs(q) for p, q in zip(b, a))), want)

print("--- when was the shutter open? (trail_times.csv)")
mid = lambda x: float(x["middle_minus_log_min"]); judged = [x for x in X if x["verdict"] in ("as logged", "moved", "interrupted", "minutes off")]
say("photographs whose image was searched for asteroids, here or below", len(set(map(key, X)) | set(map(key, A))), 2449)
say("photographs by verdict", (len(X), count(x["verdict"] for x in X)), (1936, {"as logged": 1704, "interrupted": 21, "minutes off": 9, "moved": 21, "other length": 9, "unclear": 172})); say("  no trail to be seen at all; on scans made in Edinburgh", (sum(x["asteroids"] == "0" for x in X), sum(x["images"] == "Edinburgh" for x in X)), (75, 128))
say("  judged; as logged; not as logged; more than 10 minutes from the log", (len(judged), sum(x["verdict"] == "as logged" for x in judged), sum(x["verdict"] != "as logged" for x in judged), sum(x["verdict"] in ("moved", "interrupted") and abs(mid(x)) > 10 for x in judged)), (1755, 1704, 51, 25))
v = [abs(mid(x)) for x in X if x["verdict"] == "as logged"]; say("  as logged: two thirds within, 95 in 100 within (minutes)", (within(v, 2 / 3), within(v, .95)), (0.9, 3.0))
t = {key(x): x for x in X}; y = [(mid(t[key(m)]), float(m["minutes_off"])) for m in M if m["cause"] == "star time slip" and key(m) in t and t[key(m)]["verdict"] == "as logged"]
say("  of the photographs with the slip: trail minus listed time, trail minus log (medians); nearer to the log's time", (len(y), round(st.median(a - b for a, b in y), 1), round(abs(st.median(a for a, b in y)), 1), sum(abs(a) < abs(a - b) for a, b in y)), (774, -3.4, 0.1, 725))
v = [abs(float(x["across_arcsec"])) for x in X if x["across_arcsec"]]; say("  trails beside the predicted track, at least 4 asteroids: photographs, 99 in 100 within, largest (arcsec)", (len(v), within(v, .99), max(v)), (1258, 1.0, 1.3))
say("  control: photographs, exposures found on 3 or more displaced tracks, on 1 or 2, more that only look moved; breaks found with time reversed", tuple(numbers("trail_control")[i] for i in (0, 2, 4, 7, 10)), (1936, 2, 7, 9, 0))
for name, labels, want in (("18 and 19 July 1991", ("I14410", "OR14413", "I14415", "I14416"), [18, 21, 18, 20]), ("22 and 23 November 1986", ("I11500", "I11503", "I11504"), [35, 37, 38]), ("one hour of star time (59.8)", ("J4461", "I12671", "I15468", "I16270", "I6958"), [60, 60, -60, -60, -60]), ("other", ("OR16412", "OR16650"), [-65, -71])):
    say(f"  minutes from the log, {name}", [round(mid(t["SERC-EJ" if l[0] == "J" else "AAO-SES" if l[0] == "O" else "SERC-I", l])) for l in labels], want)
gaps = [x for x in X if x["verdict"] == "interrupted"]; say("  interrupted: photographs, that change the middle by more than 10 minutes", (len(gaps), sum(abs(mid(x)) > 10 for x in gaps)), (21, 4))

print("--- to the minute on the short exposures (quick_v_asteroids.csv)")
few = {key(m) for m in M}; fair = [a for a in A if is_qv(a) and a["when"] == "listed" and key(a) not in fixed | few]; hit = lambda x: (sum(a["found"] == "1" for a in x), len(x))
per = Counter(a["plate_label"] for a in fair if a["found"] == "1"); say("Quick V photographs that pass: asteroids in place at the listed time, within 8 minutes", hit(fair), (2370, 2474)); say("  photographs with an asteroid to look for, with one in place, with two or more", (len({a["plate_label"] for a in fair}), sum(n == 1 for n in per.values()), sum(n > 1 for n in per.values())), (431, 54, 372))
say("corrected ones: in place at the corrected time, at the listed time", (hit([a for a in A if is_qv(a) and a["when"] == "corrected"]), hit([a for a in A if is_qv(a) and a["when"] == "listed" and key(a) in fixed])), ((113, 120), (5, 115)))
c = [float(q["minutes"]) for q in Q if is_qv(q) and q["when"] == "listed" and int(q["found"]) > 1 and key(q) not in fixed | few]; say("clock: photographs with two asteroids or more, median, two thirds within (minutes)", (len(c), round(st.median(c), 1), round(within([abs(a) for a in c], 2 / 3), 1)), (372, 0.1, 0.8))
say("control: places beside the right one with a trail", tuple(numbers("quick_v_control")[:2]), (713, 18012)); u = [a for a in A if not is_qv(a) and key(a) not in fixed]; say("four-minute exposures from the UK Schmidt: asteroids in place", hit(u), (234, 258))
good = lambda p: p["image"].startswith("as logged") and p["image"] != "as logged (1 asteroid)" or re.match(r"[2-9] of", p["image"]) is not None; none = [p for p in P + M if not is_qv(p) and not p["image"].startswith(("as logged", "minutes off", "interrupted", "moved", "other")) and not good(p)]
say("entries that pass, with at least two asteroids whose trails or places agree (Quick V, south); southern ones with one", (sum(good(p) for p in P if is_qv(p)), sum(good(p) for p in P if not is_qv(p)), sum(p["image"] == "as logged (1 asteroid)" for p in P)), (372, 824, 124)); say("southern entries that pass or are a few minutes off (all, no asteroid to test them)", (sum(not is_qv(p) for p in P + M), len(none)), (2927, 1164))
print("all numbers agree" if not bad else f"{len(bad)} disagree: {bad}"); raise SystemExit(bool(bad))
