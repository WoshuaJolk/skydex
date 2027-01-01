"""Shared helpers for muse_eclipticbrightflux (Roman programs 1020/1083).
Remote parquet column reads over HTTP range requests (adapted from the
project's lmc common.py, read-only), Gaia TAP, proper-motion propagation.
Thread env vars are set before numpy is imported."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import io, threading, time
import numpy as np
import requests

BUCKET = "https://stpubdata.s3.amazonaws.com/"
UA = {"User-Agent": "python-requests (skydex measurement; public data)"}
_tls = threading.local()

def session():
    s = getattr(_tls, "s", None)
    if s is None:
        s = requests.Session()
        s.headers["User-Agent"] = UA["User-Agent"]
        _tls.s = s
    return s

def http_range(key, start=None, end=None, suffix=None, retries=6, timeout=120):
    hdr = {"Range": f"bytes=-{suffix}"} if suffix else {"Range": f"bytes={start}-{end}"}
    last = None
    for a in range(retries):
        try:
            r = session().get(BUCKET + key, headers=hdr, timeout=timeout)
            if r.status_code not in (200, 206):
                raise IOError(f"HTTP {r.status_code} for {key}")
            return r.content
        except Exception as e:  # noqa
            last = e
            time.sleep(1.5 * (a + 1))
    raise last

class SparseFile(io.RawIOBase):
    """File-like object over a remote object; serves reads from cached ranges."""
    def __init__(self, key, size):
        self.key, self.size, self.pos = key, size, 0
        self.chunks = []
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
        return self.fetch(start, end - 1)
    def read(self, n=-1):
        if n is None or n < 0: n = self.size - self.pos
        d = self._get(self.pos, n)
        self.pos += len(d)
        return d
    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d
        return len(d)

def read_remote_parquet_columns(key, size, columns, footer_guess=140000, gap=200000):
    """Read only `columns` of a remote parquet file via range requests.
    Returns (dict col->array, schema-meta dict, bytes fetched)."""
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
    for s, e in merged:
        f.fetch(s, e - 1)
    t = pf.read(columns=list(columns))
    out = {n: t.column(n).to_numpy(zero_copy_only=False) for n in columns}
    meta = {k.decode(): v.decode(errors="replace") for k, v in (pf.schema_arrow.metadata or {}).items()
            if k.startswith(b"roman.meta.")}
    return out, meta, f.nbytes

def remote_size(key):
    r = session().head(BUCKET + key, timeout=60, allow_redirects=True)
    r.raise_for_status()
    return int(r.headers["Content-Length"])

GAIA_TAP = "https://gea.esac.esa.int/tap-server/tap/sync"

def gaia_tap(query, timeout=120, tries=3, maxrec=None):
    """POST an ADQL query to the Gaia TAP sync endpoint; return CSV text or raise."""
    last = None
    for k in range(tries):
        try:
            data = dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=query)
            if maxrec: data["MAXREC"] = str(maxrec)
            r = requests.post(GAIA_TAP, data=data, timeout=timeout, headers=UA)
            if r.status_code == 200 and not r.text.lstrip().startswith("<?xml"):
                return r.text
            last = IOError(f"HTTP {r.status_code}: {r.text[:300]}")
        except Exception as e:  # noqa
            last = e
        time.sleep(3 + 3 * k)
    raise last

def propagate(ra, dec, pmra, pmdec, ref_epoch, epoch_mjd):
    """Linear proper-motion propagation (parallax term omitted, see RULES).
    ra/dec/pm in deg and deg/yr-scale units as in Gaia (pmra is pmra* = mu_alpha*).
    epoch_mjd: MJD of target epoch. Returns propagated ra, dec in deg."""
    import astropy.time as at
    import astropy.units as u
    dt_yr = (at.Time(epoch_mjd, format="mjd").jd - at.Time(ref_epoch, format="jyear").jd) / 365.25 \
        if np.ndim(epoch_mjd) == 0 else None
    ra = np.asarray(ra, float); dec = np.asarray(dec, float)
    pmra = np.nan_to_num(np.asarray(pmra, float)); pmdec = np.nan_to_num(np.asarray(pmdec, float))
    if np.ndim(epoch_mjd) == 0:
        years = float(dt_yr)
        dra = pmra * years / 3.6e6 / np.maximum(np.cos(np.radians(dec)), 1e-6)
        ddec = pmdec * years / 3.6e6
        return (ra + dra) % 360.0, dec + ddec
    # per-row target epoch
    years_arr = np.array([(at.Time(m, format="mjd").jd - at.Time(ref_epoch, format="jyear").jd) / 365.25
                          for m in np.asarray(epoch_mjd, float).ravel()])
    years = years_arr.reshape(np.shape(epoch_mjd)) if np.shape(epoch_mjd) == np.shape(ra) else years_arr
    dra = pmra * years / 3.6e6 / np.maximum(np.cos(np.radians(dec)), 1e-6)
    ddec = pmdec * years / 3.6e6
    return (ra + dra) % 360.0, dec + ddec

def ab_mag(flux_njy):
    with np.errstate(all="ignore"):
        return 31.4 - 2.5 * np.log10(flux_njy)
