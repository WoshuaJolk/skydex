#!/usr/bin/env python3
"""Census (RULES.md frozen): per (group, detector) accumulate seed/DQ
repeat counts over the group's 4 exposures; save static sets + per
detector-exposure sharp-cluster summaries. Resumable per unit.
Also records _wcs target/ref for the selected exposures (wfi01 only,
pointing metadata, for the shift statement)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, csv, json, time, io
sys.path.insert(0, "code/muse_lmchotpixels"); sys.path.insert(0, "code")
import numpy as np
import requests
from scipy import ndimage
from fetchlib import fetch_detexp, gate_wait, inverted_seed_mask
import detect_fast as dm

WORK = "work/muse_lmchotpixels"
UNITS = f"{WORK}/units"; os.makedirs(UNITS, exist_ok=True)
GROUPS = {
    "G1018A": ("1018", ["r0101801003001001107_0001", "r0101801003001001108_0001",
                         "r0101801003001001109_0001", "r0101801003001001110_0001"]),
    "G1018B": ("1018", ["r0101802001001001107_0001", "r0101802001001001108_0001",
                         "r0101802001001001109_0001", "r0101802001001001110_0001"]),
    "G1006": ("1006", ["r0100601001001007023_0001", "r0100601001001007024_0001",
                        "r0100601001001007025_0001", "r0100601001001007026_0001"]),
}
with open(f"{WORK}/selected_exposures.txt", "w") as fh:
    for g, (prog, exps) in GROUPS.items():
        for e in exps:
            fh.write(f"{g} {prog} {e}\n")

# _wcs pointing for selected exposures (metadata only)
meta_rows = []
try:
    import asdf
    for g, (prog, exps) in GROUPS.items():
        for e in exps:
            try:
                key = f"roman/public/{prog}/L2/{e}_wfi01_f146_wcs.asdf"
                content = requests.get("https://stpubdata.s3.amazonaws.com/" + key,
                                       headers={"User-Agent": "python-requests"}, timeout=120).content
                with asdf.open(io.BytesIO(content)) as af:
                    t = af.tree["roman"]["meta"]
                    meta_rows.append(dict(group=g, exp=e,
                        target_ra=float(t["pointing"]["target_ra"]), target_dec=float(t["pointing"]["target_dec"]),
                        ra_ref=float(t["wcsinfo"]["ra_ref"]), dec_ref=float(t["wcsinfo"]["dec_ref"]),
                        start=str(t["exposure"]["start_time"]), exptime=float(t["exposure"]["effective_exposure_time"])))
            except Exception as ex:
                print("wcs meta failed", g, e, type(ex).__name__, flush=True)
except Exception as ex:
    print("wcs meta block failed", ex, flush=True)
with open(f"{WORK}/wcs_meta.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["group", "exp", "target_ra", "target_dec", "ra_ref", "dec_ref", "start", "exptime"])
    w.writeheader(); w.writerows(meta_rows)
print("wcs_meta rows", len(meta_rows), flush=True)

HOTWARM = 2048 | 4096
detexp_rows = []
done_units = set()
perdetexp_path = f"{WORK}/per_detexp.csv"
if os.path.exists(perdetexp_path):
    for r in csv.DictReader(open(perdetexp_path)):
        detexp_rows.append(r)
        done_units.add((r["group"], int(r["det"])))

for gname, (prog, exps) in GROUPS.items():
    for det in range(1, 19):
        unit = f"{gname}_wfi{det:02d}"
        out_npz = f"{UNITS}/{unit}.npz"
        if os.path.exists(out_npz) and (gname, det) in done_units:
            print("skip done", unit, flush=True); continue
        gate_wait(unit)
        seed_c = np.zeros((4088, 4088), np.uint8)
        invseed_c = np.zeros((4088, 4088), np.uint8)
        hw_c = np.zeros((4088, 4088), np.uint8)
        dnu_c = np.zeros((4088, 4088), np.uint8)
        jump_c = np.zeros((4088, 4088), np.uint8)
        valid_sum = 0
        exp_summaries = []
        t0 = time.time()
        for exp in exps:
            gate_wait(f"{unit}/{exp}")
            sci, err, dq, meta = fetch_detexp(prog, exp, det, "f146")
            out = dm.detect_both(sci, err, dq)
            invm = inverted_seed_mask(sci, err)
            seed_c[out["seed_y"], out["seed_x"]] += 1
            iy, ix = np.nonzero(invm); invseed_c[iy, ix] += 1
            dqu = dq.astype(np.uint64)
            hw_c[(dqu & HOTWARM) != 0] += 1
            dnu_c[(dqu & 1) != 0] += 1
            jump_c[(dqu & 4) != 0] += 1
            valid_sum += out["valid_count"]
            # per-detexp sharp summaries
            def csumm(cl):
                return dict(n=len(cl),
                            jump_any=sum(c["dq_any_jump"] for c in cl),
                            jump_peak=sum(1 for c in cl if c["dq_peak"] & 4),
                            dnu_peak=sum(1 for c in cl if c["dq_peak"] & 1),
                            outl_peak=sum(1 for c in cl if c["dq_peak"] & 128),
                            pers_peak=sum(1 for c in cl if c["dq_peak"] & 32),
                            sig_bins=[sum(1 for c in cl if lo <= c["sigN"] < hi) for lo, hi in ((12, 20), (20, 40), (40, 100), (100, 1e18))])
            rs, isx = csumm(out["real"]), csumm(out["inv"])
            exp_summaries.append(dict(exp=exp, meta_exptime=meta.get("exptime"), valid=out["valid_count"],
                                      real=rs, inv=isx,
                                      real_pixels=[(c["ys"], c["xs"]) for c in out["real"]],
                                      seeds_n=len(out["seed_y"])))
            print(f"done {unit} {exp} real={rs['n']} inv={isx['n']} seeds={len(out['seed_y'])} elapsed={time.time()-t0:.0f}s", flush=True)
            del sci, err, dq, out, invm
        static = seed_c >= 3
        sy, sx = np.nonzero(static)
        lab, ncl = ndimage.label(static, structure=np.ones((3, 3), int))
        sizes = np.bincount(lab.ravel())[1:] if ncl else np.array([], int)
        hw_union = hw_c >= 1; hy, hx = np.nonzero(hw_union)
        dnu_static_m = dnu_c >= 3; dy, dx = np.nonzero(dnu_static_m)
        inv_static = invseed_c >= 3; iy2, ix2 = np.nonzero(inv_static)
        # sharp-cluster pixels on static set, per exposure
        unit_rows = []
        for es in exp_summaries:
            pix_on = 0; pix_tot = 0
            for ys, xs in es["real_pixels"]:
                pix_tot += len(ys); pix_on += int(static[ys, xs].sum())
            unit_rows.append(dict(group=gname, prog=prog, exp=es["exp"], det=det,
                exptime=es["meta_exptime"], valid=es["valid"], seeds_n=es["seeds_n"],
                n_real=es["real"]["n"], n_inv=es["inv"]["n"],
                jump_any=es["real"]["jump_any"], jump_peak=es["real"]["jump_peak"],
                dnu_peak=es["real"]["dnu_peak"], outl_peak=es["real"]["outl_peak"], pers_peak=es["real"]["pers_peak"],
                real_sig_bins=";".join(map(str, es["real"]["sig_bins"])),
                inv_sig_bins=";".join(map(str, es["inv"]["sig_bins"])),
                real_pix_on_static=pix_on, real_pix_tot=pix_tot))
        detexp_rows = [r for r in detexp_rows if not (r["group"] == gname and int(r["det"]) == det)] + unit_rows
        # write rows for this unit (rewrite whole csv; rows are small)
        with open(perdetexp_path, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(detexp_rows[0].keys())); w.writeheader()
            for r in detexp_rows: w.writerow(r)
        np.savez_compressed(out_npz,
            static_y=sy.astype(np.int32), static_x=sx.astype(np.int32),
            static_seedc=seed_c[sy, sx], static_hw=hw_c[sy, sx], static_dnu=dnu_c[sy, sx], static_jump=jump_c[sy, sx],
            cluster_sizes=sizes.astype(np.int32),
            hw_y=hy.astype(np.int32), hw_x=hx.astype(np.int32), hw_seedc=seed_c[hy, hx],
            dnu_y=dy.astype(np.int32), dnu_x=dx.astype(np.int32), dnu_seedc=seed_c[dy, dx],
            inv_y=iy2.astype(np.int32), inv_x=ix2.astype(np.int32),
            valid_sum=np.int64(valid_sum))
        print(f"UNIT_DONE {unit} static={len(sy)} clusters={ncl} hw_union={len(hy)} inv_static={len(iy2)} elapsed={time.time()-t0:.0f}s", flush=True)
print("CENSUS_DONE", flush=True)
