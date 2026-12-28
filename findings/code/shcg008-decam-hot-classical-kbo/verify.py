"""Checks that the page, positions.csv, the ADES file and orbit_and_checks.json of SHCG008 agree. Standard library only."""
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
lines = [x for x in (HERE / "shcg008_w84.psv").read_text().splitlines() if x and x[0] not in "#!"]
ades = [{k.strip(): v.strip() for k, v in r.items()} for r in csv.DictReader(lines, delimiter="|")]
used = [r for r in rows if r["used_in_fit"] == "True"]
sent = [r for r in rows if r["in_mpc_file"] == "True"]
orbit = checks["orbit"]

nights = sorted({r["utc_mid_exposure"][:10] for r in used})
assert (len(rows), len(used), len(sent), len(ades), len(nights)) == (37, 36, 22, 22, 14)
for r, a in zip(sent, ades):
    assert a["trkSub"] == "SHCG008" and a["remarks"].startswith(r["exposure"])
    assert abs(float(a["ra"]) - float(r["ra_deg"])) < 1e-6 and abs(float(a["dec"]) - float(r["dec_deg"])) < 1e-6
    assert a["obsTime"] == r["utc_mid_exposure"] + "Z"
misses = [float(r[k]) for r in used for k in ("miss_ra_arcsec", "miss_dec_arcsec")]
rms = math.sqrt(sum(x * x for x in misses) / len(misses))
assert abs(rms - orbit["rms_1d"]) < 1e-3 and orbit["n_obs"] == len(used)
arc = (datetime.fromisoformat(used[-1]["utc_mid_exposure"]) - datetime.fromisoformat(used[0]["utc_mid_exposure"])).total_seconds() / 86400
b, e = orbit["bary"], orbit["bary_sigma"]
for text in (f"a = {b['a']:.3f} ± {e['a']:.3f} au", f"e = {b['e']:.3f}", f"q {b['q']:.2f} au · Q {b['Q']:.2f} au", f"{b['period_yr']:.0f} years", f"{arc / 365.25:.1f} years, April 2014", f"{rms:.2f}″ RMS"):
    assert text in page, text
assert len(re.findall(r"^    - 24[56]\d{4}\.\d+$", page, re.M)) == len(used)
tests = list(csv.DictReader((HERE / "dynamics.csv").open()))
assert f"all {len(tests)} test orbits" in page and not any(t["resonances"] for t in tests)
print(f"OK: {len(used)} positions on {len(nights)} nights, arc {arc:.1f} d, RMS {rms:.3f} arcsec per axis, a {b['a']:.3f} au, i {b['i']:.2f} deg")
