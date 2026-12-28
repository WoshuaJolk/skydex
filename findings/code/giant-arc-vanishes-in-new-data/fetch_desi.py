"""Blue-arm cut-outs (4400 to 5700 Angstrom) of DESI DR1 quasar spectra from the public cloud copy, read row by row.
usage: python fetch_desi.py PART NPARTS SECONDS   (stops after SECONDS; run again to go on)"""
import sys, os, time, pathlib, threading, struct
import numpy as np, pandas as pd, requests, healpy as hp
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

OUT = pathlib.Path(os.environ["ARC_WORK"]) / os.environ.get("SPECTRA", "spectra")
OUT.mkdir(exist_ok=True)
BASE = "https://desidata.s3.us-west-2.amazonaws.com/dr1/spectro/redux/iron/healpix/main/dark"
P0, P1 = 1000, 2626  # pixels of the blue arm: 3600 + 0.8 i Angstrom, so 4400 to 5700
S = requests.Session()
S.mount("https://", HTTPAdapter(pool_connections=80, pool_maxsize=80, max_retries=Retry(total=6, backoff_factor=0.3, status_forcelist=[500, 502, 503, 504])))


def get(u, a, b):
    r = S.get(u, headers={"Range": f"bytes={a}-{b - 1}"}, timeout=60)
    if r.status_code != 206:
        raise IOError(f"{r.status_code}")
    return r.content


def header(b, pos=0):  # header that starts at pos, and its length
    for k in range(pos, len(b), 2880):
        if any(b[j : j + 80].rstrip() == b"END" for j in range(k, min(k + 2880, len(b)), 80)):
            return fits.Header.fromstring(b[pos : k + 2880].decode("ascii")), k + 2880 - pos
    raise ValueError("no END")


def size(H):
    n = 1
    for k in range(H["NAXIS"]):
        n *= H[f"NAXIS{k + 1}"]
    n = (n if H["NAXIS"] else 0) * abs(H["BITPIX"]) // 8 + H.get("PCOUNT", 0)
    return -(-n // 2880) * 2880


def pixel(pix, tid):
    f = OUT / f"{pix}.npz"
    u = f"{BASE}/{pix // 100}/{pix}/coadd-main-dark-{pix}.fits"
    b = get(u, 0, 2880 * 14)
    H, n = header(b)
    pos = n + size(H)
    H, n = header(b, pos)
    assert H["EXTNAME"] == "FIBERMAP" and H["TTYPE1"] == "TARGETID"
    w, N = H["NAXIS1"], H["NAXIS2"]
    a = pos + n
    raw = np.frombuffer(get(u, a, a + w * N), np.uint8).reshape(N, w)
    T = raw[:, :8].copy().view(">i8")[:, 0].astype(np.int64)
    pos = a + size(H)
    b = get(u, pos, pos + 2880 * 6)
    H, n = header(b)
    pos += n + size(H)  # EXP_FIBERMAP
    b = get(u, pos, pos + 2880 * 14)
    H, n = header(b)
    assert H["EXTNAME"] == "B_WAVELENGTH", H["EXTNAME"]
    wl = np.frombuffer(b[n : n + 8 * H["NAXIS1"]], ">f8")
    assert abs(wl[P0] - 4400) < 0.01 and len(wl) == 2751
    p2 = n + size(H)
    H, m = header(b, p2)
    assert H["EXTNAME"] == "B_FLUX" and H["NAXIS2"] == N
    fl = pos + p2 + m
    p3 = fl + size(H)
    H, m = header(get(u, p3, p3 + 2880 * 2))
    assert H["EXTNAME"] == "B_IVAR"
    iv = p3 + m
    idx = {t: i for i, t in enumerate(T)}
    rows = np.array(sorted(idx[t] for t in tid if t in idx), int)
    F = np.zeros((2, len(rows), P1 - P0), np.float16)
    if len(rows):
        cut = np.flatnonzero(np.diff(rows) > 6) + 1
        for g, off in zip(np.split(np.arange(len(rows)), cut), np.r_[0, cut]):
            r0, r1 = rows[g[0]], rows[g[-1]]
            for k, o in enumerate((fl, iv)):
                s = o + (r0 * 2751 + P0) * 4
                d = get(u, s, o + (r1 * 2751 + P1) * 4)
                for j in g:
                    q = (rows[j] - r0) * 2751 * 4
                    x = np.frombuffer(d[q : q + (P1 - P0) * 4], ">f4")
                    F[k, j] = np.clip(np.nan_to_num(x), -6e4, 6e4)
    np.savez(str(f) + ".tmp.npz", tid=T[rows], flux=F[0], ivar=F[1])
    os.rename(str(f) + ".tmp.npz", f)
    return len(rows)


if __name__ == "__main__":
    part, nparts, sec = map(int, sys.argv[1:])
    P = pd.read_pickle(pathlib.Path(os.environ["ARC_WORK"]) / "desi_quasars.pkl")
    k = (P.TARGET_RA > 90) & (P.TARGET_RA < 300) & (P.ZMED > 0.882) & (P.ZMED < 2.9) & (P.ZM == ("SPECTRA" in os.environ))  # third round: SPECTRA=spectra_zm for the quasars that Zhu & Menard had searched
    P = P[k]
    pix = hp.ang2pix(64, P.TARGET_RA.values, P.TARGET_DEC.values, nest=True, lonlat=True)
    G = P.TARGETID.groupby(pix).apply(lambda x: x.values)
    todo = [(int(p), t) for p, t in G.items() if int(p) % nparts == part and not (OUT / f"{p}.npz").exists()]
    print(len(P), "quasars", len(G), "pixels;", len(todo), "to do in this part", flush=True)
    t0, n, bad = time.time(), [0, 0], []

    def job(a):
        if time.time() - t0 > sec:
            return
        try:
            n[0] += pixel(*a)
            n[1] += 1
        except Exception as e:
            bad.append((a[0], repr(e)[:80]))

    with ThreadPoolExecutor(48) as ex:
        list(ex.map(job, todo))
    print(part, "done", n, "failed", len(bad), bad[:3], round(time.time() - t0), "s")
