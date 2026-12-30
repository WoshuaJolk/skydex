"""Obtain archived research products from their public archive. Source hashes are for the authors' run."""

import json, hashlib, requests, zipfile, os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
for a in json.load(open("inputs.json")):
    p = Path(a["name"])
    if not p.exists():
        r = requests.get(a["url"], timeout=180)
        r.raise_for_status()
        if hashlib.sha256(r.content).hexdigest() != a["sha256"]:
            raise ValueError("Changed archive " + str(p))
        p.write_bytes(r.content)
for t, n in [
    ("times", "AsteroidTimes_2024Mar.psv"),
    ("all_events", "Asteroid_2024Mar.psv"),
]:
    z = zipfile.ZipFile("all.zip")
    Path(t).write_bytes(z.read(next(x for x in z.namelist() if x.endswith("/" + n))))
