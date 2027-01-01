import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import csv

EPOCHS = {"2026-09-20": "E0", "2026-10-23": "E1", "2026-11-15": "E2"}
FROZEN = [
    "r0104301001001004001_0002", "r0104301001001004001_0003", "r0104301001001004001_0004",
    "r0104304003001005001_0002", "r0104304003001005001_0003", "r0104304003001005001_0004",
    "r0104305003001005001_0002", "r0104305003001005001_0003", "r0104305003001005001_0004",
]

def main():
    rows = list(csv.DictReader(open("work/muse_1043hotpixels/inventory_all.csv")))
    sel = []
    for r in rows:
        date = r["start"][:10]
        seq = r["exp"].rsplit("_", 1)[-1]
        if r["filt"] == "F158" and date in EPOCHS and seq in ("0002", "0003", "0004"):
            sel.append(dict(exp=r["exp"], epoch=EPOCHS[date], start=r["start"],
                            exptime=r["exptime"], filt=r["filt"],
                            target_ra=r["target_ra"], target_dec=r["target_dec"]))
    sel.sort(key=lambda r: (r["epoch"], r["exp"]))
    got = [r["exp"] for r in sel]
    assert got == FROZEN, f"selection mismatch:\n{got}\nvs frozen\n{FROZEN}"
    with open("work/muse_1043hotpixels/main_sample.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(sel[0])); w.writeheader(); w.writerows(sel)
    for r in sel: print(r, flush=True)
    print("MAIN SAMPLE OK", len(sel), "exposures x 18 det =", len(sel) * 18, "det-exp", flush=True)

if __name__ == "__main__":
    main()
