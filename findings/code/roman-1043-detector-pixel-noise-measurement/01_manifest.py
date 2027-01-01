import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import pandas as pd

# Frozen sample (RULES.md, 2026-12-14): CT1 prog=1043 rows sorted by start;
# epochs e0=2026-09-20, e1=2026-10-23, e2=2026-11-15 (sibling sel dates);
# filters F062/F158/F213; per (epoch,filter) first exposure by start;
# all 18 detectors each. No pixel values.
ALLDET = [f"wfi{i:02d}" for i in range(1, 19)]
EPOCHS = {"e0": "2026-09-20", "e1": "2026-10-23", "e2": "2026-11-15"}
FILTS = ["F062", "F158", "F213"]
d = pd.read_csv("work/transients/followup/CT1_third_roman_visits.csv", dtype={"exp": str})
d = d[d["prog"] == 1043].sort_values("start").reset_index(drop=True)
d["date"] = d["start"].str[:10]
d["filtu"] = d["filt"].str.upper()
rows = []
for tier, date in EPOCHS.items():
    for filt in FILTS:
        sel = d[(d["date"] == date) & (d["filtu"] == filt)]
        assert len(sel) >= 1, (tier, date, filt)
        r = sel.iloc[0]
        print(tier, date, filt, "n_in_CT1=", len(sel), "first=", r["exp"], r["start"], "exptime=", r["exptime"])
        for det in ALLDET:
            rows.append(dict(prog=1043, filt=filt, tier=tier, date=date, exp=str(r["exp"]),
                             start=r["start"], mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
                             det=det))
out = pd.DataFrame(rows)
os.makedirs("work/muse_1043readnoise", exist_ok=True)
out.to_csv("work/muse_1043readnoise/sample.csv", index=False)
print(out.groupby(["tier", "filt", "exp", "exptime"]).size().reset_index(name="ndet").to_string(index=False))
print("total detector-exposures", len(out), "exposures", out.drop_duplicates(["exp"]).shape[0])
assert len(out) == 162 and out.drop_duplicates(["exp"]).shape[0] == 9
