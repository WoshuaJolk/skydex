import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Step-zero audit (counts only, no source flux inspected): are F213 epochs for
program 1043 present -- bucket census, local sibling compact caches, visit index,
Skydex --program 1043, kepcolvar/PLAN_BACKGROUND/progress-muse presence.
Scoped stop: if F213 is absent (0 bucket exposure-filters, or <3 distinct dates
in bucket/local/visit-index evidence) this script writes audit.json with
verdict ABSENT and the search stops there (no gates, no entry)."""
import sys, re, json, glob, time, collections, subprocess
sys.path.insert(0, "code")
import pandas as pd

W = "work/muse_1043colvar213"
os.makedirs(W, exist_ok=True)

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])

L = load1()
print(f"1-min load at audit start: {L:.2f}", flush=True)

out = dict(load_start=L)

# --- bucket census (counts by filter) ---
try:
    from s3util import ls
    _, keys = ls("roman/public/1043/L4/")
    pat = re.compile(r"roman/public/1043/L4/(r01043\d+_\d{4})_wfi(\d\d)_(f\d+)_cat\.parquet$")
    cnt = collections.Counter(); expfilt = collections.Counter()
    for k, m, s in keys:
        mm = pat.match(k)
        if mm:
            cnt[mm.group(3)] += 1
            expfilt[(mm.group(1), mm.group(3))] += 1
    ef = collections.Counter(f for (_, f) in expfilt)
    out["bucket"] = dict(n_cat_files=dict(cnt), n_exposure_filters=dict(ef))
    print("bucket exposure-filters:", dict(ef), flush=True)
except Exception as e:
    out["bucket"] = dict(error=repr(e)[:300])
    print("bucket census FAILED:", repr(e)[:300], flush=True)

# --- local sibling compact caches (meta counts + dates only) ---
def cache_audit(path):
    metas = []
    for f in sorted(glob.glob(f"{path}/*.meta.json")):
        try: metas.append(json.load(open(f)))
        except Exception: pass
    if not metas: return dict(n_meta=0, by_filter={}, dates_by_filter={})
    ex = pd.DataFrame(metas)
    ex["date"] = (pd.Timestamp("1858-11-17") + pd.to_timedelta(ex["mjd_mid"], unit="D")).dt.strftime("%Y-%m-%d")
    return dict(n_meta=int(len(ex)),
                by_filter={k: int(v) for k, v in ex.filt.value_counts().items()},
                dates_by_filter={k: int(v) for k, v in ex.groupby("filt").date.nunique().items()},
                dates_sorted=sorted(ex.date.unique().tolist()),
                nrows_by_filter={k: int(v) for k, v in ex.groupby("filt").nrows.sum().items()})

out["local_deepvar_f158_cache"] = cache_audit("work/muse_1043deepvar/cache/catcompact")
out["local_brightflux_f213_cache"] = cache_audit("work/muse_1043brightflux/cache/catcompact")
out["local_own_cache"] = cache_audit(f"{W}/cache/catcompact")
print("local deepvar:", out["local_deepvar_f158_cache"]["by_filter"], out["local_deepvar_f158_cache"].get("dates_by_filter"), flush=True)
print("local brightflux:", out["local_brightflux_f213_cache"]["by_filter"], out["local_brightflux_f213_cache"].get("dates_by_filter"), flush=True)

# --- visit index dates for 1043 F158/F213 ---
vi = {}
try:
    v = pd.read_csv("work/transients/followup/CT1_third_roman_visits.csv", usecols=["prog", "filt", "start"])
    v = v[v.prog == 1043]
    v["date"] = pd.to_datetime(v.start).dt.strftime("%Y-%m-%d")
    for f in ("f158", "f213"):
        s = v[v.filt == f]
        vi[f] = dict(n_rows=int(len(s)), n_dates=int(s.date.nunique()), dates=sorted(s.date.unique().tolist()))
except Exception as e:
    vi = dict(error=repr(e)[:300])
out["visit_index_1043"] = vi
print("visit index:", {k: v.get("n_dates") for k, v in vi.items() if isinstance(v, dict)}, flush=True)

# --- dedup presence checks ---
out["glob_kepcolvar"] = (glob.glob("code/muse_kepcolvar*") + glob.glob("work/muse_kepcolvar*")
                         + glob.glob("skydex/muse_kepcolvar*") + glob.glob("**/*kepcolvar*", recursive=True))
out["glob_plan_progress"] = glob.glob("**/PLAN_BACKGROUND.md", recursive=True) + glob.glob("**/progress-muse.md", recursive=True)
print("kepcolvar globs:", out["glob_kepcolvar"][:5], "plan/progress:", out["glob_plan_progress"], flush=True)

# --- Skydex program check ---
try:
    r = subprocess.run([sys.executable, "code/skydex/match.py", "--program", "1043"],
                       capture_output=True, text=True, timeout=180)
    out["skydex_program_1043"] = dict(rc=int(r.returncode), text=(r.stdout + r.stderr)[:4000])
    print("skydex --program 1043 rc", r.returncode, (r.stdout + r.stderr)[:500].replace("\n", " | "), flush=True)
except Exception as e:
    out["skydex_program_1043"] = dict(error=repr(e)[:300])

# --- verdict ---
b213 = 0
if isinstance(out.get("bucket"), dict):
    b213 = int(out["bucket"].get("n_exposure_filters", {}).get("f213", 0))
b158 = 0
if isinstance(out.get("bucket"), dict):
    b158 = int(out["bucket"].get("n_exposure_filters", {}).get("f158", 0))
d213_local = int(out["local_brightflux_f213_cache"].get("dates_by_filter", {}).get("f213", 0))
d158_local = int(out["local_deepvar_f158_cache"].get("dates_by_filter", {}).get("f158", 0))
d213_vi = int(vi.get("f213", {}).get("n_dates", 0)) if isinstance(vi.get("f213"), dict) else 0
d158_vi = int(vi.get("f158", {}).get("n_dates", 0)) if isinstance(vi.get("f158"), dict) else 0
present = (b213 >= 4 and b158 >= 4 and d213_local >= 3 and d158_local >= 3 and d213_vi >= 3)
out["verdict"] = "F213_PRESENT" if present else "F213_ABSENT_SCOPED_STOP"
out["audit_summary"] = dict(bucket_f158_expfilts=b158, bucket_f213_expfilts=b213,
                            local_f158_dates=d158_local, local_f213_dates=d213_local,
                            visitindex_f158_dates=d158_vi, visitindex_f213_dates=d213_vi)
json.dump(out, open(f"{W}/audit.json", "w"), indent=1)
print("VERDICT:", out["verdict"], out["audit_summary"], flush=True)
