"""Find stars that start bare (W1-W2 near 0, steady) and then turn redder AND brighter in W2.

usage: search.py <outdir> <candidates.csv> [tile ...]
Same rule as the 2026-12-24 pilot, vectorised over stars.
"""
import glob
import os
import sys
import warnings

import numpy as np
import pyarrow.parquet as pq

warnings.filterwarnings("ignore", category=RuntimeWarning)
KEEP = 3.0


def load(out, tile):
    S = {k: v.to_numpy() for k, v in zip(*(lambda t: (t.column_names, t.columns))(pq.read_table(f"{out}/stars/{tile}.parquet")))}
    V = {k: v.to_numpy() for k, v in zip(*(lambda t: (t.column_names, t.columns))(pq.read_table(f"{out}/visits/{tile}.parquet")))}
    return S, V


def matrices(S, V, mindet=5, minvis=12):
    """Pad good visits into [star, visit] arrays; returns star index and mjd, w1, e1, w2, e2."""
    ok = (V["n_w1"] >= mindet) & (V["n_w2"] >= mindet)
    v = {k: x[ok] for k, x in V.items()}
    cnt = np.bincount(v["star"], minlength=len(S["cntr"]))
    good = cnt >= minvis
    first = np.cumsum(cnt) - cnt
    col = np.arange(len(v["star"])) - first[v["star"]]
    idx = np.where(good)[0]
    new = np.full(len(cnt), -1)
    new[idx] = np.arange(len(idx))
    q = good[v["star"]]
    r, c = new[v["star"][q]], col[q]
    shape = (len(idx), cnt.max() if len(cnt) else 0)

    def pad(x):
        M = np.full(shape, np.nan)
        M[r, c] = x[q]
        return M
    err = lambda b: np.hypot(1.253 * np.maximum(v[b + "_scat"], .7 * v[b + "_err"]) / np.sqrt(v["n_" + b]), .012)
    return idx, pad(v["mjd"]), pad(v["w1"]), pad(err("w1")), pad(v["w2"]), pad(err("w2"))


def score(w1, e1, w2, e2):
    """Best score per star and the visit index where the event starts."""
    c, ce = w1 - w2, np.hypot(e1, e2)
    best, at = np.zeros(len(c)), np.zeros(len(c), int)
    bright = np.nanmedian(w2, 1) >= 8
    for k in range(4, c.shape[1] - 1):
        c0 = np.nanmedian(c[:, :k], 1)
        s0 = np.maximum(1.4826 * np.nanmedian(np.abs(c[:, :k] - c0[:, None]), 1), .01)
        b0 = np.nanmedian(w2[:, :k], 1)
        quiet = (np.abs(c0) <= .15) & (np.ptp(c[:, :k], 1) <= .15 + 4 * np.nanmedian(ce[:, :k], 1))
        z = (c[:, k:k + 2] - c0[:, None]) / np.hypot(ce[:, k:k + 2], s0[:, None])
        d = (b0[:, None] - w2[:, k:k + 2]) / np.hypot(e2[:, k:k + 2], .02)
        q = np.where(quiet & bright, np.minimum(z.min(1), d.min(1)), 0)  # NaN past a star's last visit
        up = q > best
        best[up], at[up] = q[up], k
    return best, at


def main():
    out, dst = sys.argv[1:3]
    tiles = sys.argv[3:] or sorted(os.path.basename(f)[:-8] for f in glob.glob(f"{out}/stars/*.parquet"))
    rows, tot = [], 0
    for t in tiles:
        S, V = load(out, t)
        idx, mjd, w1, e1, w2, e2 = matrices(S, V)
        tot += len(idx)
        n = 0
        for lo in range(0, len(idx), 20000):
            s = slice(lo, lo + 20000)
            b, at = score(w1[s], e1[s], w2[s], e2[s])
            for i in np.where(b > KEEP)[0]:
                j, k = lo + i, at[i]
                c = w1[j] - w2[j]
                f = [b[i], np.nanmedian(w2[j]), mjd[j, k], np.nanmax(c[k:]) - np.nanmedian(c[:k]),
                     np.nanmedian(w2[j, :k]) - np.nanmin(w2[j, k:]), np.nanmedian(w1[j, :k]) - np.nanmin(w1[j, k:])]
                rows.append((t, S["cntr"][idx[j]], round(S["ra"][idx[j]], 6), round(S["dec"][idx[j]], 6), *[round(float(x), 3) for x in f]))
                n += b[i] > 5
        print(t, "tested", len(idx), "score>5:", n, flush=True)
    rows.sort(key=lambda r: -r[4])
    with open(dst, "w") as f:
        f.write("tile,cntr,ra,dec,score,w2,start_mjd,dcolor,dw2,dw1\n")
        f.writelines(",".join(map(str, r)) + "\n" for r in rows)
    print(f"tested {tot} stars in {len(tiles)} tiles; {len(rows)} above {KEEP}, {sum(r[4] > 5 for r in rows)} above 5")


if __name__ == "__main__":
    main()
