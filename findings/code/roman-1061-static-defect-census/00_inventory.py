import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import csv
# Regenerate the frozen main sample from the exposure index (RULES.md).
# Imaging filters only; mosaic pointing groups 0,3,5,8 (0-based, >10 arcsec
# target-shift grouping as in 00_audit.py); first exposure of each group.
GROUPS = [0, 3, 5, 8]
IMAGING = ["F213", "F062", "F106", "F158", "F146"]
def ang(ra1, dec1, ra2, dec2):
    import numpy as np
    dra = (ra1-ra2)*float(np.cos(np.radians(0.5*(dec1+dec2))))*3600.0
    return float(np.hypot(dra, (dec1-dec2)*3600.0))
rows = list(csv.DictReader(open("data/index/exposures_1061.csv")))
out = []
for filt in IMAGING:
    rs = sorted([r for r in rows if r["filt"] == filt], key=lambda r: float(r["mjd_mid"]))
    g = 0; prev = None; firsts = {}
    for r in rs:
        if prev is not None and ang(float(r["target_ra"]), float(r["target_dec"]), float(prev["target_ra"]), float(prev["target_dec"])) > 10.0:
            g += 1
        firsts.setdefault(g, r); prev = r
    for gi in GROUPS:
        r = firsts[gi]
        out.append(dict(exp=r["exp"], filt=filt, filt_token=filt.lower(), pointing=gi,
                        mjd_mid=r["mjd_mid"], start=r["start"], exptime=r["exptime"],
                        target_ra=r["target_ra"], target_dec=r["target_dec"]))
        print(out[-1])
with open("work/muse_1061hotpixels/main_sample.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print("main_sample rows", len(out), "detectors 18 => det-exp", len(out)*18)
