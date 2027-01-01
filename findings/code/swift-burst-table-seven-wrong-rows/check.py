"""Recomputes every number in the entry from the attached tables. Python standard library only, one second.
scan_table.py makes all_times.csv, sample60.csv and far_positions.csv from the public files."""
import csv, math, re
from pathlib import Path
H = Path(__file__).parent
read = lambda n: list(csv.DictReader(open(H / n, encoding="utf8")))
bad = []


def say(text, got, want, tol=0):
    ok = abs(got - want) <= tol
    print(("ok   " if ok else "WRONG"), text, round(got, 4), "" if ok else f"(text says {want})")
    if not ok:
        bad.append(text)


def sec(t):
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def gap(a, b):
    d = abs(sec(a) - sec(b))
    return min(d, 86400 - d)


def late(a, b):              # both times on the burst's date
    return abs(sec(a) - sec(b))


def angle(text, hours=False):
    if ":" not in text:
        return float(text)
    a = [abs(float(x)) for x in text.split(":")]
    return (-1 if text.strip().startswith("-") else 1) * (a[0] + a[1] / 60 + a[2] / 3600) * (15 if hours else 1)


def sep(a, b):
    r1, d1, r2, d2 = (math.radians(x) for x in (*a, *b))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((r2 - r1) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h)))


pair = lambda s: tuple(float(x) for x in s.split())

# 1. The seven rows
rows = read("seven_rows.csv")
other = read("other_sources.csv")
get = lambda b, c: next(r for r in rows if r["burst"] == "GRB " + b and r["cell"] == c)
say("rows", len({r["burst"] for r in rows}), 7)
say("cells", len(rows), 8)
say("wrong times", sum(r["cell"] == "time" for r in rows), 5)
say("wrong positions", sum(r["cell"] == "position" for r in rows), 2)
say("cells with the value of another burst", sum(r["wrong_value_from"].startswith("GRB") for r in rows), 6)
say("bursts among them", len({r["burst"] for r in rows if r["wrong_value_from"].startswith("GRB")}), 5)
say("HEASARC copy has the same values", sum(r["heasarc_swiftgrbba_value"] == r["table_value"] for r in rows), 8)
for b, want in (("130606B", 40042.3), ("190531B", 45661.1), ("241229B", 9410), ("220511A", 360.1), ("081203B", 309)):
    r = get(b, "time")
    say(f"{b} time error (s)", late(r["table_value"], r["circular_value"]), want, 0.05)
say("130606B, hours", gap("00:48:11.32", "11:55:33.63") / 3600, 11.12, 0.005)
say("190531B, hours", late("07:29:11", "20:10:12.14") / 3600, 12.68, 0.005)
say("241229B, hours", 9410 / 3600, 2.61, 0.005)
z = [r["value"] for r in other if r["burst"] == "GRB 081203B"]
say("081203B, largest time error (s)", max(gap("13:57:11", t) for t in z), 361, 0.5)
say("081203B, earliest start before the start of the turn (s)", max(gap("13:52:02", t) for t in z), 52, 0.5)
for b, want, x in (("130606B", 66.7, 66.7), ("250317B", 46.4, 46.4)):
    r = get(b, "position")
    say(f"{b} from the detecting instrument (deg)", sep(pair(r["table_value"]), pair(r["circular_value"])), want, 0.06)
    o = next(q for q in other if q["burst"] == "GRB " + b and q["cell"] == "position")
    say(f"{b} from the XRT position (deg)", sep(pair(r["table_value"]), pair(o["value"])), x, 0.06)
say("100316D redshift ratio", 0.059 / 0.014, 4.2, 0.05)
for o in other:                          # every other source supports the corrected value, not the table
    if o["cell"] == "time":
        r = get(o["burst"][4:], "time")
        say(f"{o['burst']} {o['source']} nearer the corrected time",
            gap(o["value"], r["circular_value"]) < 60 < gap(o["value"], r["table_value"]), True)
L = read("later_redshifts.csv")
say("redshifts replaced by a later circular", sum(abs(float(r["table_value"]) - float(r["later_value"])) > 0.01 and int(r["later_circular"]) > int(r["table_circular"]) for r in L), 2)

# 2. Sixty rows drawn at random
S = read("sample60.csv")
near = [min(gap(r["table_time"], q.split("=")[1]) for q in r["readings"].split()) for r in S]
say("random rows", len(S), 60)
say("times that agree within 120 s", sum(n <= 120 for n in near), 60)
say("largest time difference (s)", max(near), 1, 1)


def flagged(t, readings):
    g = [gap(t, q.split("=")[1]) <= 120 for q in readings.split()]
    return sum(g) == 0 or sum(g) < len(g) / 2


say("random rows flagged", sum(flagged(r["table_time"], r["readings"]) for r in S), 0)
say("swapped times flagged", sum(flagged(r["next_row_time"], r["readings"]) for r in S), 59)
P = []
for r in S:
    try:
        P.append(sep((angle(r["table_bat_ra"], True), angle(r["table_bat_dec"])), (angle(r["table_xrt_ra"], True), angle(r["table_xrt_dec"]))))
    except ValueError:
        pass
say("rows with two positions", len(P), 51)
say("within 1 degree", sum(p < 1 for p in P), 48)
Z = [(re.findall(r"\d+\.\d+", r["table_redshift"]), r["circular_redshifts"]) for r in S]
Z = [(float(a[0]), [float(q.split("=")[1]) for q in b.split()]) for a, b in Z if a and b]
say("redshifts compared", len(Z), 15)
say("within 0.01", sum(min(abs(a - q) for q in b) <= 0.01 for a, b in Z), 14)

# 3. Every row
A = read("all_times.csv")
say("rows in the table", len(A), 2046)
T = [r for r in A if re.match(r"\d+:\d+:\d+", r["table_time"])]
say("rows with a time", len(T), 2035)
no = [r["burst"] for r in T if not r["time_in_it"] or gap(r["table_time"], r["time_in_it"]) > 5]
say("no circular within 5 s", len(no), 10)
say("of these, our wrong times", len({"130606B", "190531B", "241229B", "081203B"} & set(no)), 4)
turn = {"090418B": "9159", "090306B": "8944", "090118": "8825", "081211B": "8661", "081025": "8409"}   # circulars that give the start of the turn
say("other slew bursts listed with the start of the turn", sum(turn.get(r["burst"]) == r["nearest_circular"] and gap(r["table_time"], r["time_in_it"]) == 0 for r in T), 5)
F = read("far_positions.csv")
for r in F:
    r["d"] = sep((angle(r["table_bat_ra"], True), angle(r["table_bat_dec"])), (angle(r["table_xrt_ra"], True), angle(r["table_xrt_dec"])))
say("rows with positions over 1 degree apart", sum(r["d"] > 1 for r in F), 55)
say("of these, position not in a circular on that burst", sum(not r["circular_with_bat_position"] for r in F), 2)
say("largest of the other 53 (deg)", max(r["d"] for r in F if r["circular_with_bat_position"]), 15.5, 0.05)

# 4. The chart
with open(H / "chart.csv", newline="", encoding="utf8") as f:
    C = list(csv.DictReader(f))
year = lambda b: 2000 + int(b[:2]) + (int(b[2:4]) - 0.5) / 12
want = [(year(r["burst"]), max(1, n)) for r, n in zip(S, near)]
want += [(year(r["burst"][4:]), late(r["table_value"], r["circular_value"])) for r in rows if r["cell"] == "time"]
say("chart points", len(C), 65)
say("chart points that match", sum(abs(float(c["year"]) - a) < 0.01 and abs(float(c["seconds"]) - b) < 0.01 for c, (a, b) in zip(C, want)), 65)
print("FAILED: " + "; ".join(bad) if bad else "All numbers agree.")
raise SystemExit(bool(bad))
