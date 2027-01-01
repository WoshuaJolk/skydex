#!/usr/bin/env python3
"""Build on-disk slim L4 catalogues for muse_1061psfspatial (1061, imaging filters).
Frozen RULES.md (2026-12-13): all in-scope imaging exposures from
01_inventory.py, all 18 detectors; keep psf_flux>0 and 17.0<=mag<=21.5 rows.
HTTP-range column reads only (SparseFile adapted from muse_eclipticpsfspatial,
read-only). Writes work/muse_1061psfspatial/cat_slim/<exp>_<det>_<filt>.parquet.
Resumable. Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import io, json, time
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import requests

WORK = "work/muse_1061psfspatial"
BUCKET = "https://stpubdata.s3.amazonaws.com/"
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "nn_distance", "is_extended",
        "image_flags", "psf_flags"]
IMAGING = {"f062", "f106", "f146", "f158", "f213"}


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


def jobs_from_inventory():
    rows = json.load(open(f"{WORK}/cat_keys.json"))
    sel = [r for r in rows if r["filt"] in IMAGING]
    sel.sort(key=lambda r: (r["filt"], r["exp"], int(r["det"][3:])))
    return sel


def main():
    jobs = jobs_from_inventory()
    if not jobs:
        raise SystemExit("STOP: no in-scope keys in cat_keys.json; run 01_inventory.py first")
    with open(f"{WORK}/selected_exposures.txt", "w") as fh:
        for e in sorted({r["exp"] for r in jobs}):
            f = next(r["filt"] for r in jobs if r["exp"] == e)
            fh.write(f"{e}\t{f}\n")
    sess = requests.Session(); sess.headers["User-Agent"] = "python-requests"
    slimdir = f"{WORK}/cat_slim"; os.makedirs(slimdir, exist_ok=True)
    # schema pass on the first job of each filter (counts/log only)
    missing = {}
    seen_filt = set()
    for r in jobs:
        if r["filt"] in seen_filt: continue
        seen_filt.add(r["filt"])
        f, pf = open_remote(r["key"], r["size"], sess)
        names = pf.schema_arrow.names
        miss = [c for c in COLS if c not in names]
        if miss: missing[r["key"]] = miss
    with open(f"{WORK}/slim_schema_log.txt", "w") as fh:
        fh.write(f"filters schema-checked: {sorted(seen_filt)}\nfiles with missing needed columns: {len(missing)}\n")
        for k, v in missing.items(): fh.write(f"MISSING {k}: {v}\n")
    if missing:
        raise SystemExit(f"STOP: {len(missing)} files missing needed columns; dated amendment required")
    print(f"schema pass OK: {len(seen_filt)} filters checked", flush=True)
    t0 = time.time(); nfail = nskip = nrows = nbytes = 0; log = []
    for i, r in enumerate(jobs):
        det = int(r["det"][3:]); filt = r["filt"].upper()
        dest = f"{slimdir}/{r['exp']}_wfi{det:02d}_{r['filt']}.parquet"
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            nskip += 1; continue
        try:
            f, pf = open_remote(r["key"], r["size"], sess); md = pf.metadata; ranges = []
            for rgi in range(md.num_row_groups):
                rg = md.row_group(rgi)
                for ci in range(rg.num_columns):
                    c = rg.column(ci)
                    if c.path_in_schema in COLS:
                        st = c.data_page_offset
                        if c.dictionary_page_offset is not None: st = min(st, c.dictionary_page_offset)
                        ranges.append((st, st + c.total_compressed_size))
            ranges.sort(); merged = []
            for st, en in ranges:
                if merged and st - merged[-1][1] <= 200000: merged[-1] = (merged[-1][0], en)
                else: merged.append((st, en))
            for st, en in merged: f.fetch(st, en - 1)
            t = pf.read(columns=COLS); nbytes += f.nbytes
            data = {c: t.column(c) for c in COLS}
            flux = t.column("psf_flux").to_numpy(zero_copy_only=False).astype(float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & (mag >= 17.0) & (mag <= 21.5)
            idx = np.where(keep)[0]
            import pyarrow as _pa
            tbl = _pa.table({c: data[c].take(_pa.array(idx)) for c in COLS})
            n = tbl.num_rows
            tbl = tbl.append_column("prog", _pa.array(["1061"] * n))
            tbl = tbl.append_column("filt", _pa.array([filt] * n))
            tbl = tbl.append_column("exp", _pa.array([r["exp"]] * n))
            tbl = tbl.append_column("det", _pa.array([det] * n, type=_pa.int64()))
            pq.write_table(tbl, dest + ".tmp", compression="snappy")
            os.replace(dest + ".tmp", dest); nrows += n
        except Exception as ex:
            nfail += 1; log.append(f"FAIL {r['key']}: {ex!r}")
            for p in (dest + ".tmp",):
                if os.path.exists(p): os.remove(p)
        if (i + 1) % 72 == 0 or i + 1 == len(jobs):
            print(f"{i+1}/{len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB elapsed={time.time()-t0:.0f}s", flush=True)
        with open(f"{WORK}/slim_log.txt", "w") as fh:
            fh.write(f"jobs={len(jobs)} done_or_skipped={i+1} skip={nskip} fail={nfail} rows_written={nrows} bytes_fetched={nbytes}\n" + "\n".join(log) + "\n")
    print(f"SLIM_DONE jobs={len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
