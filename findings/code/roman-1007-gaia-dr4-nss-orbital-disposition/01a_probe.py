import os, sys
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""Schema probe ONLY (Amendment A1 mechanics): canary + TAP_SCHEMA table names
containing 'nss' in gaiadr4 + TOP1 row of each candidate + gaia_source TOP1.
No box counts, no survivors looked at."""
sys.path.insert(0, "code/muse_1007nss")
from common import tap, Logger, W
os.makedirs(W, exist_ok=True)
L = Logger(f"{W}/gaia_queries.log")
out = []
def rec(s):
    out.append(s); L(s); open(f"{W}/nss_schema.txt", "w").write("\n".join(out) + "\n")

df, base = tap("SELECT TOP 3 source_id FROM gaiadr4.vari_rrlyrae", L)
rec(f"canary vari_rrlyrae rows={len(df)} base={base}")
csid = int(df.source_id.iloc[0])
g1, _ = tap(f"SELECT TOP 1 * FROM gaiadr4.gaia_source WHERE source_id = {csid}", L)
rec(f"gaia_source columns: {list(g1.columns)}")
rec(f"gaia_source canary row source_id={csid}")

for q, tag in [
    ("SELECT table_name, schema_name FROM tap_schema.tables WHERE table_name LIKE '%nss%'", "tables_like_nss"),
    ("SELECT table_name FROM tap_schema.tables WHERE schema_name = 'gaiadr4' AND table_name LIKE '%binary%'", "tables_binary"),
]:
    try:
        t, _ = tap(q, L); rec(f"{tag} n={len(t)}\n{t.to_string(index=False)}")
    except Exception as e:
        rec(f"{tag} FAIL {e!r:.200}")

# candidate tables: schema-driven (A2 trim) — main table from the TAP_SCHEMA list above
cands = ["gaiadr4.nss_two_body_orbit"]
for tab in cands:
    try:
        t, _ = tap(f"SELECT TOP 1 * FROM {tab}", L)
        rec(f"{tab} TOP1 columns={list(t.columns)} nrows={len(t)}")
        if len(t): rec("  sample: " + "; ".join(f"{c}={t.iloc[0][c]}" for c in t.columns))
    except Exception as e:
        rec(f"{tab} FAIL {e!r:.200}")
print("probe done")
