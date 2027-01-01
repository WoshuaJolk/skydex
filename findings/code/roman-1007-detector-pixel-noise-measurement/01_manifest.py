import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import pandas as pd

# Frozen sample (RULES.md, 2026-12-14): CT1 prog=1007 rows; per filter,
# repeat-1 (_0001) exposure of first visit (tier=first, all 18 detectors)
# and of last visit (tier=last, 6-detector subset). No pixel values.
SUBSET = ["wfi01","wfi04","wfi07","wfi10","wfi13","wfi16"]
ALLDET = [f"wfi{i:02d}" for i in range(1, 19)]
d = pd.read_csv("work/transients/followup/CT1_third_roman_visits.csv", dtype={"exp": str})
d = d[d["prog"] == 1007].sort_values("start").reset_index(drop=True)
rows = []; notes = []
for filt in sorted(d["filt"].unique()):
    fd = d[d["filt"] == filt]
    visits = []
    for visit, g in fd.groupby("visit", sort=False):
        g1 = g[g["exp"].str.endswith("_0001")]
        if len(g1) != 1:
            notes.append(f"{filt} {visit}: repeat1 rows={len(g1)}")
            continue
        visits.append(g1.iloc[0])
    visits = sorted(visits, key=lambda r: r["start"])
    print(filt, "visits with repeat1:", len(visits),
          "exptimes", sorted({float(v['exptime']) for v in visits}))
    for tier, v in (("first", visits[0]), ("last", visits[-1])):
        dets = ALLDET if tier == "first" else SUBSET
        for det in dets:
            rows.append(dict(prog=1007, filt=str(filt).upper(), tier=tier,
                             date=str(v["start"])[:10], exp=str(v["exp"]), visit=str(v["visit"]),
                             start=v["start"], mjd_mid=float(v["mjd_mid"]),
                             exptime=float(v["exptime"]), det=det))
out = pd.DataFrame(rows)
os.makedirs("work/muse_1007readnoise", exist_ok=True)
out.to_csv("work/muse_1007readnoise/sample.csv", index=False)
print(out.groupby(["filt","tier","exp","exptime"]).size().reset_index(name="ndet").to_string(index=False))
print("total detector-exposures", len(out), "exposures", out.drop_duplicates(["exp"]).shape[0])
for n in notes: print("NOTE", n)
