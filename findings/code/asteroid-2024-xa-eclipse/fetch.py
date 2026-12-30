from pathlib import Path
import json, requests, hashlib, time

for row in json.load(open("sources.json")):
    p = Path(row["file"])
    if not p.exists():
        r = requests.get(row["url"], timeout=180)
        r.raise_for_status()
        p.write_bytes(r.content)
        time.sleep(1)
    if hashlib.sha256(p.read_bytes()).hexdigest() != row["sha256"]:
        print(p, "has changed, inspect before re-running")
