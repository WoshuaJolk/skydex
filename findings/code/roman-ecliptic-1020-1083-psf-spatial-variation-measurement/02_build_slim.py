#!/usr/bin/env python3
"""Build on-disk slim L4 catalogues for muse_eclipticpsfspatial (1020/1083, F158).
Frozen selection in RULES.md (2026-12-13): F158 only; per-subfield sorted
exposures, all if n<=8 else 8 evenly spaced; all 18 detectors. HTTP-range
column reads only (SparseFile adapted from code/m13/common.py, read-only).
Writes work/muse_eclipticpsfspatial/cat_slim/<prog>/<exp>_<det>.parquet
(frozen columns + prog/filt/exp/det/subfield). Resumable. Run from root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import io, json, time
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import requests

WORK = "work/muse_eclipticpsfspatial"
BUCKET = "https://stpubdata.s3.amazonaws.com/"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "image_flags", "psf_flags"]


def subfield_of(prog, exp):
    A, B, D, E = exp[6:9], exp[9:12], exp[15:18], exp[18:20]
    if prog == "1020":
        if A in ("010", "030", "040"):
            return f"1020_A{A}B{B}"
        if A == "050":
            return f"1020_strip{int(B)//10-8:02d}"
    if prog == "1083":
        if A == "010":
            return "1083_stare"
        if A == "030" and B == "050":
            return f"1083_strip{8-int(E):02d}"
    return None


def load_selection():
    rows = json.load(open(f"{WORK}/cat_keys.json"))
    f158 = [r for r in rows if r["filt"] == "f158"]
    by_sub = {}
    for r in f158:
        s = subfield_of(r["prog"], r["exp"])
        if s is None:
            raise SystemExit(f"STOP: unmapped F158 exposure {r['prog']} {r['exp']}")
        by_sub.setdefault(s, set()).add(r["exp"])
    sel = []  # (prog, exp, subfield)
    for s in sorted(by_sub):
        exps = sorted(by_sub[s]); prog = exps[0][1:6].lstrip("0") or exps[0][1:6]
        prog = "1020" if exps[0].startswith("r01020") else "1083"
        if len(exps) <= 8:
            picked = exps
        else:
            idx = sorted({round(i*(len(exps)-1)/7) for i in range(8)})
            picked = [exps[i] for i in idx]
        sel += [(prog, e, s) for e in picked]
        print(f"{s}: pool={len(exps)} selected={len(picked)}", flush=True)
    bykey = {(r["prog"], r["exp"], r["det"]): r for r in f158}
    jobs = []
    for prog, exp, s in sel:
        for det in range(1, 19):
            k = (prog, exp, f"wfi{det:02d}")
            if k not in bykey:
                raise SystemExit(f"STOP: missing key {k}")
            jobs.append((bykey[k]["key"], bykey[k]["size"], prog, exp, det, s))
    return jobs, sel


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
    jobs, sel = load_selection()
    with open(f"{WORK}/selected_exposures.txt", "w") as fh:
        for prog, e, s in sel: fh.write(f"{e}\t{prog}\t{s}\n")
    sess = requests.Session(); sess.headers["User-Agent"] = "python-requests"
    missing = {}; schemas = {}
    for key, size, prog, exp, det, s in jobs:
        f, pf = open_remote(key, size, sess)
        names = pf.schema_arrow.names; schemas[key] = names
        miss = [c for c in COLS if c not in names]
        if miss: missing[key] = miss
    with open(f"{WORK}/slim_schema_log.txt", "w") as fh:
        fh.write(f"files checked: {len(jobs)}\nfiles with missing needed columns: {len(missing)}\n")
        for k, v in list(missing.items())[:20]: fh.write(f"MISSING {k}: {v}\n")
        if schemas: fh.write(f"first file schema: {schemas[jobs[0][0]]}\n")
    if missing:
        raise SystemExit(f"STOP: {len(missing)} files missing needed columns; measurement must not start - dated amendment required")
    print(f"schema pass OK: {len(jobs)} files, all {len(COLS)} columns present", flush=True)
    t0 = time.time(); nfail = nskip = nrows = nbytes = 0; log = []
    for i, (key, size, prog, exp, det, s) in enumerate(jobs):
        slimdir = f"{WORK}/cat_slim/{prog}"; os.makedirs(slimdir, exist_ok=True)
        dest = f"{slimdir}/{exp}_wfi{det:02d}.parquet"
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            nskip += 1; continue
        try:
            f, pf = open_remote(key, size, sess); md = pf.metadata; ranges = []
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
            data = {c: t.column(c) for c in COLS}; n = t.num_rows
            data["prog"] = pa.array([prog] * n); data["filt"] = pa.array(["F158"] * n)
            data["exp"] = pa.array([exp] * n); data["det"] = pa.array([det] * n, type=pa.int64())
            data["subfield"] = pa.array([s] * n)
            pq.write_table(pa.table(data), dest + ".tmp", compression="snappy")
            os.replace(dest + ".tmp", dest); nrows += n
        except Exception as ex:
            nfail += 1; log.append(f"FAIL {key}: {ex!r}")
        if (i + 1) % 72 == 0 or i + 1 == len(jobs):
            print(f"{i+1}/{len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB elapsed={time.time()-t0:.0f}s", flush=True)
        with open(f"{WORK}/slim_log.txt", "w") as fh:
            fh.write(f"jobs={len(jobs)} done_or_skipped={i+1} skip={nskip} fail={nfail} rows_written={nrows} bytes_fetched={nbytes}\n" + "\n".join(log) + "\n")
    print(f"SLIM_DONE jobs={len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
