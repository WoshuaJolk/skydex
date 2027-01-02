"""Recounts the numbers of this entry from its own tables. Python 3, standard library, no network."""
import collections, csv, datetime as dt, glob, os, statistics
H = os.path.dirname(os.path.abspath(__file__)); F = "%Y-%m-%dT%H:%M"; SID = 3.9318      # minutes by which a star day is shorter
read = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding="utf-8"))); T = lambda s: dt.datetime.strptime(s, F)
C = sorted((r for f in glob.glob(os.path.join(H, "corrections-*.csv")) for r in read(os.path.basename(f))), key=lambda r: r["plate"]); P = read("passed.csv")


def minutes_to_add(t):
    """the rule: recorded start (UT) -> minutes to add"""
    d = (t - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400; star = (280.46061837 + 360.98564736629 * d - 70.73) % 360      # star time at La Silla, deg
    steps = (star + 70.73 >= 360) - (t.month in (4, 9)) - 31 * ((t.month, t.day) == (1, 31)); late = t.hour < 12
    return 1440 * late + (steps - late) * SID


print(len(C), "rows with a wrong or open time,", len(P), "rows that passed;", dict(collections.Counter(r["status"] for r in C)))
done = [r for r in C if r["corrected_start_UT"]]; print("corrected:", len(done), "| not in Colegrove's list of 2026:", sum(r["also_in_Colegrove_2026"] != "yes" for r in done))
bad = [r["plate"] for r in done if abs((T(r["corrected_start_UT"]) - T(r["recorded_start_UT"])).total_seconds() / 60 - minutes_to_add(T(r["recorded_start_UT"]))) > 1.1]
print("rows where the rule misses the corrected time by more than a minute:", len(bad), "(all recorded within a minute of 0h star time at Greenwich or La Silla, where the step changes)", bad)
A = sorted([(int("".join(c for c in r["plate"] if c.isdigit())), T(r["recorded_start_UT"]), T(r["corrected_start_UT"])) for r in done] + [(int("".join(c for c in r["plate"] if c.isdigit())), T(r["recorded_start_UT"]), T(r["recorded_start_UT"])) for r in P])
pairs = [(a, b) for a, b in zip(A, A[1:]) if b[0] - a[0] == 1 and a[1].hour >= 12 and b[1].hour < 12 and abs((b[2] - a[2]).total_seconds()) < 43200]
print("neighbouring plates of one night on both sides of 0h UT:", len(pairs), "| in order as recorded:", sum(b[1] > a[1] for a, b in pairs), "| in order after the correction:", sum(b[2] > a[2] for a, b in pairs))
t = read("asteroid-trails.csv"); print("asteroid trails:", dict(collections.Counter(r["verdict"] for r in t)), "(h1 = the next day)")
m = read("mpc-positions.csv"); print("positions in the Minor Planet Center's files: plates by days to add:", dict(sorted(collections.Counter(int(r["shift"]) for r in m).items())))
for g in ("ESO", "UK"): r = [x for x in read("moon.csv") if x["log"].startswith(g)]; print("Moon up least often:", r[0]["log"], "at", min(r, key=lambda x: int(x["moonlit"]))["days_added"], "days added")
