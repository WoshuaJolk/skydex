#!/usr/bin/env python3
"""Build on-disk slim L4 catalogues for muse_m13psfspatial (program 1055, M13).
Frozen selection in RULES.md (2026-12-13): F146 staring exposures (720+728,
mosaic series 003001/007001 excluded), every 45th sorted exposure per date,
all 18 detectors. HTTP-range column reads only (SparseFile adapted from
code/m13/common.py, read-only); full catalogues are never retained.
Writes work/muse_m13psfspatial/cat_slim/1055/<exp>_<det>.parquet (ALL rows,
frozen columns + prog/filt/exp/det/date) and slim_log.txt. Resumable:
existing slim files are skipped. Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import io
import json
import re
import time

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import requests

WORK = "work/muse_m13psfspatial"
SLIM = f"{WORK}/cat_slim/1055"
BUCKET = "https://stpubdata.s3.amazonaws.com/"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "image_flags", "psf_flags"]


def load_selection():
    rows = json.load(open(f"{WORK}/cat_keys.json"))
    f146 = [r for r in rows if r["filt"] == "f146"]
    exps = sorted({r["exp"] for r in f146})
    def series(e):
        m = re.match(r"r010550([12])001001(\d{6})_\d+", e)
        return (int(m.group(1)) - 1, m.group(2)) if m else (None, None)
    # frozen pairs: (date0, 003001) and (date1, 007001) are the mosaic series;
    # segment 007001 also occurs as a date-0 staring series and must be kept there
    staring = [e for e in exps if series(e) not in ((0, "003001"), (1, "007001"))]
    sel = []
    for date in (0, 1):
        de = [e for e in staring if series(e)[0] == date]
        picked = de[::45]
        sel += [(e, date) for e in picked]
        print(f"date {date}: staring {len(de)} selected {len(picked)} step45", flush=True)
    bykey = {r["key"]: r for r in f146}
    jobs = []
    for exp, date in sel:
        for det in range(1, 19):
            key = f"roman/public/1055/L4/{exp}_wfi{det:02d}_f146_cat.parquet"
            jobs.append((key, bykey[key]["size"], exp, det, date))
    return jobs, sel


class SparseFile(io.RawIOBase):
    """File-like over a remote object; serves reads from cached byte ranges."""
    def __init__(self, key, size, sess):
        self.key, self.size, self.pos, self.sess = key, size, 0, sess
        self.chunks = []
        self.nbytes = 0

    def fetch(self, start, end):
        for attempt in range(6):
            try:
                r = self.sess.get(BUCKET + self.key, headers={"Range": f"bytes={start}-{end}"}, timeout=180)
                if r.status_code not in (200, 206):
                    raise IOError(f"HTTP {r.status_code} for {self.key}")
                self.chunks.append((start, r.content)); self.nbytes += len(r.content)
                return r.content
            except Exception:
                if attempt == 5:
                    raise
                time.sleep(2 * (attempt + 1))

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off)
        return self.pos

    def _get(self, start, n):
        end = min(start + n, self.size)
        for s, d in self.chunks:
            if s <= start and end <= s + len(d):
                return d[start - s:end - s]
        return self.fetch(start, end - 1)

    def read(self, n=-1):
        if n is None or n < 0:
            n = self.size - self.pos
        d = self._get(self.pos, n)
        self.pos += len(d)
        return d

    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d
        return len(d)


def open_remote(key, size, sess):
    f = SparseFile(key, size, sess)
    # footer (last 140 KB, or more if needed)
    tail = f.fetch(size - min(140000, size), size - 1)
    flen = int.from_bytes(tail[-8:-4], "little")
    if flen + 8 > len(tail):
        tail = f.fetch(size - (flen + 8), size - 1)
    return f, pq.ParquetFile(f)


def main():
    os.makedirs(SLIM, exist_ok=True)
    jobs, sel = load_selection()
    with open(f"{WORK}/selected_exposures.txt", "w") as fh:
        for e, d in sel:
            fh.write(f"{e}\t{d}\n")
    sess = requests.Session()
    sess.headers["User-Agent"] = "python-requests"
    log = []
    # schema-only pass first (footers): fail loudly on any missing column
    missing = {}
    schemas = {}
    for key, size, exp, det, date in jobs:
        f, pf = open_remote(key, size, sess)
        names = pf.schema_arrow.names
        schemas[key] = names
        miss = [c for c in COLS if c not in names]
        if miss:
            missing[key] = miss
    with open(f"{WORK}/slim_schema_log.txt", "w") as fh:
        fh.write(f"files checked: {len(jobs)}\n")
        fh.write(f"files with missing needed columns: {len(missing)}\n")
        for k, v in list(missing.items())[:20]:
            fh.write(f"MISSING {k}: {v}\n")
        if schemas:
            fh.write(f"first file schema: {schemas[jobs[0][0]]}\n")
    if missing:
        raise SystemExit(f"STOP: {len(missing)} files missing needed columns (see slim_schema_log.txt); "
                         "measurement must not start - dated RULES amendment required")
    print(f"schema pass OK: {len(jobs)} files, all {len(COLS)} columns present", flush=True)

    t0 = time.time()
    nfail = nskip = nrows = nbytes = 0
    for i, (key, size, exp, det, date) in enumerate(jobs):
        dest = f"{SLIM}/{exp}_wfi{det:02d}.parquet"
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            nskip += 1
            continue
        try:
            f, pf = open_remote(key, size, sess)
            md = pf.metadata
            ranges = []
            for rgi in range(md.num_row_groups):
                rg = md.row_group(rgi)
                for ci in range(rg.num_columns):
                    c = rg.column(ci)
                    if c.path_in_schema in COLS:
                        s = c.data_page_offset
                        if c.dictionary_page_offset is not None:
                            s = min(s, c.dictionary_page_offset)
                        ranges.append((s, s + c.total_compressed_size))
            ranges.sort()
            merged = []
            for s, e in ranges:
                if merged and s - merged[-1][1] <= 200000:
                    merged[-1] = (merged[-1][0], e)
                else:
                    merged.append((s, e))
            for s, e in merged:
                f.fetch(s, e - 1)
            t = pf.read(columns=COLS)
            nbytes += f.nbytes
            data = {c: t.column(c) for c in COLS}
            n = t.num_rows
            data["prog"] = pa.array(["1055"] * n)
            data["filt"] = pa.array(["F146"] * n)
            data["exp"] = pa.array([exp] * n)
            data["det"] = pa.array([det] * n, type=pa.int64())
            data["date"] = pa.array([date] * n, type=pa.int64())
            pq.write_table(pa.table(data), dest + ".tmp", compression="snappy")
            os.replace(dest + ".tmp", dest)
            nrows += n
        except Exception as ex:  # logged, never silent
            nfail += 1
            log.append(f"FAIL {key}: {ex!r}")
        if (i + 1) % 72 == 0 or i + 1 == len(jobs):
            print(f"{i+1}/{len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB "
                  f"elapsed={time.time()-t0:.0f}s", flush=True)
        with open(f"{WORK}/slim_log.txt", "w") as fh:
            fh.write(f"jobs={len(jobs)} done_or_skipped={i+1} skip={nskip} fail={nfail} rows_written={nrows} "
                     f"bytes_fetched={nbytes}\n" + "\n".join(log) + "\n")
    print(f"SLIM_DONE jobs={len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB "
          f"elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
