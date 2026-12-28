"""Prints the numbers of this follow-up from prediction.csv (standard Python only)."""
import csv, pathlib

rows = list(csv.DictReader(open(pathlib.Path(__file__).with_name("prediction.csv"))))
blocks = sorted({int(r["block"]) for r in rows})
clocks = []
for r in rows:
    if r["clock"] not in clocks:
        clocks.append(r["clock"])
get = {(int(r["block"]), r["clock"]): r for r in rows}
print(len(blocks), "quarter hours,", len(clocks), "clocks")
middle = 8  # the quarter hour that holds the middle of the night
m = get[(middle, "ours")]
print("Our clock, middle of the night: BJD(TDB)", m["peak_bjd_tdb"], "=", m["peak_utc_at_telescope_2026-11-14"],
      "UTC at the telescope, 95% range +/-", m["range_95_percent_plus_minus_s"], "s")
print("\nThe drift of 13.5 s in the text is for the whole 3.5 hours; from the first to the last quarter hour it is 12.5 s.")
print("clock, seconds beside ours in the middle, 95% range, first to last quarter hour (s)")
for c in clocks:
    r = get[(middle, c)]
    first, last = (float(get[(b, c)]["seconds_beside_our_clock"]) for b in (blocks[0], blocks[-1]))
    print(f'{c:28s} {float(r["seconds_beside_our_clock"]):+6.1f}  +/- {r["range_95_percent_plus_minus_s"]:>5s}   {first:+6.1f} to {last:+6.1f}')
