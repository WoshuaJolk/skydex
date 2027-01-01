"""Checks that the page, positions.csv, the ADES file, dynamics.csv and orbit_and_checks.json of SHCG009 agree. Standard library only."""
import csv
import json
import math
import re
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "positions.csv").open()))
checks = json.loads((HERE / "orbit_and_checks.json").read_text())
page = (HERE.parents[1] / f"{HERE.name}.md").read_text()
ades, key = [], None
for line in (HERE / "shcg009.psv").read_text().splitlines():
    if line and line[0] not in "#!":
        cells = [c.strip() for c in line.split("|")]
        if cells[0] == "trkSub":
            key = cells
        else:
            ades.append(dict(zip(key, cells)))
used = [r for r in rows if r["used_in_fit"] == "True"]
new = [r for r in used if r["measured_by"] == "Ba Cong Vu"]
nights = sorted({r["utc_mid_exposure"][:10] for r in used})
assert (len(used), len(new), len(ades), len(nights)) == (17, 8, 8, 7)
for r, a in zip(new, ades):
    assert a["trkSub"] == "SHCG009" and a["stn"] == r["site"] and a["obsTime"] == r["utc_mid_exposure"] + "Z"
    assert abs(float(a["ra"]) - float(r["ra_deg"])) < 1e-6 and abs(float(a["dec"]) - float(r["dec_deg"])) < 1e-6
orbit = checks["orbit"]
misses = [float(r[k]) for r in used for k in ("miss_east_arcsec", "miss_north_arcsec")]
chi2 = sum((float(r[k]) / float(r["rms_arcsec"])) ** 2 for r in used for k in ("miss_east_arcsec", "miss_north_arcsec"))
rms = math.sqrt(sum(x * x for x in misses) / len(misses))
assert abs(rms - orbit["rms_all"]) < 1e-3 and abs(chi2 - orbit["chi2"]) < 0.5, (rms, chi2)
days = [(datetime.fromisoformat(used[-1]["utc_mid_exposure"]) - datetime.fromisoformat(used[0]["utc_mid_exposure"])).total_seconds() / 86400]
b, e = orbit["barycentric"], orbit["barycentric_sigma"]
tests = list(csv.DictReader((HERE / "dynamics.csv").open()))
move = [float(t["a_max_au"]) - float(t["a_min_au"]) for t in tests]
assert max(move) < 1 and not any(t["resonances"] for t in tests) and abs(float(tests[0]["a_start_au"]) - b["a"]) < 0.001
qs = (min(float(t["q_min_au"]) for t in tests), max(float(t["q_max_au"]) for t in tests))
light = checks["brightness"]
for text in (f"a = {b['a']:.2f} ± {e['a']:.2f} au", f"e = {b['e']:.3f}", f"i = {b['i']:.1f}°", f"q {b['q']:.2f} ± {e['q']:.2f} au · Q {b['Q']:.2f} ± {e['Q']:.2f} au", f"{b['P']:.0f} years", f"{days[0] / 365.25:.1f} years, January 2019",
             f"{rms:.2f}″ RMS", f"{len(tests)} test orbits", f"between {qs[0]:.1f} and {qs[1]:.1f} au", f"g {light['g'][0]:.1f}, r {light['r'][0]:.1f}, i {light['i'][0]:.1f}"):
    assert text in page, text
for year, rows_ in (("2020", "January–February 2020"), ("2022", "March 2022, DECam")):
    t = checks["season_tests"][year]
    line = next(x for x in page.splitlines() if x.startswith("| " + rows_))
    assert f"{t['joint_snr']:.1f} " in line and f"{100 * t['simulated_found'] / t['simulated']:.0f}%" in line and f"{t['flux_over_expected']:.2f} " in line and t["random_as_strong"] == 0, line
assert len(re.findall(r"^    - 24[56]\d{4}\.\d+$", page, re.M)) == len(used)
print(f"OK: {len(used)} positions on {len(nights)} nights, arc {days[0]:.1f} d, RMS {rms:.3f} arcsec per axis, chi2 {chi2:.1f}, a {b['a']:.3f} au, i {b['i']:.2f} deg")
