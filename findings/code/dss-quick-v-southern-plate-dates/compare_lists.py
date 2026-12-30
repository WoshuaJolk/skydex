"""Compare STScI's plate list with the UK Schmidt log and with the Quick V plate order; write corrections.csv, passed.csv and list_changes.csv.

passed.csv holds every entry that isn't in corrections.csv; final_tables.py later takes out those that are a few minutes off."""
import csv, os
from collections import Counter
from plates import *
from reported import before

rows = stsci(); log = ukst_log(); wf = wfpdb()
corrections, passed, tally = [], [], Counter()


def fix(r, right, unc, kind, status, evidence):
    corrections.append(dict(archive="STScI/MAST SurveyPlateListLatest.csv", survey=r["Survey"], plate_id=r["plateID"], plate_label=r["plateLabel"], region=r["Region"],
                            listed_UT=r["listed"][:16], read_on="2026-12-28", corrected_UT_middle=right, uncertainty_min=unc, problem=kind, status=status, evidence=evidence,
                            **dict(zip(("reported_before", "new_here"), before(r["plateLabel"], r["plateID"])))))


def epoch_day(r):
    """the date in the list's own epoch column, a decimal year"""
    y = int(float(r["Epoch"])); return jd(dt.date(y, 1, 1)) + (float(r["Epoch"]) - y) * (366 if y % 4 == 0 else 365)


# --- Palomar Quick V: the numbers and the fields were taken in order, 26 to 30 minutes apart, close to the meridian
QV = sorted(quick_v(rows), key=lambda r: r["number"]); by = {r["number"]: r for r in QV}
FIX = {  # plate number: corrected middle, uncertainty in minutes, problem, basis. final_tables.py adds what the asteroids say, and the status
    31: ("1982-01-26T11:46", 2, "20 minutes late", "order"),
    147: ("1982-06-24T05:03", 2, "4 hours late", "order"),
    154: ("1982-06-24T08:22", 5, "45 minutes late", "order"),
    172: ("1982-07-21T05:11", 10, "1 hour early", "whole hour"),
    173: ("1982-07-21T05:49", 10, "1 hour early", "whole hour"),
    174: ("1982-07-21T06:11", 10, "1 hour early", "whole hour"),
    176: ("1982-07-22T04:51", 5, "1 hour early", "whole hour"),
    182: ("1982-07-23T07:49", 5, "1 hour early", "whole hour"),
    183: ("1982-07-23T08:24", 5, "1 hour early", "whole hour"),
    187: ("1982-07-25T06:30", 5, "one month early", "order"),
    195: ("1982-07-25T10:26", 5, "one month early", "order"),
    267: ("1982-10-18T04:56", 2, "one month late", "order"),
    276: ("1982-10-18T09:09", 2, "4 hours late", "order"),
    298: ("1982-10-21T05:24", 5, "4 hours late", "order"),
    357: ("1982-12-17T09:22", 2, "one month early", "order"),
    534: ("1983-06-14T09:03", 2, "one month early", "order"),
    535: ("1983-06-14T09:34", 5, "20 minutes late", "order"),
    594: ("1983-08-12T09:37", 2, "one day late", "order"),
    781: ("1983-11-07T11:30", 2, "date and time exchanged with ST789", "order"),
    789: ("1984-01-08T11:28", 2, "date and time exchanged with ST781", "order"),
    924: ("1985-01-18T08:37", 2, "2 hours early", "order"),
    48: ("1982-02-26", 720, "placeholder", "epoch column"),
    109: ("1982-05-21T09:53", 5, "placeholder", "epoch column"),
    144: ("1982-06-23T09:31", 5, "placeholder", "epoch column"),
    833: ("1982-01-25", 720, "the scan is another photograph of the same field, two years older", "other photograph"),
    854: ("1982-01-25T13:09", 2, "the scan is another photograph of the same field, two years older", "other photograph"),
}
RENUMBER = {240: "ST299 (field N240 typed as the number; it fills the gap between ST298 and ST300)", 584: "ST250 (it fills the gap between ST246 and ST251)"}
OTHER = (833, 854)                                                    # their number belongs to a photograph that isn't the one scanned
true = lambda n: parse(FIX[n][0]) if n in FIX and "T" in FIX[n][0] else parse(by[n]["listed"])
nums = [n for n in sorted(by) if n not in RENUMBER and n not in OTHER and true(n)]
backwards = [(a, b) for a, b in zip(nums, nums[1:]) if true(b) <= true(a)]
assert not backwards, backwards                                       # after the corrections, time never runs backwards against the plate number
print("Quick V before the corrections: photos whose time runs backwards against the number:",
      sum(parse(by[b]["listed"]) < parse(by[a]["listed"]) for a, b in zip(nums, nums[1:]) if parse(by[a]["listed"]) and parse(by[b]["listed"])), "| after:", len(backwards))
for n, r in sorted(by.items()):
    t = parse(r["listed"])
    if n in FIX:
        right, unc, kind, basis = FIX[n]; i = nums.index(n) if n in nums else None; j = parse(right) if "T" in right else None; note = []
        if n in wf and j and abs(wf[n] - j) * 1440 < 3: note.append("the Wide-Field Plate Database has the corrected time")
        elif n in OTHER and abs(wf[n] - t) * 1440 < 3: note.append("the Wide-Field Plate Database has the listed time, which fits the plate's number; it is the scan that shows another photograph")
        elif n in wf and t and abs(wf[n] - t) * 1440 < 3: note.append("the Wide-Field Plate Database repeats the wrong time")
        if basis in ("epoch column", "other photograph") or n in (781, 789): note.append(f"the list's own epoch column says {r['Epoch']}")
        if basis == "whole hour": note.append("all six photographs of 21 to 23 July 1982 lie an hour east of the meridian as listed" + (f", and the Sun was only {-sun_height(t, PALOMAR):.0f} degrees down" if sun_height(t, PALOMAR) > -15 else ""))
        if n == 833: note.append("the day is that of ST854, which has the same value there and is dated by its asteroids; on most Quick V photographs the column runs 0.9 days ahead, which would give 24 January")
        if n == 594: note.append("at the same clock time it follows ST593 by 26 minutes, the usual step")
        if i is not None:
            note.append((f"between ST{nums[i-1]} ({cal(true(nums[i-1]))}) and" if i else "before") + f" ST{nums[i+1]} ({cal(true(nums[i+1]))})")
            if t: note.append(f"hour angle {hour_angle(t, r['ra'], PALOMAR):+.1f} h as listed, {hour_angle(j, r['ra'], PALOMAR):+.1f} h corrected")
        elif n == 48: note.append("before ST49 (1982-02-26T10:12)")
        if n == 109: note.append("the listed declination, +29.0, doesn't fit the field N389 either; its neighbours lie at +23.9 and +24.1")
        fix(r, right, unc, kind, "", "; ".join(note)); tally["Quick V corrected"] += 1
    else:
        passed.append(dict(survey="Pal-QV", plate_id=r["plateID"], plate_label=r["plateLabel"], listed_UT=r["listed"][:16], check="plate order", note="plate number wrong: should be " + RENUMBER[n] if n in RENUMBER else "", minutes_from_log="", log_middle_UT="", star_time_slip="no"))
        tally["Quick V passed"] += 1

# --- UK Schmidt: against the telescope's own log
CLASH = {}                                                            # one telescope can't expose two plates at once: neighbours in the log that overlap by more than 4 minutes
clock = sorted(n for n, u in log.items() if u["lst"] is not None and u["exp"]); names = {r["number"]: r["plateLabel"] for r in southern(rows)}
for i, n in enumerate(clock):
    for m in clock[i + 1:i + 4]:
        if log[m]["date"] == log[n]["date"] and (n in names or m in names):
            both = (min(log_middle(log[k]) + log[k]["exp"] / 2880 for k in (n, m)) - max(log_middle(log[k]) - log[k]["exp"] / 2880 for k in (n, m))) * 1440
            if both > 4:
                for a, b in ((n, m), (m, n)):
                    if a in names: CLASH[names[a]] = f"in the log this exposure overlaps that of plate {b} by {both:.0f} minutes; one of the two times is wrong"
order = sorted(log)
for r in southern(rows):
    label = r["plateLabel"]
    if label.startswith(("PJ", "GPO")) or "JM" in label:              # five entries aren't in the log, whatever the list says about the telescope
        assert r["listed"].startswith(PLACEHOLDER)
        pj = label.startswith("PJ"); why = "; a Palomar number, and M31 at +41 degrees" if pj else "; its epoch is two years before the telescope opened" if r["Epoch"] < "1973" else ""
        fix(r, cal(epoch_day(r) - (0 if pj else 0.9))[:10], 1440, "placeholder; not a photograph of the UK Schmidt log", "provisional", f"the list's own epoch column says {r['Epoch']}; " + ("on the seven other Palomar photographs of this block it has the right day" if pj else "on the ten placeholders of this block that are in the log it runs 0.8 to 1.1 days ahead") + why); tally["south, not in the log"] += 1; continue
    u = log[r["number"]]; t = parse(r["listed"]); mid = log_middle(u)
    k = order.index(r["number"]); a, b = order[max(k - 1, 0)], order[min(k + 1, len(order) - 1)]; near = f"plates {a} and {b} are dated {log[a]['date']} and {log[b]['date']}"
    up = max(sun_height(mid + s * (u["exp"] or 0) / 2880, SIDING_SPRING) for s in (-1, 1)); assert up < -8.5 or label == "I15061", (label, up)
    if label == "I15061":                                             # the only one whose star time in the log can't be right
        night = log_middle(dict(u, lst=u["lst"] + 20))
        fix(r, cal(night), 120, "4 hours late, wrong in the log, too", "provisional", f"in the log's star time (0309) the Sun is {up:.0f} degrees up; 2309 fits the night, after plate 15060 at 2159"); tally["south, corrected"] += 1; continue
    if t is None:
        fix(r, cal(mid), 2, "placeholder" if r["listed"].startswith(PLACEHOLDER) else "no clock time", "confirmed", f"UK Schmidt log; {near}" + (f"; the list's own epoch column says {r['Epoch']}, a year too early" if label == "R10062" else "")); tally["south, value missing"] += 1; continue
    old = parse(r["UTobservation"]); off = (t - mid) * 1440; update = abs(t - old) * 1440 > 0.6
    if update:                                                        # the current list differs from the 2008 one: 14 infrared photos of 2001 and 2002
        assert r["Survey"] == "POSSII-N" and abs(old - mid) * 1440 <= 5; tally["south, changed by a later update"] += 1
        if abs(off) > 10:
            fix(r, cal(mid), 2, f"{abs(off):.0f} minutes {'early' if off < 0 else 'late'} since a later update of the list", "confirmed", f"UK Schmidt log; the 2008 list had {r['UTobservation'][:16]}; the update read true minutes as hundredths of an hour"); continue
    if r["plateID"] == "00CT":
        fix(r, cal(log_middle(log[8842])), 2, "swapped plate: the scan is J8842, not J7858", "confirmed", "asteroids fit J8842, not J7858 (asteroid_checks.csv)"); tally["south, corrected"] += 1; continue
    days = (dt.date.fromordinal(int(t + 0.5) - 1721425) - u["date"]).days
    if days or abs(off) > 10:
        size = f"{abs(off)/60:.1f} hours" if abs(off) >= 90 else f"{abs(off):.0f} minutes"
        years, months = abs(days) // 365, abs(days) // 30; size = f"{years} year{'s' * (years > 1)}" if years else "one month" if months else f"{abs(days)} day" if days else size
        kind = f"{size} {'late' if days > 0 or not days and off > 0 else 'early'}"
        ev = f"UK Schmidt log; {near}"
        if label == "OR14347": kind += ", wrong in the log, too"; ev = "the log gives an exposure of 180 minutes, but the next plate began 89 minutes later and has the same 180; the survey's usual 60 fit"
        if sun_height(t, SIDING_SPRING) > 0: ev += f"; at the listed time the Sun was {sun_height(t, SIDING_SPRING):.0f} degrees up"
        fix(r, cal(mid), 2, kind, "confirmed", ev); tally["south, corrected"] += 1
    else:
        slip = star_time_slip(u) and off > 2 and (r["dec"] < -79 or abs(list_hour_angle(r, mid)) < 1.5)   # the log and the list's own hour angle agree (it is no guide next to the pole), the listed time is 3 to 4 minutes later
        if len(r["listed"]) > 16 and not update: assert slip == star_time_slip(u) == (off > 2), label      # without exception where the list gives seconds
        note = CLASH.get(label, "") or (f"changed by a later update of the list; in 2008 it had {r['UTobservation'][11:16]}" if update else "")
        if abs(epoch_day(r) - t) > 3: note = "; ".join(x for x in (note, f"the list's own epoch column says {r['Epoch']}, but the log has the listed date, and so do its neighbours") if x); tally["south, epoch column wrong"] += 1
        passed.append(dict(survey=r["Survey"], plate_id=r["plateID"], plate_label=label, listed_UT=r["listed"][:16], check="UK Schmidt log", note=note,
                           minutes_from_log=f"{off:+.1f}", log_middle_UT=cal(mid), star_time_slip="yes" if slip else "no"))
        tally["south passed, but 4 minutes late"] += slip; tally["south passed"] += 1
# --- what changed in the list between 2008 and now, survey by survey
changes = {}
for r in rows:
    c = changes.setdefault((r["Survey"], r["telescope"]), dict(survey=r["Survey"], telescope=r["telescope"], photographs=0, unchanged=0, minutes_converted=0, date_changed=0, other_change=0)); c["photographs"] += 1
    a, b = r["UTobservation"][:16], r["listed"][:16]
    if a == b: c["unchanged"] += 1
    elif a[:10] != b[:10]: c["date_changed"] += 1
    else: c["minutes_converted" if a[11:13] == b[11:13] and abs(int(a[14:16]) * 0.6 - int(b[14:16])) <= 1 else "other_change"] += 1   # hundredths of an hour turned into minutes
for name, table in (("corrections.csv", corrections), ("passed.csv", passed), ("list_changes.csv", list(changes.values()))):
    with open(os.path.join(HERE, name), "w", newline="") as f:
        w = csv.DictWriter(f, table[0].keys()); w.writeheader(); w.writerows(table)
print(len(corrections), "corrections,", len(passed), "passed;", dict(tally)); print(Counter(c["survey"] for c in corrections))
