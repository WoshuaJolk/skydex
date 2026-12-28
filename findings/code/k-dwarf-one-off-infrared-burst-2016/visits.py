"""Reduce NEOWISE-R single exposures to per-visit medians, one HEALPix order-5 tile at a time.

usage: visits.py <tiles.csv> <outdir> [--only TILE] [--shard I/N] [--spill]
Reads only the needed columns from the public S3 bucket. For every AllWISE-matched star it writes
  <outdir>/stars/<tile>.parquet   cntr, ra, dec, first row and number of rows in the visit file
  <outdir>/visits/<tile>.parquet  star, mjd, n and, per band: median mag, robust scatter, median error, n
Finished tiles are skipped, so rerunning resumes. Detections with no AllWISE match are dropped.
"""
import argparse
import csv
import glob
import os
import shutil
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.fs as pf
import pyarrow.parquet as pq

BASE = "nasa-irsa-wise/wise/neowiser/catalogs/p1bs_psd/healpix_k5/"
COLS = ["allwise_cntr", "ra", "dec", "mjd", "w1mpro", "w1sigmpro", "w2mpro", "w2sigmpro",
        "cc_flags", "qual_frame", "qi_fact", "saa_sep"]
GAP, BLOCK = 60.0, 45.0  # days: a gap starts a new visit; longer runs (ecliptic poles) are cut in blocks
NBUCKET, NSPILL = 8, 32


def spill_part(a, d, tag):
    """Split one chunk by star bucket and append it to disk, so a dense tile never sits in memory whole."""
    b = a["cntr"] % NSPILL
    for j in range(NSPILL):
        q = b == j
        if q.any():
            np.savez(f"{d}/{j}_{tag}.npz", **{k: v[q] for k, v in a.items()})


def fetch(fs, tile, part, spill=None):
    d = f"{BASE}{part}/neowiser-healpix_k5-{part}.parquet/healpix_k0={tile // 1024}/healpix_k5={tile}/"
    info = fs.get_file_info(pf.FileSelector(d, allow_not_found=True))
    if not info and part != "addendum":
        raise RuntimeError(f"no files for tile {tile} {part}")
    out = []
    for i in info:
        f = pq.ParquetFile(fs.open_input_file(i.path), pre_buffer=True)
        for g in range(f.num_row_groups):
            t = f.read_row_group(g, columns=COLS)
            keep = pc.and_(pc.and_(pc.greater(t["qual_frame"], 0), pc.greater(t["qi_fact"], 0)),
                           pc.and_(pc.greater(t["saa_sep"], 0), pc.is_valid(t["allwise_cntr"])))
            t = t.filter(pc.fill_null(keep, False))
            a = {"cntr": t["allwise_cntr"].to_numpy(), "mjd": t["mjd"].to_numpy(),
                 "ra": t["ra"].to_numpy(), "dec": t["dec"].to_numpy()}
            for k, b in enumerate(("w1", "w2")):
                clean = pc.equal(pc.utf8_slice_codeunits(t["cc_flags"], k, k + 1), "0").to_numpy()
                m = t[b + "mpro"].to_numpy().astype("f4")
                s = t[b + "sigmpro"].to_numpy().astype("f4")  # null = upper limit, not a detection
                m[~(clean & np.isfinite(s))] = np.nan
                a[b], a[b + "s"] = m, s
            if spill:
                spill_part(a, spill, f"{part}_{os.path.basename(i.path)}_{g}")
            else:
                out.append(a)
    return out


def grouped_median(v, g, n):
    """Median of v in each group 0..n-1 (every group non-empty)."""
    v = v[np.lexsort((v, g))]
    c = np.bincount(g, minlength=n)
    e = np.cumsum(c)
    s = e - c
    return (v[s + (c - 1) // 2] + v[s + c // 2]) / 2


def reduce(a):
    o = np.lexsort((a["mjd"], a["cntr"]))
    a = {k: v[o] for k, v in a.items()}
    cntr, mjd = a["cntr"], a["mjd"]
    # drop repeated rows (addendum overlap)
    dup = np.r_[False, (np.diff(cntr) == 0) & (np.diff(mjd) == 0) & (np.diff(a["ra"]) == 0)]
    if dup.any():
        a = {k: v[~dup] for k, v in a.items()}
        cntr, mjd = a["cntr"], a["mjd"]
    newstar = np.r_[True, np.diff(cntr) != 0]
    run = newstar | np.r_[True, np.diff(mjd) > GAP]
    start = mjd[run][np.cumsum(run) - 1]
    block = ((mjd - start) // BLOCK).astype("i4")
    new = run | np.r_[True, np.diff(block) != 0]
    vis, star = np.cumsum(new) - 1, np.cumsum(newstar) - 1
    nv, ns = vis[-1] + 1, star[-1] + 1
    n = np.bincount(vis, minlength=nv)
    V = {"star": star[new].astype("i4"), "mjd": np.bincount(vis, mjd - 55000, nv) / n + 55000, "n": n.astype("i4")}
    for b in ("w1", "w2"):
        ok = np.isfinite(a[b])
        c = np.bincount(vis[ok], minlength=nv)
        has = c > 0
        g = (np.cumsum(has) - 1)[vis[ok]]
        k = int(has.sum())
        full = lambda x: np.where(has, x[np.maximum(np.cumsum(has) - 1, 0)], np.nan).astype("f4")
        if k:
            m = grouped_median(a[b][ok], g, k)
            V[b] = full(m)
            V[b + "_scat"] = full(1.4826 * grouped_median(np.abs(a[b][ok] - m[g]), g, k))
            V[b + "_err"] = full(grouped_median(a[b + "s"][ok], g, k))
        else:
            V[b] = V[b + "_scat"] = V[b + "_err"] = np.full(nv, np.nan, "f4")
        V["n_" + b] = c.astype("i4")
    S = {"cntr": cntr[newstar], "ra": grouped_median(a["ra"], star, ns), "dec": grouped_median(a["dec"], star, ns)}
    return S, V


def buckets(chunks, spill):
    """Yield the detections of one star bucket at a time."""
    if spill:
        for j in range(NSPILL):
            f = [np.load(p) for p in sorted(glob.glob(f"{spill}/{j}_*.npz"))]
            if f:
                a = {k: np.concatenate([x[k] for x in f]) for k in f[0].files}
                for x in f:
                    x.close()  # Windows cannot delete open files
                yield a
        return
    a = {k: np.concatenate([c.pop(k) for c in chunks]) for k in list(chunks[0])}  # pop: free as we go
    b = a["cntr"] % NBUCKET
    for j in range(NBUCKET):
        q = b == j
        if q.any():
            yield {k: v[q] for k, v in a.items()}


def do_tile(fs, tile, out, spill=None):
    t0 = time.time()
    parts = [f"year{y}" for y in range(1, 12)] + ["addendum"]
    with ThreadPoolExecutor(2 if spill else 3) as ex:
        chunks = [c for r in ex.map(lambda p: fetch(fs, tile, p, spill), parts) for c in r]
    t1 = time.time()
    SS, VV, off, row, ndet = [], [], 0, 0, 0
    for a in buckets(chunks, spill):
        ndet += len(a["mjd"])
        if np.ptp(a["ra"]) > 180:  # tile straddles RA 0
            a["ra"][a["ra"] > 180] -= 360
        S, V = reduce(a)
        cnt = np.bincount(V["star"])
        S["row"], S["nvis"] = row + np.cumsum(cnt) - cnt, cnt.astype("i4")
        row += len(V["star"])
        V["star"] = V["star"] + np.int32(off)
        off += len(S["cntr"])
        S["ra"] %= 360
        SS.append(pa.table(S))
        VV.append(pa.table(V))
    for kind, T in (("visits", VV), ("stars", SS)):  # stars last: its presence marks the tile done
        fd, tmp = tempfile.mkstemp(suffix=".parquet")
        os.close(fd)
        pq.write_table(pa.concat_tables(T), tmp, compression="zstd")
        dst = f"{out}/{kind}/{tile}.parquet"
        shutil.copyfile(tmp, dst + ".part")
        if os.path.getsize(dst + ".part") != os.path.getsize(tmp):
            raise OSError(f"short copy {dst}")
        os.replace(dst + ".part", dst)
        os.unlink(tmp)
    print(f"{time.strftime('%FT%TZ', time.gmtime())} DONE {tile} det={ndet} stars={off} visits={row} "
          f"fetch={t1 - t0:.0f}s reduce={time.time() - t1:.0f}s", flush=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tiles")
    p.add_argument("out")
    p.add_argument("--only", type=int)
    p.add_argument("--shard", default="0/1", help="process every Nth tile, starting at I")
    p.add_argument("--spill", action="store_true", help="hold detections on local disk (dense tiles)")
    o = p.parse_args()
    shard, nshard = map(int, o.shard.split("/"))
    for k in ("stars", "visits"):
        os.makedirs(f"{o.out}/{k}", exist_ok=True)
    fs = pf.S3FileSystem(anonymous=True, region="us-west-2", connect_timeout=30, request_timeout=120)
    bad = []
    done = set() if o.only is not None else set(os.listdir(f"{o.out}/stars"))  # one listing: a lookup per tile is slow over CIFS
    for r in list(csv.DictReader(open(o.tiles)))[shard::nshard]:
        t = int(r["tile"])
        if (o.only is not None and t != o.only) or f"{t}.parquet" in done:
            continue
        for k in range(3):
            try:
                if o.spill:
                    with tempfile.TemporaryDirectory(prefix=f"tile{t}_") as d:
                        do_tile(fs, t, o.out, d)
                else:
                    do_tile(fs, t, o.out)
                break
            except Exception as e:
                print(f"RETRY {t} try {k + 1}: {e!r}", flush=True)
                time.sleep(30 * (k + 1))
        else:
            bad.append(t)
    if bad or o.only is None:
        print("FINISHED WITH ERRORS " + str(bad) if bad else "ALL DONE", flush=True)
    sys.exit(bool(bad))


if __name__ == "__main__":
    main()
