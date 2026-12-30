#!/usr/bin/env python3
import json
from pathlib import Path
here = Path(__file__).resolve().parent
m = json.loads((here / "measurements.json").read_text(encoding="utf-8"))
seps = [e["sep_interp_arcsec"] for e in m["epochs_compared"]]
assert len(seps) == 3 and all(s < 0.25 for s in seps), seps
print(f"OK: DTN0012 3/3 blind re-detections match interpolated parent positions within {min(seps):.3f}\"-{max(seps):.3f}\"")
