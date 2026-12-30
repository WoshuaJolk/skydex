"""Rebuild initial sources from the source manifest."""

from pathlib import Path
from hashlib import sha256
import json, requests

for row in json.load(open("sources.json")):
    p = Path(row["filename"])
    if not p.exists():
        r = requests.get(row["url"], timeout=120)
        r.raise_for_status()
        if p.name == "hip-main":
            assert b'QUERY_STATUS" value="OK"' in r.content and len(r.content) > 1000000
        if p.name == "country.json":
            assert "features" in r.json()
        p.write_bytes(r.content)
    print(
        p,
        (
            "hash matches"
            if sha256(p.read_bytes()).hexdigest() == row["sha256"]
            else "different bytes, inspect possible data or serialization changes"
        ),
    )
