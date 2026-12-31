"""Step 7. Put every check together into the tables that get published.

Writes  derived/corrections.csv   one row per proposed correction: confirmed by the plate's own envelope, or provisional
        derived/disputed.csv      flagged plates whose envelope, or a second measurement, contradicts the stars
        derived/early_codes.csv   plates from before 1910 that carry a 1 or 2 on file and look blue; not counted
        derived/passed.csv        the plates whose recorded colour agrees with the stars (blue, or not blue)
        derived/envelopes.csv     what every envelope says, with the plates that were mixed in as a control
        derived/star_check.csv    colour measured again from raw star brightnesses: the sample, and every plate without support from its envelope
        derived/damon_names.csv   Damon plates whose camera name (blue, yellow, red) disagrees with the stars; noted, not counted
        derived/chart_ac.csv      the AC camera, 1912-1919: date, colour from the stars, and how the plate is filed
        derived/results.json      every number quoted in the write-up
"""
import csv, gzip, json, math, re
from collections import Counter, defaultdict
from datetime import date
from compare import upper95
from plates import *
from rules import *

KNOWN = {"mc00796", "mc00827", "mc00897", "mc05116", "mc40483"}          # already found by Bloom (2026), from their envelopes
COLOUR = {"1": "yellow", "2": "red"}
FIRST_DIGIT = "1912-11-16"     # AC 13474, the first envelope with a clear raised digit. Until two weeks before, yellow plates carry a plain M and the word "Isoc."
FIRST_RUN = "1910-01-01"       # the first run of yellow plates in this search starts on 13 January 1910 (MC camera). Single ones are older, such as C 8356 (1895)
FILES = {"confirmed": "corrections.csv", "provisional": "corrections.csv", "disputed": "disputed.csv"}
# Found after the rules were frozen, so not part of claims A to C: filed plain blue, but the stars look ultraviolet. Envelopes read 2026-12-31.
EXTRA = {"j00763": ("L4g", "103a-O + UV filter"), "j01099": ("L4", ""), "j01100": ("L4g", ""), "j01679": ("L4is", ""), "j01699": ("L4g", "")}
SPOKEN = re.compile(r"(?i)isochromatic|\biso\b|\bscreen [A-F]\b|yellow filter")     # Harvard's own comment on the plate mentions a colour, filter or plate type
STAR_FILES = ["starfit_sample.csv", "starfit_disputed.csv", "starfit_provisional.csv", "starfit_damon.csv"]
OPEN = lambda name: csv.DictReader(open(DERIVED / name, encoding="utf-8"))


def word_colour(text):
    """The colour that words on an envelope name: 'yellow', 'red', or '' when they only say 'not plain blue'."""
    t = re.sub(r"\(IIa-O crossed out\)|focus as for blue", "", text)
    if re.search(r"(?i)no filter|without filter|no screen|\bpan\b|panchromatic counts|drive test", t): return ""
    if re.search(r"(?i)yel\.\.|yellow", t): return "yellow"
    if re.search(r"(?i)\bred\b|\+ R\b|R\.? filter|raised pencil 2", t): return "red"
    if re.search(r"(?i)\biso|\bisoc|\)oc\.|\)soc|\)c\. plate|\)late|\)te with|plate screen|eryth|103a-?D|IIa-?D|I-D|L1", t): return "yellow"
    if re.search(r"(?i)103a-?[EF]|IIa-?F|I-C", t): return "red"
    return ""


def digit_on(cls):
    """The colour digit in a class as written on an envelope: '1', '2', '1 or 2' (blotted, IR 7818) or ''.

    A crossed-out digit does not count (J 1251), nor does the 1 in a plate type (103a-F) or in a year."""
    m = re.search("1 or 2|[12]", re.sub(r".*crossed out.*|103a|/19\d\d", "", cls)); return m.group() if m else ""


def type_only(e):
    """Does the envelope name a plate type, such as 103a-E, and nothing else about colour: no digit, no colour word, no filter or screen?

    Such a plate may have been used without a filter. Then it takes blue light too, and its stars look yellow (J 1515, RH 16091)."""
    return not digit_on(e[1]) and not re.search(r"(?i)yel|\bred\b|filter|screen|scr\.|\+ ?[RY]\b", e[2])


def blue_code(cls, day):
    """Is this class, as written on an envelope, the plain code of a blue plate? The frozen rules decide, once the raised digit was in use."""
    return day >= FIRST_DIGIT and all(filed_as(part, day) == "blue" for part in re.sub(r"Plain |[*#.,]|\(.*", "", cls).split("+"))


def envelopes(at):
    """plate -> what its envelope says: (verdict, class as written, words, colour named).

    A verdict means the same for every plate, flagged or not: 'not blue', 'blue' or 'ultraviolet' when a word or a digit says so,
    'blue code' for the plain class of a blue plate, 'nothing' when there is neither."""
    out = {}
    words = {r["number"]: r for r in OPEN("envelope_words.csv")}; seen = {r["number"]: r for r in OPEN("envelope_reading.csv")}
    for k in OPEN("envelope_key.csv"):
        r, w = seen[k["number"]], words.get(k["number"], {"says": "nothing", "written": ""}); d = r["colour_digit"]
        if d in COLOUR and r["class_written"][0] != "T": out[k["plate"]] = ("not blue", r["class_written"], r["also_written"], COLOUR[d], k["group"])     # T1 is "two exposures, different fields"
        else: out[k["plate"]] = (w["says"], r["class_written"], w["written"], word_colour(w["written"]) if w["says"] == "not blue" else "", k["group"])
    say = {r["tile"]: r for r in OPEN("jacket_reading.csv")}
    for k in OPEN("jacket_key.csv"):
        r = say[k["tile"]]; late = r["later_look"].split(": ", 1); says, text = r["says"], r["colour_words"]
        if len(late) == 2: says, text = late
        d = digit_on(r["class_written"]) if says == "not blue" else ""
        out[k["plate"]] = ({"silent": "nothing"}.get(says, says), r["class_written"], text, COLOUR.get(d, "") if d else word_colour(text) if says == "not blue" else "", "sample " + k["group"])
    for r in OPEN("second_look.csv"):                                     # found when the plate number on every photo was checked
        if r["reading"]: e = out[r["plate"]]; out[r["plate"]] = (r["reading"], *(("", "") if r["reading"] == "other plate" else e[1:3]), "", e[4])
    return {p: ("blue code", *e[1:]) if e[0] == "nothing" and blue_code(e[1], at[p]["date"]) else e for p, e in out.items()}


def status(claim_, e, day):
    """The rules in PLAN.md, 'Changes after the freeze'."""
    if e is None: return "provisional", "no photo of the envelope"
    says, cls = e[:2]; blue = {"blue code": "has the plain code of a blue plate", "blue": "names a blue plate", "ultraviolet": "names an ultraviolet plate"}.get(says)
    if says == "other plate": return "provisional", ""
    if claim_ in "AB":
        if says == "not blue" or (says == "other colour" and "3" in cls): return "confirmed", ""
        if blue: return "disputed", f"the envelope {blue}"
    else:
        if blue: return "confirmed", ""
        if says == "not blue": return "disputed", "the envelope says yellow or red too"
        if says == "other colour": return "provisional", "the envelope's class is not the one on file"
    quiet = "the envelope gives no colour code" if day >= FIRST_DIGIT else "the envelope is from before the colour digit came into use"
    return "provisional", {"nothing": quiet, "doubtful": "a word on the envelope is hard to read"}.get(says, "")


def sureness(st, claim_, e, stars):
    """The 'uncertainty' column: what the envelope shows, and what comes from the stars."""
    if st != "confirmed": return "from the stars, without support from the envelope"
    says, _, _, named = e[:4]
    if claim_ == "C": return {"blue code": "the envelope has the plain code of a blue plate; the stars agree", "blue": "the envelope names a blue plate; the stars agree",
                              "ultraviolet": "the envelope names an ultraviolet plate; the stars only show that it is not yellow or red"}[says]
    if not named: return "the envelope says not blue; which colour, from the stars alone"
    if stars == named: return f"the envelope says {named}; the stars agree"
    return f"the envelope says {named}; the stars agree it is not blue, but {'do not settle which colour' if stars == 'yellow or red' else 'look ' + stars}"


def beside(at, r, camera, limit=2):
    """The plate another camera took beside this one: same number, at most a day apart, centres at most 2 degrees apart. Or None."""
    m = at.get(f"{camera}{int(r['number']):05d}")
    if not m or not m["date"] or abs((date.fromisoformat(m["date"]) - date.fromisoformat(r["date"])).days) > 1: return None
    (a, d), (b, e) = ([math.radians(float(x[k])) for k in ("ra", "dec")] for x in (r, m))
    return m if math.degrees(math.acos(min(1, math.sin(d) * math.sin(e) + math.cos(d) * math.cos(e) * math.cos(a - b)))) <= limit else None


def group_by(pairs):
    out = defaultdict(Counter)
    for a, b in pairs: out[a][b] += 1
    return out


def ranges(ns):
    """[1, 2, 3, 7] -> '1-3 7'"""
    out, ns = [], sorted(ns)
    for n in ns:
        if out and n == out[-1][1] + 1: out[-1][1] = n
        else: out.append([n, n])
    return " ".join(str(a) if a == b else f"{a}-{b}" for a, b in out)


def runs(rows, st, least=15):
    """Unbroken runs: plates of one camera, in number order, that are not blue and all filed as blue.

    One plate filed yellow or red ends the run. Blank and unreadable classes neither end nor lengthen it."""
    by, out = defaultdict(list), []
    for r in rows:
        if r["measured"] == "not blue": by[r["camera"]].append(r)
    for cam, v in by.items():
        cur = []
        for r in sorted(v, key=lambda r: int(r["number"])) + [None]:
            if r and r["claim"] == "A": cur.append(r)
            elif r is None or r["filed"] in ("yellow", "red"):
                if len(cur) >= least: out.append(dict(camera=cam, plates=len(cur), first=cur[0]["plate"], first_date=cur[0]["date"], last=cur[-1]["plate"], last_date=cur[-1]["date"], confirmed=sum(st[x["plate"]] == "confirmed" for x in cur)))
                cur = []
    return sorted(out, key=lambda x: -x["plates"])


def chart(rows):
    """One camera where the change is easy to see. Year with decimals, APASS colour term, three groups.

    AC 19632-19748 are dated January 1917 but numbered after December 1917: the year on file is one too early (reported
    before, in Skydex entry harvard-plate-dates-and-times). They are drawn in January 1918."""
    day = lambda r: r["date"].replace("1917-01", "1918-01") if 19600 <= int(r["number"]) <= 19790 else r["date"]
    names = {("blue", "blue"): "Filed blue, stars say blue", ("blue", "not blue"): "Filed blue, stars say yellow or red", ("yellow", "not blue"): "Filed yellow, stars say yellow or red"}
    pts = [dict(r, date=day(r), on_file="" if day(r) == r["date"] else r["date"]) for r in rows if r["camera"] == "ac" and "1912-10-01" <= r["date"] < "1920-01-01" and (r["filed"], r["measured"]) in names]
    year = lambda d: d.year + (d - date(d.year, 1, 1)).days / (date(d.year + 1, 1, 1) - date(d.year, 1, 1)).days
    with open(DERIVED / "chart_ac.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["plate", "date", "year", "colour_term", "filed_and_measured", "date_on_file_if_different"])
        for n in names: w.writerows([r["plate"], r["date"], f"{year(date.fromisoformat(r['date'])):.3f}", r["apass"], names[n], r["on_file"]] for r in pts if (r["filed"], r["measured"]) == n)
    month = defaultdict(lambda: [0, 0])
    for r in pts:
        if r["measured"] == "not blue": month[r["date"][:7]][r["filed"] == "blue"] += 1
    return {m: month[m] for m in sorted(month)}


def main():
    rows = list(csv.DictReader(gzip.open(DERIVED / "plates.csv.gz", "rt", encoding="utf-8"))); at = {r["plate"]: r for r in rows}
    env, check = envelopes(at), {r["plate"]: r for r in OPEN("recheck.csv")}
    stars = {r["plate"]: r for f in STAR_FILES for r in OPEN(f)}
    fit = lambda p: f"{stars[p]['k']}+-{stars[p]['err']} {stars[p]['says']}" if p in stars and stars[p]["k"] else ""
    ultraviolet = lambda r: num(r["apass"]) > 0.8 and num(r["atlas"]) > 1.4     # a separate group: nearly all filed L3 or L4. Used for notes only
    mates = {"mc": "md", "md": "mc", "ma": "mb", "mb": "ma"}; look = {r["plate"]: r["remark"] for r in OPEN("second_look.csv")}
    out, early = [], []
    for r in rows:
        if not r["claim"]: continue
        p, c, e = r["plate"], r["claim"], env.get(r["plate"]); st, why = status(c, e, r["date"]); notes = [x for x in (why, look.get(p)) if x]
        if stars.get(p, {}).get("says") == ("not blue" if c == "C" else "blue"):               # the second measurement decided against the first
            notes.insert(0 if st == "provisional" else 1, "the second measurement contradicts the first"); st = "disputed"
        if SPOKEN.search(check[p]["comment"]): notes.append(f"Harvard's comment on file: {check[p]['comment']}")
        stars_say = r["shade"] if c in "AB" else "blue"
        if st == "confirmed" and c in "AB" and {e[3], stars_say} == {"yellow", "red"} and type_only(e): e = (*e[:3], "", e[4]); notes.append("the envelope names a plate type but no filter")
        named = "" if not e or st != "confirmed" else e[3] if c in "AB" else "ultraviolet" if e[0] == "ultraviolet" else ""
        if c == "C" and ultraviolet(r): named = named or "blue or ultraviolet"; notes.append("the stars suggest ultraviolet or a special filter, not plain blue")
        if r["camera"] in NAMED: notes.append("the camera's name already gives the colour")
        if p in KNOWN: notes.append("already found by Bloom (2026)")
        if r["practice"] == "1": notes.append("practice field")
        if st == "disputed" and r["camera"] in mates:                                       # did the label belong to the plate beside it?
            m = beside(at, r, mates[r["camera"]])
            if m:
                if m["measured"] == "unclear": notes += [f"{m['plate']}, taken beside it, is unclear, but its ATLAS term leans to not blue"] * (r["measured"] == "blue" and num(m["atlas"]) < T_NOT)
                elif m["measured"] != r["measured"]: notes.append(f"{m['plate']}, taken beside it, fits this label")
        out.append({"plate": p, "archive": "DASCH DR7", "date": r["date"], "recorded_class": r["filed_class"], "recorded_colour": {"none": "none"}.get(r["filed"], r["filed"]), "read_on": check[p]["read_on"],
                    "corrected_colour": named or stars_say, "uncertainty": sureness(st, c, e, stars_say), "status": st, "envelope_class": e[1] if e else "", "envelope_words": e[2] if e else "",
                    "stars_colour": stars_say, "apass_term": r["apass"], "atlas_term": r["atlas"],
                    "star_check": fit(p), "claim": c, "note": "; ".join(notes)})
        if c == "C" and r["date"] < FIRST_RUN:                        # listed apart: from long before the first run of yellow plates
            early.append(dict(out.pop(), uncertainty="the digit on file may not have meant a colour this early", status="not counted"))
    assert all(x["date"] for x in out + early) and {r["plate"] for r in rows if r["filed"] == "blue" and ultraviolet(r)} == set(EXTRA)
    for name, part in (("corrections.csv", [x for x in out if x["status"] != "disputed"]), ("disputed.csv", [x for x in out if x["status"] == "disputed"]), ("early_codes.csv", early)):
        with open(DERIVED / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, list(out[0]), lineterminator="\n"); w.writeheader(); w.writerows(part)
    order = {r["plate"]: i for i, r in enumerate(rows)}; before = {x["plate"] for x in early}

    # plates that passed: the colour on file (class, or the camera's name if there is no class) agrees with the stars
    good = defaultdict(list)
    for r in rows:
        said = r["filed"] if r["filed"] in ("blue", "yellow", "red") else NAMED.get(r["camera"]) if r["filed"] == "none" else None
        if said and r["measured"] == ("blue" if said == "blue" else "not blue") and r["plate"] not in EXTRA: good[r["camera"], said].append(int(r["number"]))
    with open(DERIVED / "passed.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["camera", "recorded_colour", "plates", "plate_numbers"]); w.writerows([a, b, len(n), ranges(n)] for (a, b), n in sorted(good.items()))

    R = {"flagged": len(out) + len(early), "before 1910, not counted": len(early), "counted": len(out), "status": dict(Counter(x["status"] for x in out)), "read on": sorted({x["read_on"] for x in out}), "passed": sum(map(len, good.values()))}
    R["claim x status"] = {c: dict(Counter(x["status"] for x in out if x["claim"] == c)) for c in "ABC"}
    R["claim A without named cameras"] = dict(Counter(x["status"] for x in out if x["claim"] == "A" and split_id(x["plate"])[0] not in NAMED))
    R["what a confirmed row rests on"] = {f"{c}: {k}": n for c in "ABC" for k, n in Counter(x["uncertainty"] for x in out if x["status"] == "confirmed" and x["claim"] == c).most_common()}
    R["provisional and disputed: why"] = {f"{st}, {c}: {k}": n for (st, c, k), n in sorted(Counter((x["status"], x["claim"], "photo shows another plate's envelope" if x["note"].startswith("the photo on file shows") else x["note"].split("; ")[0] or "-") for x in out if x["status"] != "confirmed").items())}
    R["confirmed: recorded -> corrected"] = {f"{a} -> {b}": n for (a, b), n in Counter((x["recorded_colour"], x["corrected_colour"]) for x in out if x["status"] == "confirmed").most_common()}
    g = defaultdict(Counter)
    for p, e in env.items(): g["before 1910" if p in before else e[4]][e[0]] += 1
    R["envelopes, by group"] = {k: dict(v) for k, v in sorted(g.items())}
    digit = {p for p, e in env.items() if e[0] == "not blue" and digit_on(e[1])}
    both = [(env[p][3] or "blotted", at[p]["shade"]) for p in digit if at[p]["claim"] in ("A", "B")]
    R["confirmed: how the envelope gives the colour"] = {f"{c}, {k}": n for (c, k), n in sorted(Counter((x["claim"], "digit in the class" if x["plate"] in digit else "words only" if x["envelope_words"] else "class 3") for x in out if x["status"] == "confirmed" and x["claim"] in "AB").items())}
    R["class digit on the envelope x colour from the stars"] = {f"{a}, stars {b}": n for (a, b), n in Counter(both).most_common()}
    d = [e for p, e in env.items() if e[4] in ("decoy A", "sample partner")]; k = sum(e[0] == "not blue" for e in d); R["controls filed and measured blue whose envelope says not blue"] = {"found": k, "of": len(d), "upper95": round(upper95(k, len(d)), 4)}
    R["envelopes read"] = {"all": len(env), "of flagged plates": sum(bool(at[p]["claim"]) for p in env), "of controls": sum(not at[p]["claim"] for p in env), "photo shows another plate's envelope": sum(e[0] == "other plate" for e in env.values())}
    flagged = {x["plate"]: x for x in out + early}; picked = {r["plate"] for r in OPEN("jacket_key.csv")}; sort = {"A": "filed blue", "B": "no colour on file", "C": "filed yellow or red"}
    now = lambda p: "looks ultraviolet" if ultraviolet(at[p]) else "before 1910, not counted" if p in before else f"{flagged[p]['status']}, first measured {'blue' if flagged[p]['stars_colour'] == 'blue' else 'not blue'}"
    groups = [("starfit_sample.csv", lambda p: "" if p not in picked else "blind sample, before 1910" if p in before else f"blind sample, {sort[flagged[p]['claim']]}" if p in flagged else "blind sample, control"),
              ("starfit_disputed.csv", now), ("starfit_provisional.csv", now),
              ("starfit_damon.csv", lambda p: "camera named blue, flagged" if NAMED.get(split_id(p)[0]) == "blue" and at[p]["measured"] == "not blue" else "neighbour of a flagged Damon plate")]
    fits = [dict(r, group=g(r["plate"])) for f, g in groups for r in OPEN(f) if g(r["plate"])]
    with open(DERIVED / "star_check.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["plate", "group", "stars", "k", "err", "says", "leans"], extrasaction="ignore", lineterminator="\n"); w.writeheader(); w.writerows(fits)
    R["check 4, uncertain only because of 40 to 99 stars: which way they lean"] = {g: dict(v) for g, v in group_by((r["group"], r["leans"]) for r in fits if r["says"] == "uncertain" and int(r["stars"]) < 100 and r["leans"] != "uncertain").items()}
    R["check 4, colour measured again from raw brightnesses"] = {g: dict(v) for g, v in group_by((r["group"], r["says"]) for r in fits).items()}
    label = {"A": "claim A", "B": "claim B", "C": "claim C", "early": "before 1910, not counted", "decoy A": "control, filed and measured blue", "decoy C": "control, filed and measured yellow", "partner": "control, filed and measured blue"}
    with open(DERIVED / "envelopes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["plate", "group", "reading", "class_written", "words", "says"])
        w.writerows([p, label["early" if p in before else e[4].removeprefix("sample ")], "first sample" if e[4].startswith("sample") else "full", e[1], e[2], e[0]] for p, e in sorted(env.items(), key=lambda t: order[t[0]]))
    R["disputed with a partner that fits the label"] = sum("fits this label" in x["note"] for x in out)
    first = lambda x: "blue" if x["stars_colour"] == "blue" else "not blue"; view = lambda s, x: "agrees" if s["says"] == first(x) else "contradicts" if s["says"] in ("blue", "not blue") else "too few stars" if s["says"] == "too few stars" else "leans the same way" if s["leans"] == first(x) else "cannot decide"
    R["second measurement of flagged plates, by status"] = {f"{st}, {c}": dict(Counter(view(stars[x["plate"]], x) if x["plate"] in stars else "not measured" for x in out if (x["status"], x["claim"]) == (st, c))) for st in ("confirmed", "provisional", "disputed") for c in "ABC"}
    R["Harvard's own comment mentions a colour, filter or plate type"] = {x["plate"]: f"{x['status']}: {check[x['plate']]['comment']}" for x in out if SPOKEN.search(check[x["plate"]]["comment"])}
    R["plates that look ultraviolet, by recorded colour"] = dict(Counter(r["filed"] for r in rows if ultraviolet(r)))
    R["rows in corrections.csv"] = len(out) - R["status"]["disputed"]
    R["unbroken runs of not-blue plates all filed blue"] = runs(rows, {x["plate"]: x["status"] for x in out})
    R["AC camera, plates that look yellow or red, per month: [filed yellow, filed blue]"] = chart(rows)
    # MD plates filed yellow or red that look blue: what does the MC plate exposed beside them look like? And beside MD plates filed blue that look blue?
    mc = lambda r: (beside(at, r, "mc") or {"measured": "no such plate"})["measured"]
    md = [r for r in rows if r["camera"] == "md" and r["date"]]
    R["MC plate beside an MD plate filed yellow or red that looks blue"] = dict(Counter(mc(r) for r in md if r["claim"] == "C"))
    spell = [r for r in md if r["filed"] in ("yellow", "red") and "1913-01-21" <= r["date"] <= "1913-06-15"]; wrong_ = [r for r in spell if r["claim"] == "C"]; st_of = {x["plate"]: x["status"] for x in out}
    R["MD plates filed yellow or red, 21 January to 15 June 1913"] = {"all": len(spell), "stars": dict(Counter(r["measured"] for r in spell)), "status of the blue ones": dict(Counter(st_of[r["plate"]] for r in wrong_)), "MC plate beside the blue ones": dict(Counter(map(mc, wrong_)))}
    R["MC plate beside an MD plate filed blue that looks blue, 1912 to 1916"] = dict(Counter(mc(r) for r in md if r["filed"] == r["measured"] == "blue" and "1912" <= r["date"] < "1917"))

    odd = [r for r in rows if r["camera"] in NAMED and r["measured"] == ("not blue" if NAMED[r["camera"]] == "blue" else "blue")]
    with open(DERIVED / "damon_names.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["plate", "date", "colour_in_camera_name", "recorded_class", "stars_colour", "apass_term", "atlas_term", "star_check", "sister_plates_same_night_and_number"])
        for r in odd:
            sisters = [q for c in NAMED if c[1] == r["camera"][1] and c != r["camera"] for q in [f"{c}{int(r['number']):05d}"] if q in at and at[q]["date"] == r["date"]]
            w.writerow([r["plate"], r["date"], NAMED[r["camera"]], r["filed_class"], r["shade"] or "blue", r["apass"], r["atlas"], fit(r["plate"]), "; ".join(f"{q} measures {at[q]['shade'] or at[q]['measured']}" for q in sisters)])
    R["Damon plates whose camera name disagrees with the stars"] = len(odd)

    # where every measured plate went
    said = lambda r: NAMED.get(r["camera"], "none") if r["filed"] == "none" else r["filed"]
    group = lambda r: ("colour" if said(r) in ("yellow", "red") else said(r) if said(r) in ("blue", "none") else "other", r["measured"])
    n = Counter(map(group, rows)); right, wrong = n["colour", "not blue"], n["blue", "not blue"] + n["none", "not blue"]
    coded = lambda c, *keep: [r for r in rows if r["filed"] == c and (not keep or r["practice"] == "0")]
    R["plates filed yellow or red, outside the practice field: what the stars say"] = {c: dict(Counter(r["measured"] for r in coded(c, 1))) for c in ("yellow", "red")}
    R["plates filed yellow or red: what the stars say"] = {c: dict(Counter(r["measured"] for r in coded(c))) for c in ("yellow", "red")}
    R["confirmed, plate type without a filter: colour from the stars"] = sum("a plate type but no filter" in x["note"] for x in out)
    R["passed, but the stars lean to the other of yellow and red"] = {"filed yellow, look red": sum(r["shade"] == "red" for r in coded("yellow")), "filed red, look yellow": sum(r["shade"] == "yellow" for r in coded("red")), "of": sum(r["measured"] == "not blue" for c in ("yellow", "red") for r in coded(c))}
    R["passed on the camera's name, no class on file"] = sum(r["filed"] == "none" and r["camera"] in NAMED and r["measured"] == ("blue" if NAMED[r["camera"]] == "blue" else "not blue") for r in rows)
    R["every measured plate"] = {"total": len(rows), "passed": R["passed"], "corrected": R["rows in corrections.csv"], "disputed": R["status"]["disputed"], "colour digit on file from before 1910 (not counted)": len(early), "filed blue, look ultraviolet (noted, not counted)": len(EXTRA),
        "colour on file, or none, but the stars are unclear": sum(n[a, "unclear"] for a in ("blue", "colour", "none")), "no colour on file, stars say blue (left alone)": n["none", "blue"],
        "spectra, tests, special filters and other codes, and plates missing from the plate list (not tested)": sum(v for (a, _), v in n.items() if a == "other"),
        "no class, and the Damon camera's name disagrees with the stars (noted, not counted)": sum(r["filed"] == "none" and r["camera"] in NAMED and r["measured"] == ("not blue" if NAMED[r["camera"]] == "blue" else "blue") for r in rows)}
    assert sum(list(R["every measured plate"].values())[1:]) == len(rows)
    R["plates missing from the plate list"] = {"all": sum(r["filed"] == "not listed" for r in rows), "stars": dict(Counter(r["measured"] for r in rows if r["filed"] == "not listed"))}
    late = sum(r["claim"] == "C" for r in rows) - len(early); sure = sum(r["measured"] == "not blue" for c in ("yellow", "red") for r in coded(c))
    R["share, of the plates the stars could decide"] = {"measure yellow or red, not marked so": round(wrong / (wrong + right), 4), "marked yellow or red by their class, measure blue (without the plates from before 1910)": round(late / (late + sure), 4)}
    json.dump(R, open(DERIVED / "results.json", "w", newline="\n"), indent=1); print(json.dumps(R, indent=1))


if __name__ == "__main__":
    main()
