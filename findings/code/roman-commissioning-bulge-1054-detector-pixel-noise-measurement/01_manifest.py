import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import pandas as pd

PROG = 1054
SUBSET = ["wfi01","wfi04","wfi07","wfi10","wfi13","wfi16"]
ALLDET = [f"wfi{i:02d}" for i in range(1,19)]

rows = []
notes = []
d = pd.read_csv(f"data/index/exposures_{PROG}.csv", dtype={"exp": str})
filts = sorted(f for f in d["filt"].unique() if f != "PRISM")
for filt in filts:
    fd = d[(d["filt"]==filt) & (d["quality"]=="OK")].sort_values("start")
    if len(fd) == 0:
        notes.append(f"{PROG} {filt}: no OK exposure"); continue
    dates = sorted(fd["start"].str[:10].unique())
    tiers = [("earliest", dates[0])]
    if dates[-1] != dates[0]:
        tiers.append(("latest", dates[-1]))
    else:
        notes.append(f"{PROG} {filt}: single date {dates[0]}, latest tier omitted (no duplicate exposure)")
    for tier, dat in tiers:
        day = fd[fd["start"].str[:10]==dat]
        if len(day) == 0:
            notes.append(f"{PROG} {filt} {tier} {dat}: no OK exposure"); continue
        r = day.iloc[0]
        dets = ALLDET if tier=="earliest" else SUBSET
        for det in dets:
            rows.append(dict(prog=PROG, filt=filt, tier=tier, date=dat, exp=str(r["exp"]),
                             start=r["start"], mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
                             det=det))

out = pd.DataFrame(rows)
os.makedirs("work/muse_bulgereadnoise", exist_ok=True)
out.to_csv("work/muse_bulgereadnoise/sample.csv", index=False)
print(out.groupby(["prog","filt","tier","exp"]).size().reset_index(name="ndet").to_string(index=False))
print("total detector-exposures", len(out), "exposures", out.drop_duplicates(["prog","exp"]).shape[0])
for n in notes: print("NOTE", n)
