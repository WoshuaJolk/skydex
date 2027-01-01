import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Step-zero: bucket census for program 1043 L4 per-exposure catalogues by filter.
Authoritative for 'F062/F158/F213 as on disk'. Counts only."""
import sys, re, json, collections
sys.path.insert(0, "code")
from s3util import ls
_, keys = ls("roman/public/1043/L4/")
pat = re.compile(r"roman/public/1043/L4/(r01043\d+_\d{4})_wfi(\d\d)_(f\d+)_cat\.parquet$")
cnt = collections.Counter(); expfilt = collections.Counter(); sizes = {}
for k, m, s in keys:
    mm = pat.match(k)
    if mm:
        cnt[mm.group(3)] += 1
        expfilt[(mm.group(1), mm.group(3))] += 1
        sizes[mm.group(3)] = sizes.get(mm.group(3), 0) + s
ef = collections.Counter(f for (_, f) in expfilt)
out = dict(n_cat_files=dict(cnt), n_exposure_filters=dict(ef),
           mb_total={f: round(v/1e6, 1) for f, v in sizes.items()},
           target_filters=["f062", "f158", "f213"])
os.makedirs("work/muse_1043brightflux", exist_ok=True)
json.dump(out, open("work/muse_1043brightflux/bucket_census.json", "w"), indent=1)
print(json.dumps(out, indent=1))
