#!/usr/bin/env python3
"""Build our own slim (mag 17.0-21.5) for the frozen 40-exposure LMC subset
(RULES.md 2026-12-14) from public L4 direct catalogues by HTTP-range column
reads (SparseFile adapted from muse_lmcpsfspatial, read-only). Essential
columns must be present or this stops; optional columns (sharpness,
aper01_flux, warning_flags) are logged if absent (predeclared mechanics in
RULES.md). Resumable. Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import io, json, time
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import requests

WORK = "work/muse_lmcbf"
BUCKET = "https://stpubdata.s3.amazonaws.com/"
ESSENTIAL = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
             "orientation_sky", "orientation_pix", "semimajor", "semiminor",
             "fwhm", "nn_distance", "is_extended", "image_flags", "psf_flags"]
OPTIONAL = ["sharpness", "aper01_flux", "warning_flags"]
COLS = ESSENTIAL + OPTIONAL
GAP = 200000  # range-merge gap (fetch mechanics only; RULES amendment A1, 2026-12-14)


class SparseFile(io.RawIOBase):
    def __init__(self, key, size, sess):
        self.key, self.size, self.pos, self.sess = key, size, 0, sess
        self.chunks = []; self.nbytes = 0
    def fetch(self, start, end):
        for attempt in range(6):
            try:
                r = self.sess.get(BUCKET + self.key, headers={"Range": f"bytes={start}-{end}"}, timeout=180)
                if r.status_code not in (200, 206):
                    raise IOError(f"HTTP {r.status_code} for {self.key}")
                self.chunks.append((start, r.content)); self.nbytes += len(r.content)
                return r.content
            except Exception:
                if attempt == 5: raise
                time.sleep(2 * (attempt + 1))
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off)
        return self.pos
    def _get(self, start, n):
        end = min(start + n, self.size)
        for s, d in self.chunks:
            if s <= start and end <= s + len(d): return d[start - s:end - s]
        return self.fetch(start, end - 1)
    def read(self, n=-1):
        if n is None or n < 0: n = self.size - self.pos
        d = self._get(self.pos, n); self.pos += len(d); return d
    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d; return len(d)


def open_remote(key, size, sess):
    f = SparseFile(key, size, sess)
    tail = f.fetch(size - min(140000, size), size - 1)
    flen = int.from_bytes(tail[-8:-4], "little")
    if flen + 8 > len(tail): tail = f.fetch(size - (flen + 8), size - 1)
    return f, pq.ParquetFile(f)


def main():
    audit = json.load(open(f"{WORK}/audit.json"))
    selmap = audit["selection"]["selected"]  # exp -> [prog, grp, seg, raw_filt]
    rows = json.load(open(f"{WORK}/cat_keys.json"))
    jobs = []
    for r in rows:
        if r["exp"] in selmap:
            prog, grp, seg, raw = selmap[r["exp"]]
            jobs.append(dict(key=r["key"], size=r["size"], exp=r["exp"], det=r["det"],
                             prog=prog, grp=grp, seg=seg, raw_filt=raw))
    jobs.sort(key=lambda r: (r["prog"], r["grp"], r["exp"], r["det"]))
    if not jobs:
        raise SystemExit("STOP: no jobs; run 01_audit.py first")
    import csv as _csv
    with open(f"{WORK}/exposures_subset.csv", "w", newline="") as fh:
        w = _csv.writer(fh); w.writerow(["exp", "prog", "filt", "seg"])
        for e in sorted(selmap):
            w.writerow([e] + list(selmap[e][:3]))

    sess = requests.Session(); sess.headers["User-Agent"] = "muse-lmcbf/1.0"
    # schema pass: first job of each raw filter
    missing_opt, missing_ess, seen = {}, {}, set()
    present_cols = None
    for r in jobs:
        if r["raw_filt"] in seen: continue
        seen.add(r["raw_filt"])
        f, pf = open_remote(r["key"], r["size"], sess)
        names = pf.schema_arrow.names
        if present_cols is None: present_cols = names
        me = [c for c in ESSENTIAL if c not in names]
        mo = [c for c in OPTIONAL if c not in names]
        if me: missing_ess[r["key"]] = me
        if mo: missing_opt[r["key"]] = mo
    with open(f"{WORK}/slim_schema_log.txt", "w") as fh:
        fh.write(f"raw filters schema-checked: {sorted(seen)}\n")
        fh.write(f"schema columns (first file): {present_cols}\n")
        fh.write(f"files with missing ESSENTIAL columns: {len(missing_ess)}\n")
        for k, v in missing_ess.items(): fh.write(f"MISSING_ESSENTIAL {k}: {v}\n")
        fh.write(f"files with missing OPTIONAL columns: {len(missing_opt)}\n")
        for k, v in missing_opt.items(): fh.write(f"MISSING_OPTIONAL {k}: {v}\n")
    if missing_ess:
        raise SystemExit(f"STOP: {len(missing_ess)} files missing essential columns; see slim_schema_log.txt")
    use_cols = [c for c in COLS if c in (present_cols or COLS)]
    print(f"schema pass OK: filters={sorted(seen)} use_cols={use_cols} optional_missing={len(missing_opt)}", flush=True)

    slimdir = f"{WORK}/cat_slim"; os.makedirs(slimdir, exist_ok=True)
    t0 = time.time(); nfail = nskip = nrows = nbytes = 0; log = []
    for i, r in enumerate(jobs):
        dest = f"{slimdir}/{r['exp']}_wfi{r['det']:02d}_{r['grp'].lower()}.parquet"
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            nskip += 1; continue
        try:
            f, pf = open_remote(r["key"], r["size"], sess); md = pf.metadata; ranges = []
            for rgi in range(md.num_row_groups):
                rg = md.row_group(rgi)
                for ci in range(rg.num_columns):
                    c = rg.column(ci)
                    if c.path_in_schema in use_cols:
                        st = c.data_page_offset
                        if c.dictionary_page_offset is not None: st = min(st, c.dictionary_page_offset)
                        ranges.append((st, st + c.total_compressed_size))
            ranges.sort(); merged = []
            for st, en in ranges:
                if merged and st - merged[-1][1] <= GAP: merged[-1] = (merged[-1][0], en)
                else: merged.append((st, en))
            for st, en in merged: f.fetch(st, en - 1)
            t = pf.read(columns=use_cols); nbytes += f.nbytes
            flux = t.column("psf_flux").to_numpy(zero_copy_only=False).astype(float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & (mag >= 17.0) & (mag <= 21.5)
            idx = np.where(keep)[0]
            tbl = pa.table({c: t.column(c).take(pa.array(idx)) for c in use_cols})
            n = tbl.num_rows
            tbl = tbl.append_column("prog", pa.array([r["prog"]] * n))
            tbl = tbl.append_column("filt", pa.array([r["grp"]] * n))
            tbl = tbl.append_column("exp", pa.array([r["exp"]] * n))
            tbl = tbl.append_column("det", pa.array([r["det"]] * n, type=pa.int64()))
            tbl = tbl.append_column("seg", pa.array([str(r["seg"])] * n))
            pq.write_table(tbl, dest + ".tmp", compression="snappy")
            os.replace(dest + ".tmp", dest); nrows += n
        except Exception as ex:
            nfail += 1; log.append(f"FAIL {r['key']}: {ex!r}")
            if os.path.exists(dest + ".tmp"): os.remove(dest + ".tmp")
        if (i + 1) % 72 == 0 or i + 1 == len(jobs):
            print(f"{i+1}/{len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB elapsed={time.time()-t0:.0f}s", flush=True)
        with open(f"{WORK}/slim_log.txt", "w") as fh:
            fh.write(f"jobs={len(jobs)} done_or_skipped={i+1} skip={nskip} fail={nfail} rows_written={nrows} bytes_fetched={nbytes}\n" + "\n".join(log) + "\n")
    print(f"SLIM_DONE jobs={len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
