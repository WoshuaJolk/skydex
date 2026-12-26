#!/usr/bin/env python3
"""Gaia DR3 stars within 45 arcsec of each target that are bright enough to matter.

Usage: neighbours.py. Reads coords.json; writes neighbours.json. A neighbour can make a dip of
depth d in an aperture holding the target only if its flux is at least d times the target's:
for d = 0.023 that is at most 4.1 mag fainter, so the query goes to G = 16.
"""

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAP = "https://gea.esac.esa.int/tap-server/tap/async"


def query(q: str) -> list[dict]:
    form = {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "PHASE": "RUN", "QUERY": q}
    job = urllib.request.urlopen(TAP, data=urllib.parse.urlencode(form).encode(), timeout=300).geturl()
    for _ in range(120):
        phase = urllib.request.urlopen(job + "/phase", timeout=100).read().decode()
        if phase in ("COMPLETED", "ERROR", "ABORTED"):
            break
        time.sleep(5)
    if phase != "COMPLETED":
        raise SystemExit("Gaia TAP job " + phase)
    d = json.loads(urllib.request.urlopen(job + "/results/result", timeout=300).read())
    names = [c["name"] for c in d["metadata"]]
    return [dict(zip(names, row, strict=True)) for row in d["data"]]


out = {}
for tic, (ra, dec) in json.loads((HERE / "coords.json").read_text()).items():
    out[tic] = query(
        "select source_id, phot_g_mean_mag, phot_rp_mean_mag, ruwe, "
        f"3600*distance(point(ra,dec), point({ra},{dec})) as sep_arcsec from gaiadr3.gaia_source "
        f"where 1=contains(point(ra,dec), circle({ra},{dec},0.0125)) and phot_g_mean_mag<16 "
        "order by sep_arcsec"
    )
for rows in out.values():
    for row in rows:
        row["source_id"] = str(row["source_id"])
(HERE / "neighbours.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps(out))
