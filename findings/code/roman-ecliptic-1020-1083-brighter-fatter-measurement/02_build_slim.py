#!/usr/bin/env python3
"""Build on-disk slim L4 catalogues for muse_eclipticbf (1020/1083).
Frozen selection in RULES.md (2026-12-14): per (prog,tclass,filt) group,
sort by (start,exp), up to 10 evenly spaced exposures, all 18 detectors.
HTTP-range column reads only (SparseFile adapted from muse_eclipticpsfspatial,
read-only). Slim keeps psf_flux>0 rows with mag 17.0-21.5. Resumable.
Writes work/muse_eclipticbf/cat_slim/<prog>/<exp>_wfiNN_<filt>.parquet and
selected_exposures.csv. Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import io, json, time
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import requests

WORK = "work/muse_eclipticbf"
BUCKET = "https://stpubdata.s3.amazonaws.com/"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "aper01_flux", "image_flags", "warning_flags", "psf_flags"]
NCAP = 10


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
                if attempt == 5:
                    raise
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
            if s <= start and end <= s + len(d):
                return d[start - s:end - s]
        return self.fetch(start, end - 1)

    def read(self, n=-1):
        if n is None or n < 0:
            n = self.size - self.pos
        d = self._get(self.pos, n); self.pos += len(d); return d

    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d; return len(d)


def open_remote(key, size, sess):
    f = SparseFile(key, size, sess)
    tail = f.fetch(size - min(140000, size), size - 1)
    flen = int.from_bytes(tail[-8:-4], "little")
    if flen + 8 > len(tail):
        tail = f.fetch(size - (flen + 8), size - 1)
    return f, pq.ParquetFile(f)


def load_selection():
    E = pd.read_csv(f"{WORK}/exposures_full.csv", dtype={"prog": str, "exp": str, "filt": str, "tclass": str})
    E = E[np.isfinite(E["exptime"].to_numpy(dtype=float))].copy()
    sel = []
    for (prog, tclass, filt), g in sorted(E.groupby(["prog", "tclass", "filt"])):
        g = g.sort_values(["start", "exp"]).reset_index(drop=True)
        n = len(g)
        if n <= NCAP:
            idx = list(range(n))
        else:
            idx = sorted({round(i * (n - 1) / (NCAP - 1)) for i in range(NCAP)})
        picked = g.iloc[idx]
        for r in picked.itertuples():
            sel.append(dict(prog=str(r.prog), tclass=str(r.tclass), filt=str(r.filt).upper(),
                            exp=str(r.exp), start=str(r.start), exptime=float(r.exptime)))
        print(f"{prog} {tclass} {filt}: pool={n} selected={len(idx)}", flush=True)
    return sel


def main():
    sel = load_selection()
    pd.DataFrame(sel).to_csv(f"{WORK}/selected_exposures.csv", index=False)

    audit = json.load(open(f"{WORK}/audit.json"))
    # key/size lookup from audit exposures_full (wfi01 only there); rebuild full
    # key map from the bucket listing saved by 01? 01 kept only wfi01 keys, so
    # re-list here (counts only) to map every (exp,det) to its key/size.
    import sys
    sys.path.insert(0, "code")
    from s3util import ls
    bykey = {}
    for prog in ("1020", "1083"):
        _, keys = ls(f"roman/public/{prog}/L4/")
        for k, m, s in keys:
            if k.endswith("_cat.parquet") and "_p_" not in k:
                base = os.path.basename(k)[:-len("_cat.parquet")]
                exp, det, filt = base.rsplit("_", 2)
                bykey[(prog, exp, det)] = (k, s)

    jobs = []
    for r in sel:
        for det in range(1, 19):
            kk = (r["prog"], r["exp"], f"wfi{det:02d}")
            if kk not in bykey:
                raise SystemExit(f"STOP: missing key {kk}")
            jobs.append((bykey[kk][0], bykey[kk][1], r["prog"], r["tclass"], r["filt"], r["exp"], det, r["exptime"]))

    sess = requests.Session(); sess.headers["User-Agent"] = "python-requests"
    schemas = {}
    for key, size, prog, tclass, filt, exp, det, exptime in jobs[:36]:
        _, pf = open_remote(key, size, sess)
        schemas[key] = pf.schema_arrow.names
    missing = {}
    for k, names in schemas.items():
        miss = [c for c in COLS if c not in names]
        if miss:
            missing[k] = miss
    with open(f"{WORK}/slim_schema_log.txt", "w") as fh:
        fh.write(f"jobs={len(jobs)} schema-checked(sample)={len(schemas)} files-with-missing={len(missing)}\n")
        for k, v in list(missing.items())[:20]:
            fh.write(f"MISSING {k}: {v}\n")
        if schemas:
            fh.write(f"first file schema: {schemas[jobs[0][0]]}\n")
    if missing:
        raise SystemExit(f"STOP: {len(missing)} sampled files missing needed columns; dated amendment required")
    print(f"schema pass OK: {len(jobs)} jobs, sampled {len(schemas)} files all have {len(COLS)} columns", flush=True)

    t0 = time.time(); nfail = nskip = nrows = nbytes = 0; log = []
    for i, (key, size, prog, tclass, filt, exp, det, exptime) in enumerate(jobs):
        slimdir = f"{WORK}/cat_slim/{prog}"; os.makedirs(slimdir, exist_ok=True)
        dest = f"{slimdir}/{exp}_wfi{det:02d}_{filt.lower()}.parquet"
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
                        if c.dictionary_page_offset is not None:
                            st = min(st, c.dictionary_page_offset)
                        ranges.append((st, st + c.total_compressed_size))
            ranges.sort(); merged = []
            for st, en in ranges:
                if merged and st - merged[-1][1] <= 200000:
                    merged[-1] = (merged[-1][0], en)
                else:
                    merged.append((st, en))
            for st, en in merged:
                f.fetch(st, en - 1)
            t = pf.read(columns=COLS); nbytes += f.nbytes
            data = {c: t.column(c) for c in COLS}
            flux = t.column("psf_flux").to_numpy(zero_copy_only=False).astype(float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
            keep = (flux > 0) & (mag >= 17.0) & (mag <= 21.5)
            n = int(keep.sum())
            data = {c: col.filter(pa.array(keep)) for c, col in data.items()}
            data["mag"] = pa.array(mag[keep])
            data["prog"] = pa.array([prog] * n); data["tclass"] = pa.array([tclass] * n)
            data["filt"] = pa.array([filt] * n); data["exp"] = pa.array([exp] * n)
            data["det"] = pa.array([det] * n, type=pa.int64())
            data["exptime"] = pa.array([exptime] * n)
            pq.write_table(pa.table(data), dest + ".tmp", compression="snappy")
            os.replace(dest + ".tmp", dest); nrows += n
        except Exception as ex:
            nfail += 1; log.append(f"FAIL {key}: {ex!r}")
        if (i + 1) % 180 == 0 or i + 1 == len(jobs):
            print(f"{i+1}/{len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB elapsed={time.time()-t0:.0f}s", flush=True)
        with open(f"{WORK}/slim_log.txt", "w") as fh:
            fh.write(f"jobs={len(jobs)} done_or_skipped={i+1} skip={nskip} fail={nfail} rows_written={nrows} bytes_fetched={nbytes}\n" + "\n".join(log) + "\n")
    print(f"SLIM_DONE jobs={len(jobs)} skip={nskip} fail={nfail} rows={nrows} fetched={nbytes/1e9:.2f}GB elapsed={time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
