"""Recalculates the brightness numbers of the entry from light.csv. Python 3, nothing to install."""
import csv
import pathlib

HERE = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(HERE / "light.csv", encoding="utf-8")))
NAMES = {"1": "19 March 2004, first visit", "2": "19 March 2004, second visit", "3": "26 August 2004", "4": "27 August 2004"}


def middle(data, column, visits):
    # Not Python's module "statistics": that loads a module called "numbers" and would find this file.
    x = sorted(float(r[column]) for r in data if r["visit"] in visits)
    return (x[(len(x) - 1) // 2] + x[len(x) // 2]) / 2


def ratios(data, column):
    march = middle(data, column, "12")
    return [middle(data, column, v) / march for v in "34"]


print("1. Middle value of each visit, millijanskys")
for v, name in NAMES.items():
    print(f"   {name}: {middle(rows, 'flux_mjy', v):.2f} from {sum(r['visit'] == v for r in rows)} images")
print(f"   all eight images of March: {middle(rows, 'flux_mjy', '12'):.2f}")
a, b = ratios(rows, "flux_mjy")
print(f"2. August divided by March: {a:.2f} and {b:.2f}")


def left_out(column):
    return [x for i in range(len(rows)) for x in ratios(rows[:i] + rows[i + 1:], column)]


one = left_out("flux_mjy")
print(f"3. With any one image left out: {min(one):.3f} to {max(one):.3f}")
wide = one + left_out("flux_5arcsec") + left_out("flux_9arcsec")
print(f"4. The same, and with circles of 5 or 9 arcseconds: {min(wide):.2f} to {max(wide):.2f}")
x, y = middle(rows, "flux_mjy", "3"), middle(rows, "flux_mjy", "4")
print(f"5. Difference between the two August days: {100 * abs(x - y) / y:.1f} percent")
august = [r for r in rows if r["visit"] in "34"]
off = [r for r in august if float(r["brightest_pixel_offset_px"]) > 1]
print(f"6. Strict rule, brightest pixel within one pixel of the star: {len(august) - len(off)} of {len(august)} August images; "
      f"the other one: {off[0]['brightest_pixel_offset_px']} pixels")
