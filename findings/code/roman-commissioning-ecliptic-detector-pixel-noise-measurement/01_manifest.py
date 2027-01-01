import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import pandas as pd

# Frozen sample (RULES.md, 2026-12-14): groups (prog, filt, exptime); per group
# first OK exposure on earliest and latest dates; same exposure measured once.
# 1020 from exposures_1020.csv; 1083 from CT1 visit index. No pixel values.
SUBSET = ["wfi01","wfi04","wfi07","wfi10","wfi13","wfi16"]
ALLDET = [f"wfi{i:02d}" for i in range(1, 19)]
rows = []; notes = []

d1020 = pd.read_csv("data/index/exposures_1020.csv", dtype={"exp": str})
d1020 = d1020[d1020["quality"] == "OK"].copy()
d1020["prog"] = 1020
ct1 = pd.read_csv("work/transients/followup/CT1_third_roman_visits.csv", dtype={"exp": str})
d1083 = ct1[ct1["prog"] == 1083].copy()
d1083["filt"] = d1083["filt"].str.upper()
src = pd.concat([d1020[["prog","exp","filt","start","mjd_mid","exptime"]],
                 d1083[["prog","exp","filt","start","mjd_mid","exptime"]]], ignore_index=True)

for (prog, filt, exptime), gd in sorted(src.groupby(["prog","filt","exptime"])):
    gd = gd.sort_values("start").reset_index(drop=True)
    if str(filt).upper() == "PRISM":
        notes.append(f"{prog} {filt} {exptime}: PRISM excluded"); continue
    dates = sorted(gd["start"].str[:10].unique())
    picks = []
    for tier, dat in (("earliest", dates[0]), ("latest", dates[-1])):
        r = gd[gd["start"].str[:10] == dat].iloc[0]
        picks.append((tier, dat, str(r["exp"]), r))
    if picks[0][2] == picks[1][2]:
        picks = picks[:1]
        notes.append(f"{prog} {filt} {exptime}: single-date group, measured once ({picks[0][1]} {picks[0][2]})")
    for tier, dat, exp, r in picks:
        dets = ALLDET if tier == "earliest" else SUBSET
        for det in dets:
            rows.append(dict(prog=int(prog), filt=str(filt).upper(), tier=tier, date=dat, exp=exp,
                             start=r["start"], mjd_mid=float(r["mjd_mid"]), exptime=float(exptime), det=det))

out = pd.DataFrame(rows)
os.makedirs("work/muse_eclipticreadnoise", exist_ok=True)
out.to_csv("work/muse_eclipticreadnoise/sample.csv", index=False)
print(out.groupby(["prog","filt","exptime","tier","exp","date"]).size().reset_index(name="ndet").to_string(index=False))
print("total detector-exposures", len(out), "exposures", out.drop_duplicates(["prog","exp"]).shape[0],
      "groups", out.groupby(["prog","filt","exptime"]).ngroups)
for n in notes: print("NOTE", n)
