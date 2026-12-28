"""Negative images and same-quantization controls on the same detector stamps."""

from extract import *


def sign_peaks(a, info, w, r, sign):
    z = a["z"].astype("f4") * (sign / 20.0)
    good = a["coverage"].astype("f4") / 250.0 > 0.55
    y, x = np.where((z > 4.5) & (z == maximum_filter(z, 5)) & good)
    valid = (y > 0) & (x > 0) & (y < z.shape[0] - 1) & (x < z.shape[1] - 1)
    y, x = y[valid], x[valid]

    def sub(l, m, h):
        return np.clip(0.5 * (l - h) / np.minimum(l + h - 2.0 * m, -1.0e-5), -0.7, 0.7)

    u = x + sub(z[y, x - 1], z[y, x], z[y, x + 1]) + info["x1"]
    v = y + sub(z[y - 1, x], z[y, x], z[y + 1, x]) + info["y1"]
    ra, de = w.all_pix2world(u, v, 0)
    return np.c_[(ra - r.pra) * np.cos(np.radians(r.pde)) * 3600, (de - r.pde) * 3600]


def evaluate():
    d = pd.read_csv(base / "nircam.csv")
    u = np.arange(-220, 221) * 0.025
    x, y = np.meshgrid(u, u, indexing="ij")
    radius = np.hypot(x, y)
    choose = (radius >= 0.35) & (radius <= 5.5)
    xy = np.vstack([np.zeros((1, 2)), np.column_stack([x[choose], y[choose]])])
    hit = []
    scores = []
    coverage = []
    for r in d.itertuples(index=False):
        a, info, _, w = loads(r)
        # Exact WCS reprojection for every translated track, identical quantization everywhere.
        cos = np.cos(np.radians(r.pde))
        px, py = w.all_world2pix(
            r.pra + xy[:, 0] / (cos * 3600), r.pde + xy[:, 1] / 3600, 0
        )
        coords = [py - info["y1"], px - info["x1"]]
        sn = map_coordinates(a["z"].astype("f4") / 20.0, coords, order=1, cval=0)
        good = (
            map_coordinates(a["coverage"].astype("f4") / 250.0, coords, order=1, cval=0)
            > 0.55
        )
        scores.append(np.where(good, sn, 0.0))
        coverage.append(good)
        matches = []
        for sign in (1, -1):
            v = sign_peaks(a, info, w, r, sign)
            matches.append(
                cKDTree(v).query(xy, distance_upper_bound=r.limit)[0] < r.limit
            )
        hit.append(np.stack(matches, axis=1))
    f = np.stack(scores, axis=1)
    m = np.stack(coverage, axis=1)
    h = np.stack(hit, axis=1)
    sets = {
        "discovery": d.subset == "train",
        "interleaved": d.subset == "test",
        "visit002": d.visit.str.endswith("002"),
        "visit012": d.visit.str.endswith("012"),
        "joint_test": d.subset != "train",
        "all": d.subset.notna(),
    }
    rows = []
    for tag, idx in sets.items():
        n = m[:, idx].sum(1)
        equal = n[1:] >= n[0]
        for j, sign in enumerate([1, -1]):
            a = h[:, idx, j].sum(1)
            x = f[:, idx] * sign
            totals = x.sum(1) / np.sqrt(np.maximum(1, n))
            clip = np.clip(x, -6.0, 6.0).sum(1) / np.sqrt(np.maximum(1, n))
            rows.append(
                dict(
                    group=tag,
                    sign=sign,
                    usable=n[0],
                    positive=(x[0] > 0).sum(),
                    peaks=a[0],
                    best=a[1:].max(),
                    equal=equal.sum(),
                    best_equal=a[1:][equal].max(),
                    raw=totals[0],
                    raw_max=totals[1:][equal].max(),
                    clip=clip[0],
                    clip_max=clip[1:][equal].max(),
                    clip_exceed=(clip[1:][equal] >= clip[0]).sum(),
                )
            )
    out = pd.DataFrame(rows)
    print(out.round(3).to_string(index=False))
    out.to_csv("signed.csv", index=False)


if __name__ == "__main__":
    os.chdir(sys.argv[1] if len(sys.argv) > 1 else "scratch")
    evaluate()
