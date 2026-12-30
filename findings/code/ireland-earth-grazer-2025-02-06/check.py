"""Check the supplied derived measurements. This does not reprocess raw observations."""
import csv
from pathlib import Path
with Path(__file__).with_name("measurements.csv").open() as f:
    rows = list(csv.DictReader(f))
for r in rows:
    assert float(r["lo_before"]) < 0 < float(r["hi_before"])
    assert float(r["lo_after"]) < float(r["after"]) < float(r["hi_after"]) < 0
    print(r["gmn_id"], "change in 1/a (au^-1)", round(float(r["after"]) - float(r["before"]), 3))
