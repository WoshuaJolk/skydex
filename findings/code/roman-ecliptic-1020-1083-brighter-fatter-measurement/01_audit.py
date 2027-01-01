#!/usr/bin/env python3
"""Counts/header-only audit for muse_eclipticbf (frozen RULES.md 2026-12-14):
public L4 key inventory for programs 1020/1083, per-exposure exptime/start/
pointing from wfi01 parquet footer schema metadata (no source rows read),
and L4 schema column names for one file per (prog,filt). Writes
work/muse_eclipticbf/exposures_full.csv and audit.json. Run from project root on kurn."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import io, json, sys, time
from collections import Counter
import numpy as np
import pyarrow.parquet as pq
import requests

sys.path.insert(0, "code")
from s3util import ls  # noqa: E402

WORK = "work/muse_eclipticbf"
BUCKET = "https://stpubdata.s3.amazonaws.com/"
os.makedirs(WORK, exist_ok=True)


class SparseFile(io.RawIOBase):
    """HTTP-range reader (adapted from muse_eclipticpsfspatial 02_build_slim.py)."""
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


def main():
    sess = requests.Session(); sess.headers["User-Agent"] = "python-requests"
    out = {"sources": {}, "exposures": {}}
    rows = []
    for prog in ("1020", "1083"):
        _, keys = ls(f"roman/public/{prog}/L4/")
        cats = [(k, m, s) for k, m, s in keys if k.endswith("_cat.parquet") and "_p_" not in k]
        exps = {}
        for k, m, s in cats:
            base = os.path.basename(k)[:-len("_cat.parquet")]
            exp, det, filt = base.rsplit("_", 2)
            e = exps.setdefault(exp, dict(prog=prog, exp=exp, filt=filt.upper(), ndet=0,
                                          size_wfi01=None, key_wfi01=None))
            e["ndet"] += 1
            if det == "wfi01":
                e["size_wfi01"] = s; e["key_wfi01"] = k
        schemas = {}
        nfail = 0
        for exp in sorted(exps):
            e = exps[exp]
            if e["size_wfi01"] is None:
                e["meta_fail"] = "no wfi01 cat"; nfail += 1; continue
            try:
                _, pf = open_remote(e["key_wfi01"], e["size_wfi01"], sess)
                md = pf.schema_arrow.metadata or {}
                def g(k):
                    v = md.get(k.encode(), md.get(k, b""))  # footer keys are bytes
                    return v.decode("utf-8", "ignore") if isinstance(v, bytes) else str(v)
                exptime = float(g("roman.meta.exposure.exposure_time") or "nan")
                rows.append(dict(prog=prog, exp=exp, filt=e["filt"], ndet=e["ndet"],
                                 start=g("roman.meta.exposure.start_time"),
                                 end=g("roman.meta.exposure.end_time"),
                                 exptime=exptime,
                                 tclass=f"{exptime:.0f}s" if np.isfinite(exptime) else "nan",
                                 ra_ref=g("roman.meta.wcsinfo.ra_ref"),
                                 dec_ref=g("roman.meta.wcsinfo.dec_ref"),
                                 roll_ref=g("roman.meta.wcsinfo.roll_ref"),
                                 key_wfi01=e["key_wfi01"]))
                if e["filt"] not in schemas:
                    schemas[e["filt"]] = pf.schema_arrow.names
            except Exception as ex:
                nfail += 1
                rows.append(dict(prog=prog, exp=exp, filt=e["filt"], ndet=e["ndet"],
                                 start="", end="", exptime=np.nan, tclass="nan",
                                 ra_ref="", dec_ref="", roll_ref="", key_wfi01=e["key_wfi01"],
                                 meta_fail=repr(ex)))
        cnt_filt = Counter(r["filt"] for r in rows)
        cnt_tc = Counter((r["tclass"], r["filt"]) for r in rows)
        out["sources"][prog] = dict(n_cat_keys=len(cats), n_exposures=len(exps),
                                    keys_per_filt=dict(cnt_filt),
                                    exposures_per_tclass_filt={f"{a}|{b}": c for (a, b), c in sorted(cnt_tc.items())},
                                    ndet_values=sorted({r["ndet"] for r in rows}),
                                    n_meta_fail=nfail,
                                    schemas_by_filt={f: s for f, s in schemas.items()})
        print(prog, "cat keys", len(cats), "exposures", len(exps), "meta_fail", nfail, flush=True)
        print("  per filt:", dict(cnt_filt), flush=True)
        print("  per (tclass,filt):", {f"{a}|{b}": c for (a, b), c in sorted(cnt_tc.items())}, flush=True)
    rows.sort(key=lambda r: (r["prog"], r["start"], r["exp"]))
    with open(f"{WORK}/exposures_full.csv", "w", newline="") as fh:
        import csv
        w = csv.DictWriter(fh, fieldnames=["prog", "exp", "filt", "ndet", "start", "end",
                                           "exptime", "tclass", "ra_ref", "dec_ref", "roll_ref", "key_wfi01"])
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in w.fieldnames})
    with open(f"{WORK}/audit.json", "w") as fh:
        json.dump(out, fh, indent=1)
    print("AUDIT_DONE exposures:", len(rows), flush=True)


if __name__ == "__main__":
    main()
