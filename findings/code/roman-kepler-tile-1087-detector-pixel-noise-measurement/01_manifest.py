import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import pandas as pd

# Frozen sample (RULES.md, 2026-12-14): CT1 prog=1087 rows sorted by start;
# epochs oct (<=2026-10-31) / nov (>=2026-11-01); per epoch 5 exposures at
# indices round(k*(N-1)/4), k=0..4; all 18 detectors each. No pixel values.
ALLDET = [f"wfi{i:02d}" for i in range(1, 19)]
d = pd.read_csv("work/transients/followup/CT1_third_roman_visits.csv", dtype={"exp": str})
d = d[d["prog"] == 1087].sort_values("start").reset_index(drop=True)
assert set(d["filt"].str.lower().unique()) == {"f146"}, d["filt"].unique()
rows = []
for tier, sel in (("oct", d[d["start"] <= "2026-10-31"]), ("nov", d[d["start"] >= "2026-11-01"])):
    sel = sel.reset_index(drop=True)
    n = len(sel)
    idx = sorted({round(k * (n - 1) / 4) for k in range(5)})
    assert len(idx) == 5, (tier, idx)
    print(tier, "N=", n, "indices", idx)
    for i in idx:
        r = sel.iloc[i]
        for det in ALLDET:
            rows.append(dict(prog=1087, filt="F146", tier=tier, date=str(r["start"])[:10], exp=str(r["exp"]),
                             start=r["start"], mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
                             det=det, epoch_index=int(i), epoch_n=int(n)))
out = pd.DataFrame(rows)
os.makedirs("work/muse_kepreadnoise", exist_ok=True)
out.to_csv("work/muse_kepreadnoise/sample.csv", index=False)
print(out.groupby(["tier", "exp", "exptime"]).size().reset_index(name="ndet").to_string(index=False))
print("total detector-exposures", len(out), "exposures", out.drop_duplicates(["exp"]).shape[0])
