from pathlib import Path
import pandas as pd, numpy as np

c = Path(__file__).resolve().parent
p = pd.read_csv(
    c / "plates.csv",
    parse_dates=["scan_time", "dasch_start", "wfp_time"],
    date_format="mixed",
)
days = (
    p.scan_time - p.dasch_start - pd.to_timedelta(p.sec / 2, unit="s")
).dt.total_seconds() / 86400
assert np.allclose(days.round(), p.header_days)
assert (
    ((p.wfp_time - p.dasch_start).dt.total_seconds() / 86400)
    .round()
    .eq(p.offset_days)
    .all()
)
q = p[days.abs() >= 0.5]
assert len(p) == 91 and p.strict.sum() == 50 and q.strict.sum() == len(q) == 7
assert np.all(q.header_days == q.offset_days) and q.header_min.abs().max() < 2.2
j = pd.read_csv(c / "jackets.csv").merge(q, on="plate", validate="1:1")
assert len(j) == 7 and j.year.eq(j.dasch_start.dt.year).all()
b = p[p.plate.between("mf07368", "mf07391")]
assert (
    len(b) == 24 and b.offset_days.eq(4000).all() and b.header_days.eq(4000).sum() == 2
)
print(
    "Verified seven discrepant FITS dates, the 24-plate series and seven jacket years."
)
