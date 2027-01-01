"""Shared helpers for the M13 time-series search (Roman program 1055, F146).
Adapted from code/lmc/common.py.

All paths are relative to the project root (the project root or wherever this
repository lives); nothing depends on scratch directories.
"""
import io, os, sys, warnings, threading
import numpy as np
import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(ROOT, "work", "m13")
INDEX = os.path.join(ROOT, "data", "index")
BUCKET = "https://stpubdata.s3.amazonaws.com/"
PROG = "roman/public/1055/"
DETS = [f"wfi{i:02d}" for i in range(1, 19)]
EPOCH_PREFIX = {0: "r0105501001001", 1: "r0105502001001"}   # date 0 (2026-10-02, dithered), date 1 (2026-11-04/05, staring)
M13_RA, M13_DEC = 250.4218, 36.4599                          # cluster centre (Harris 1996, 2010 ed.)
CADENCE_S = 82.1

_tls = threading.local()


def session():
    s = getattr(_tls, "s", None)
    if s is None:
        s = requests.Session()
        s.headers["User-Agent"] = "python-requests"
        _tls.s = s
    return s


def http_range(key, start=None, end=None, suffix=None, retries=6, timeout=120):
    """Return bytes [start, end] inclusive, or the last `suffix` bytes."""
    hdr = {"Range": f"bytes=-{suffix}"} if suffix else {"Range": f"bytes={start}-{end}"}
    last = None
    for a in range(retries):
        try:
            r = session().get(BUCKET + key, headers=hdr, timeout=timeout)
            if r.status_code not in (200, 206):
                raise IOError(f"HTTP {r.status_code} for {key}")
            return r.content
        except Exception as e:            # noqa
            last = e
            import time; time.sleep(1.5 * (a + 1))
    raise last


class SparseFile(io.RawIOBase):
    """File-like object over a remote object; serves reads from cached byte ranges,
    fetching (and recording) anything missing on demand."""

    def __init__(self, key, size):
        self.key, self.size, self.pos = key, size, 0
        self.chunks = []          # list of (start, bytes)
        self.nfetch = 0; self.nbytes = 0

    def add(self, start, data):
        self.chunks.append((start, data)); self.nbytes += len(data)

    def fetch(self, start, end):
        d = http_range(self.key, start, end)
        self.nfetch += 1
        self.add(start, d)
        return d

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
        d = self.fetch(start, end - 1)
        return d

    def read(self, n=-1):
        if n is None or n < 0: n = self.size - self.pos
        d = self._get(self.pos, n)
        self.pos += len(d)
        return d

    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d
        return len(d)


def read_remote_parquet_columns(key, size, columns, pool=None, footer_guess=140000, gap=200000):
    """Read only `columns` of a remote (uncompressed, single row group) parquet file
    using HTTP range requests.  Returns (dict of numpy arrays, schema-metadata dict, bytes fetched)."""
    import pyarrow.parquet as pq
    f = SparseFile(key, size)
    tail = http_range(key, suffix=min(footer_guess, size))
    f.add(size - len(tail), tail)
    flen = int.from_bytes(tail[-8:-4], "little")
    if flen + 8 > len(tail):
        tail = http_range(key, suffix=flen + 8)
        f.add(size - len(tail), tail)
    pf = pq.ParquetFile(f)
    md = pf.metadata
    names = pf.schema_arrow.names
    ranges = []
    for rgi in range(md.num_row_groups):
        rg = md.row_group(rgi)
        for i in range(rg.num_columns):
            c = rg.column(i)
            if c.path_in_schema in columns:
                s = c.dictionary_page_offset if c.dictionary_page_offset is not None else c.data_page_offset
                s = min(s, c.data_page_offset)
                ranges.append((s, s + c.total_compressed_size))
    ranges.sort()
    merged = []
    for s, e in ranges:
        if merged and s - merged[-1][1] <= gap:
            merged[-1][1] = max(e, merged[-1][1])
        else:
            merged.append([s, e])
    if pool is None:
        for s, e in merged: f.fetch(s, e - 1)
    else:
        list(pool.map(lambda se: f.fetch(se[0], se[1] - 1), merged))
    t = pf.read(columns=list(columns))
    out = {n: t.column(n).to_numpy(zero_copy_only=False) for n in columns}
    meta = {k.decode(): v.decode(errors="replace") for k, v in (pf.schema_arrow.metadata or {}).items()
            if k.startswith(b"roman.meta.exposure") or k.startswith(b"roman.meta.wcsinfo")
            or k.startswith(b"roman.meta.pointing") or k.startswith(b"roman.meta.photometry")}
    return out, meta, f.nbytes


def load_exposures():
    """F146 time-series exposures of program 1055 (the 720 + 728 exposures at the staring
    pointing; the 8 + 12 F146 exposures of the multi-band BOXGAP4 mosaics are excluded).
    Adds `date` (0/1)."""
    import pandas as pd
    e = pd.read_csv(os.path.join(INDEX, "exposures_1055.csv"))
    e = e[(e.filt == "F146") & (e.dither == "NONE")].copy()
    e["date"] = np.where(e.exp.str.startswith(EPOCH_PREFIX[0]), 0, 1)
    e = e.sort_values("mjd_mid").reset_index(drop=True)
    return e


def cat_key(exp, det, filt="f146"):
    return f"{PROG}L4/{exp}_{det}_{filt}_cat.parquet"


def cal_key(exp, det, filt="f146"):
    return f"{PROG}L2/{exp}_{det}_{filt}_cal.asdf"


def load_sizes():
    """key -> size for per-exposure catalogs and cal images of program 1018 (from keys.tsv, cached)."""
    cache = os.path.join(WORK, "sizes_1055_all.tsv")
    if not os.path.exists(cache):
        os.makedirs(WORK, exist_ok=True)
        with open(os.path.join(INDEX, "keys.tsv")) as f, open(cache, "w") as g:
            for line in f:
                if line.startswith(PROG) and ("_cat.parquet" in line or "_cal.asdf" in line) and "_p_v" not in line:
                    k, m, s = line.rstrip("\n").split("\t")
                    g.write(f"{k}\t{s}\n")
    d = {}
    with open(cache) as f:
        for line in f:
            k, s = line.rstrip("\n").split("\t"); d[k] = int(s)
    return d


def ab_mag(flux_njy):
    with np.errstate(all="ignore"):
        return 31.4 - 2.5 * np.log10(flux_njy)
