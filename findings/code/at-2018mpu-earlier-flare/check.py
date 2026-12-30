"""Check the supplied derived measurements. This does not reprocess raw observations."""
import csv
from pathlib import Path
with Path(__file__).with_name("measurements.csv").open() as f:
    rows = list(csv.DictReader(f))
for r in rows:
    if r["band"]=="g" and int(float(r["mjd"])) in (56676,58437):
        total,quiet=float(r["total_uJy"]),float(r["quiet_uJy"])
        assert abs(total-quiet-float(r["extra_uJy"]))<0.11
        print(r["survey"],r["mjd"],"total / quiet",round(total/quiet,2))
