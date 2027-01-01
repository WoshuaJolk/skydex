#!/usr/bin/env python3
"""Catalogue-row test (RULES.md): L4 rows of the single exposure, all 18
detectors, with a Tier-A kept clean cluster within 2/5 px; shifted
(+50,+50) control. HTTP-range reads of x_psf/y_psf only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import io
import sys
import time

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import requests
from scipy.spatial import cKDTree

sys.path.insert(0, "code"); sys.path.insert(0, "code/muse_1026cosmic")
from s3util import ls  # noqa: E402
from fetchlib import gate_wait  # noqa: E402

WORK = "work/muse_1026cosmic"; BUCKET = "https://stpubdata.s3.amazonaws.com/"
EXP = "r0102601001001001001_0001"; FILT = "f146"; DETS = list(range(1, 19))


class SparseFile(io.RawIOBase):
    def __init__(self, key, size, sess):
        self.key, self.size, self.pos, self.sess = key, size, 0, sess; self.chunks = []
    def fetch(self, start, end):
        for attempt in range(6):
            try:
                r = self.sess.get(BUCKET + self.key, headers={"Range": f"bytes={start}-{end}"}, timeout=180)
                if r.status_code not in (200, 206): raise IOError(f"HTTP {r.status_code} for {self.key}")
                self.chunks.append((start, r.content)); return r.content
            except Exception:
                if attempt == 5: raise
                time.sleep(2 * (attempt + 1))
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else (self.pos + off if whence == 1 else self.size + off); return self.pos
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


def main():
    _, keys = ls("roman/public/1026/L4/")
    size = {k: s for k, m, s in keys if k.endswith("_cat.parquet")}
    cl = pd.read_csv(f"{WORK}/clean_clusters.csv")
    sess = requests.Session(); rows = []
    for det in DETS:
        gate_wait(f"catrows wfi{det:02d}")
        key = f"roman/public/1026/L4/{EXP}_wfi{det:02d}_{FILT}_cat.parquet"
        f = SparseFile(key, size[key], sess)
        tail = f.fetch(size[key] - min(140000, size[key]), size[key] - 1)
        flen = int.from_bytes(tail[-8:-4], "little")
        if flen + 8 > len(tail): f.fetch(size[key] - (flen + 8), size[key] - 1)
        pf = pq.ParquetFile(f); t = pf.read(columns=["x_psf", "y_psf"]).to_pandas()
        t = t[np.isfinite(t.x_psf) & np.isfinite(t.y_psf)]
        pts = t[["y_psf", "x_psf"]].to_numpy(float)
        sub = cl[cl.det == det]; ev = sub[["y", "x"]].to_numpy(float)
        out = dict(exp=EXP, filt=FILT, det=det, n_rows=len(t), n_events=len(ev))
        if len(ev):
            tree = cKDTree(ev); dmin, _ = tree.query(pts, k=1)
            out["within2"] = int((dmin <= 2).sum()); out["within5"] = int((dmin <= 5).sum())
            dsh, _ = tree.query(pts + 50.0, k=1)
            out["shift2"] = int((dsh <= 2).sum()); out["shift5"] = int((dsh <= 5).sum())
        else:
            out.update(within2=0, within5=0, shift2=0, shift5=0)
        rows.append(out); print(out, flush=True)
    df = pd.DataFrame(rows); df.to_csv(f"{WORK}/catrows.csv", index=False)
    n = int(df.n_rows.sum())
    print(f"ALL: rows={n} within2={df.within2.sum()} ({100*df.within2.sum()/n:.3f}%) within5={df.within5.sum()} ({100*df.within5.sum()/n:.3f}%) shift2={df.shift2.sum()} ({100*df.shift2.sum()/n:.4f}%) shift5={df.shift5.sum()} ({100*df.shift5.sum()/n:.4f}%)", flush=True)
    print("CATROWS_DONE", flush=True)


if __name__ == "__main__":
    main()
