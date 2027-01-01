#!/usr/bin/env python3
"""Fetch+slim selected program-1054 F146 L4 catalogues (frozen RULES.md).
Sequential single worker. Lists the public bucket once (counts/selection
only), downloads selected detector files, keeps shape columns for rows
17.0<=mag<=21.5, deletes raw parquet. Resumable: existing slim files skipped.
Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob, json, re, sys, time
sys.path.insert(0, "code")
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import s3util

WORK = "work/muse_bulgepsfspatial"
SLIM = f"{WORK}/cat_slim"
os.makedirs(SLIM, exist_ok=True)
FIELD_RA = np.array([266.61, 267.55, 267.79, 268.03, 268.27, 268.50])
FIELD_DEC = np.array([-29.20, -30.13, -29.77, -29.42, -29.07, -28.72])
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
        "orientation_sky", "orientation_pix", "semimajor", "semiminor",
        "fwhm", "nn_distance", "is_extended", "image_flags", "psf_flags"]
PAT = re.compile(r"^roman/public/1054/L4/(r[0-9]+_[0-9]+)_wfi([0-9]+)_f146_cat\.parquet$")


def subfield_of(exp):
    # RULES amendment A1: v = last 3 digits of stem; sf = 5 - ((v-1) mod 6)
    stem = exp.split("_")[0]
    v = int(stem[-3:])
    return 5 - ((v - 1) % 6)


def main():
    log = []
    t0 = time.time()
    inv_path = f"{WORK}/inventory.json"
    _reuse = False
    if os.path.exists(inv_path):
        with open(inv_path) as fh:
            inv = json.load(fh)
        _reuse = inv.get("version") == 2
    if _reuse:
        log.append("inventory v2 reused from disk (listing not repeated)")
        keys_by_exp = None
    else:
        _, keys = s3util.ls("roman/public/1054/L4/")
        filt_counts = {}
        f146 = {}
        for k, m, s in keys:
            mm = re.search(r"_([a-z][0-9]+)_cat\.parquet$", k)
            if mm:
                filt_counts[mm.group(1)] = filt_counts.get(mm.group(1), 0) + 1
            mm2 = PAT.match(k)
            if mm2:
                f146.setdefault(mm2.group(1), []).append((int(mm2.group(2)), k, s))
        pool = {}
        for exp in f146:
            if exp.endswith("_0001"):
                continue
            pool.setdefault(subfield_of(exp), []).append(exp)
        selected = {}
        for sf in sorted(pool):
            exps = sorted(pool[sf])
            ranks = sorted({round(i * (len(exps) - 1) / 3) for i in range(4)})
            selected[str(sf)] = [exps[r] for r in ranks]
            log.append(f"subfield {sf}: pool={len(exps)} selected={[exps[r] for r in ranks]}")
        inv = dict(version=2, list_seconds=round(time.time() - t0, 1), filt_cat_counts=filt_counts,
                   pool_counts={str(k): len(v) for k, v in pool.items()},
                   pool={str(k): sorted(v) for k, v in pool.items()}, selected=selected)
        with open(inv_path, "w") as fh:
            json.dump(inv, fh, indent=1)
        keys_by_exp = f146
        log.append(f"listing done in {time.time()-t0:.0f}s; filt counts {filt_counts}")
    with open(inv_path) as fh:
        inv = json.load(fh)
    if keys_by_exp is None:
        # rebuild key map structure is not needed: construct keys from exp/det naming
        keys_by_exp = {}
        for sf, exps in inv["selected"].items():
            for exp in exps:
                keys_by_exp[exp] = [(d, f"roman/public/1054/L4/{exp}_wfi{d:02d}_f146_cat.parquet", 0)
                                     for d in range(1, 19)]

    # Prune slim files not in the (A1-corrected) selection.
    _sel = {e for exps in inv["selected"].values() for e in exps}
    for f in sorted(glob.glob(f"{SLIM}/*.parquet")):
        _exp = os.path.basename(f).rsplit("_", 2)[0]
        if _exp not in _sel:
            os.remove(f)
            log.append(f"PRUNED {os.path.basename(f)} (not in A1 selection)")

    raw_tmp = f"{WORK}/tmp_raw_cat.parquet"
    n_ok = n_skip = n_err = 0
    all_exps = [e for exps in inv["selected"].values() for e in exps]
    for exp in sorted(all_exps):
        sf = subfield_of(exp)
        entries = sorted(keys_by_exp.get(exp, []))
        if len(entries) != 18:
            log.append(f"MISSING_DET_FILES {exp}: {len(entries)} entries")
        exp_verified = False
        for det, key, size in entries:
            dest = f"{SLIM}/{exp}_{det:02d}_f146.parquet"
            if os.path.exists(dest) and os.path.getsize(dest) > 0:
                n_skip += 1
                continue
            try:
                s3util.get(key, raw_tmp)
                t = pq.read_table(raw_tmp, columns=COLS)
                md = t.schema.metadata or {}
                if det == 1 and not exp_verified:
                    sreg = md.get(b"roman.meta.wcsinfo.s_region", b"").decode()
                    nums = [float(x) for x in re.findall(r"-?[0-9]+\.[0-9]+", sreg.split("ICRS", 1)[-1])]
                    ras, decs = nums[0::2], nums[1::2]
                    cra, cdec = float(np.mean(ras)), float(np.mean(decs))
                    dd = np.hypot((FIELD_RA - cra) * np.cos(np.radians(cdec)), FIELD_DEC - cdec)
                    near = int(np.argmin(dd))
                    if near != sf or dd[near] > 0.35:
                        log.append(f"SUBFIELD_VERIFY_FAIL {exp}: id->{sf} footprint->{near} dist={dd[near]:.3f}")
                        if os.path.exists(raw_tmp):
                            os.remove(raw_tmp)
                        n_err += 1
                        break
                    exp_verified = True
                df = t.to_pandas()
                flux = df["psf_flux"].to_numpy(dtype=float)
                with np.errstate(divide="ignore", invalid="ignore"):
                    mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
                keep = (flux > 0) & (mag >= 17.0) & (mag <= 21.5)
                sub = df.loc[keep].copy()
                sub["mag"] = mag[keep]
                sub["prog"] = "1054"
                sub["exp"] = exp
                sub["filt"] = "F146"
                sub["det"] = det
                sub["subfield"] = sf
                pq.write_table(pa.Table.from_pandas(sub, preserve_index=False), dest + ".tmp")
                os.replace(dest + ".tmp", dest)
                os.remove(raw_tmp)
                n_ok += 1
            except Exception as e:
                n_err += 1
                log.append(f"ERR {exp} det{det}: {repr(e)[:160]}")
                for p in (raw_tmp, raw_tmp + ".part"):
                    if os.path.exists(p):
                        os.remove(p)
                continue
            if (n_ok + n_skip) % 36 == 0:
                log.append(f"progress ok={n_ok} skip={n_skip} err={n_err} elapsed={time.time()-t0:.0f}s")
                with open(f"{WORK}/fetch_log.txt", "w") as fh:
                    fh.write("\n".join(log) + "\n")
        with open(f"{WORK}/fetch_log.txt", "w") as fh:
            fh.write("\n".join(log) + "\n")
    log.append(f"FETCH_DONE ok={n_ok} skip={n_skip} err={n_err} elapsed={time.time()-t0:.0f}s")
    with open(f"{WORK}/fetch_log.txt", "w") as fh:
        fh.write("\n".join(log) + "\n")
    print("\n".join(log[-15:]), flush=True)


if __name__ == "__main__":
    main()
