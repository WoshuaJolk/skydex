"""Additional bright pair test and alternate peak photometry."""

import numpy as np
import pandas as pd
import response
from scipy.spatial import cKDTree
from scipy.stats import rankdata, binomtest
from pathlib import Path
import sys, multiprocessing, warnings
from astropy.wcs import FITSFixedWarning

warnings.simplefilter("ignore", FITSFixedWarning)


def pairs(x, y, m, c, kind):
    a, b = (m, c) if kind == "color" else (c, m)
    wide, near = (0.65, 0.08) if kind == "color" else (0.9, 0.25)
    coords = np.c_[x / 0.15, y / 0.15, a / near]
    i, j = cKDTree(coords).query_pairs(1.42, output_type="ndarray").T
    dm = b[j] - b[i]
    d = np.hypot(x[j] - x[i], y[j] - y[i])
    use = (abs(dm) >= wide) & (abs(a[j] - a[i]) < near) & (d < 0.15)
    ii = np.where(dm > 0, i, j)[use]
    jj = np.where(dm > 0, j, i)[use]
    cost = d[use] / 0.15 + abs(a[jj] - a[ii]) / near - 0.5 * abs(b[jj] - b[ii])
    rows = []
    used = set()
    for k in cost.argsort():
        s, t = ii[k], jj[k]
        if s not in used and t not in used:
            used.update([s, t])
            rows.append((s, t))
    return np.array(rows, dtype=int).reshape((-1, 2)).T


def run(meta):
    p = meta.plate
    if meta.header_id != p or abs(meta.dec) > 90:
        return dict(plate=p)
    im, t, s, near = response.load(p, int(meta.star_date[:4]))
    h, w = im.shape
    x, y, b, v, i = t.T
    m = (b + v) / 2
    c = b - v
    ok = (m > 6) & (m < (10 if s >= 50 else 11.5))
    x, y, m, c, i = (a[ok] for a in (x, y, m, c, i))
    if len(i) < 50:
        return dict(plate=p)
    v = response.stars[i.astype(int)]
    dist = response.tree.query(response.xyz(*v[:, :2].T), k=2)[0][:, 1] * 206265
    o = {"plate": p, "scale": round(s, 2)}
    sig = response.signal(im, x, y)
    null = response.signal(im, x + 11, y - 11)
    for cut in [1.5, 2.5, 0]:
        keep = dist > cut * s if cut > 0 else near[ok] > 2.5
        u = "epoch" if cut == 0 else ("iso" if cut > 2 else "")
        o[u + "stars"] = int(keep.sum())
        if keep.sum() < 50:
            continue
        for kind in ["color", "mag"]:
            a, b = pairs(x[keep] / w, y[keep] / h, m[keep], c[keep], kind)
            if cut == 1.5 and kind == "color":
                used = np.zeros(len(x), dtype=bool)
                used[np.flatnonzero(keep)[np.r_[a, b]]] = True
            key = u + kind
            o[key + "n"] = len(a)
            if len(a) < 5:
                continue
            for name, z in [("big", sig[0]), ("small", sig[1]), ("null", null[1])]:
                r = z[keep]
                q = r[a] - r[b]
                score = np.sign(q)
                o[key + name] = round(0.5 + 0.5 * score.mean(), 5)
                if name != "small":
                    continue
                o[key + "p"] = binomtest(sum(score > 0), max(sum(score != 0), 1)).pvalue
                block = np.clip((x[keep][a] / w * 5).astype(int), 0, 4) + 5 * np.clip(
                    (y[keep][a] / h * 5).astype(int), 0, 4
                )
                if key == "color":
                    mid = (m[keep][a] + m[keep][b]) / 2
                    adv = m[keep][a] - m[keep][b]
                    dc = c[keep][b] - c[keep][a]
                    low = mid < np.median(mid)
                    for label, z in [
                        ("bright", low),
                        ("faint", ~low),
                        ("blue_first", adv < 0),
                        ("blue_last", adv >= 0),
                        ("tight", abs(adv) < 0.025),
                        ("low_contrast", dc < 1),
                        ("high_contrast", dc >= 1),
                    ]:
                        if z.any():
                            o[label + "_wins"] = np.mean(score[z]) * 0.5 + 0.5
                            o[label + "_pairs"] = z.sum()
                sums = np.bincount(block, weights=score)
                o[key + "z"] = score.sum() / max((sums @ sums) ** 0.5, 1)
                center = (x[keep][a] + x[keep][b]) / (2 * w)
                if np.any(center < 0.5):
                    o[key + "left"] = np.mean(score[center < 0.5]) * 0.5 + 0.5
                if np.any(center >= 0.5):
                    o[key + "right"] = np.mean(score[center >= 0.5]) * 0.5 + 0.5
    if "colorn" in o and o["colorn"] >= 30:
        o.update(diagnostic(im, x, y, m, c, v, s, dist, used))
    return o


def conditional(x, y, m, c, f):
    n = len(x)
    if n < 50:
        return [n, np.nan, np.nan, np.nan]
    # regress response ranks and colour on smooth midpoint magnitude and position
    u, v = x - 0.5, y - 0.5
    mag = (m - m.mean()) / m.std()
    a = np.array(
        [
            np.ones(len(x)),
            mag,
            mag**2,
            mag**3,
            u,
            v,
            u * u,
            v * v,
            u * v,
            u**3,
            v**3,
            u * v * v,
            v * u * u,
            mag * u,
            mag * v,
            mag * (u * u + v * v),
        ]
    ).T
    b = np.c_[rankdata(f), c]
    e = b - a @ np.linalg.lstsq(a, b, rcond=None)[0]
    direction = -np.prod(e, axis=1)
    rho = -np.corrcoef(e.T)[0, 1]
    blocks = (x * 6).astype(int) + (y * 6).astype(int) * 6
    r = np.bincount(blocks, weights=direction)
    sig = r.sum() / (np.linalg.norm(r) + 1e-8)
    return [
        n,
        round(rho, 5),
        round(sig, 4),
        round(np.corrcoef(rankdata(f), -m)[0, 1], 5),
    ]


def diagnostic(im, x, y, m, c, data, s, near, used):
    H, W = im.shape
    # Measure peak over centered 3×3, minus median of staggered sky annulus.
    xi = np.rint(x).astype(int)
    yi = np.rint(y).astype(int)

    def signal(dx, dy):
        core = np.array(
            [im[yi + dy + i, xi + dx + j] for i in range(-1, 2) for j in range(-1, 2)]
        ).max(axis=0)
        sky = np.array(
            [
                im[yi + dy + i, xi + dx + j]
                for i in range(-6, 7, 2)
                for j in range(-6, 7, 2)
                if i * i + j * j > 20
            ]
        )
        return core - np.median(sky, axis=0)

    flux = signal(0, 0)
    fake = signal(-12, 10)
    strict = (near > 2 * s) & (data[:, 5] < 0.08) & (data[:, 7] < 0.08)
    if strict.sum() < 50:
        return {}
    cutoff = np.median(m[strict])
    out = {}
    for label, z, q in [
        ("all", strict, flux),
        ("unused", strict & ~used, flux),
        ("bright", strict & (m < cutoff), flux),
        ("faint", strict & (m >= cutoff), flux),
        ("shift", strict, fake),
    ]:
        out.update(
            dict(
                zip(
                    [label + "_" + f for f in ["n", "rho", "z", "mag"]],
                    conditional(x[z] / W, y[z] / H, m[z], c[z], q[z]),
                )
            )
        )
    return out


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    meta = pd.read_csv(here / "inputs.csv")
    response.initialize(Path(sys.argv[1]))
    from types import SimpleNamespace

    with multiprocessing.get_context("fork").Pool(3) as pool:
        out = pd.DataFrame(
            pool.map(
                run,
                [SimpleNamespace(**r) for r in meta.to_dict("records")],
                chunksize=2,
            )
        )
    wanted = [
        "plate",
        "scale",
        "stars",
        "colorn",
        "colorsmall",
        "colorbig",
        "colornull",
        "colorp",
        "colorz",
        "colorleft",
        "colorright",
        "magn",
        "magsmall",
        "magbig",
        "magp",
        "magnull",
        "isocolorn",
        "isocolorsmall",
        "epochcolorn",
        "epochcolorsmall",
    ]
    out = out[
        wanted + [k for k in out if k.endswith(("_wins", "_pairs", "_rho", "_n", "_z"))]
    ]
    out.to_csv("contrasts.csv", index=False, float_format="%.9g")
