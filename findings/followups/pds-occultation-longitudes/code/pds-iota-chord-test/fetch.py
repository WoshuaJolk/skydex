"""Read public archive products into the current scratch directory. Avoid overwriting existing inputs."""

from pathlib import Path
import hashlib, json, requests

for record in json.loads(Path(__file__).with_name("inputs.json").read_text()):
    target = Path(record["name"])
    if not target.exists():
        req = requests.get(record["url"], json=record.get("json"), timeout=180)
        req.raise_for_status()
        target.write_bytes(req.content)
    actual = hashlib.sha256(target.read_bytes()).hexdigest()
    print(
        target,
        (
            "matches"
            if actual == record["sha256"]
            else "WARNING, source bytes differ. Check the new release."
        ),
        actual,
    )
