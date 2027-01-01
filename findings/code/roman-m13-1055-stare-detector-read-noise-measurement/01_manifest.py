import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import pandas as pd

# Frozen sample (RULES.md 2026-12-14): program 1055, F146, dither NONE (stare),
# quality OK; blocks oct (2026-10-02) and nov (start >= 2026-11-04);
# stare indices [0,120,240,360,480,600,last] within each block NONE sequence;
# all 18 detectors at every sampled exposure.
ALLDET = [f"wfi{i:02d}" for i in range(1, 19)]
IDX = [0, 120, 240, 360, 480, 600]

d = pd.read_csv("data/index/exposures_1055.csv", dtype={"exp": str})
stare = d[(d["filt"]=="F146") & (d["dither"]=="NONE") & (d["quality"]=="OK")].copy()
stare["date"] = stare["start"].str[:10]
stare["block"] = ["oct" if s[:10]=="2026-10-02" else ("nov" if s>="2026-11-04" else "OTHER") for s in stare["start"]]
other = int((stare["block"]=="OTHER").sum())
rows = []; notes = []
for block in ("oct", "nov"):
    b = stare[stare["block"]==block].sort_values("start").reset_index(drop=True)
    if len(b)==0:
        notes.append(f"{block}: no NONE F146 OK stare exposures"); continue
    idxs = sorted(set([i for i in IDX if i < len(b)] + [len(b)-1]))
    for si in idxs:
        r = b.iloc[si]
        for det in ALLDET:
            rows.append(dict(prog=1055, filt="F146", block=block, stare_index=int(si),
                             date=str(r["start"])[:10], exp=str(r["exp"]), start=str(r["start"]),
                             mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]), det=det))
    notes.append(f"{block}: NONE stare count={len(b)} sampled stare indices={idxs}")
out = pd.DataFrame(rows)
os.makedirs("work/muse_m13readnoise", exist_ok=True)
out.to_csv("work/muse_m13readnoise/sample.csv", index=False)
print(out.groupby(["block","stare_index","exp"]).size().reset_index(name="ndet").to_string(index=False))
print("total detector-exposures", len(out), "exposures", out.drop_duplicates(["exp"]).shape[0], "OTHER-block stare rows excluded:", other)
for n in notes: print("NOTE", n)
