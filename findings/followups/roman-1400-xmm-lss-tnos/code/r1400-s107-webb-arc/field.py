"""Post hoc forced-photometry check of the registered motion.
The original search aligned all five peaks to the first NIRCam exposure. Apply
only the field registration between that reference and each detector. No target
centroid or flux is used to move a locked forecast in this check.
"""

from extract import *


def evaluate():
    d = pd.read_csv(base / "nircam.csv")
    p = pd.read_csv(base / "predictions.csv").set_index("obs_id").loc[d.obs_id]
    assert np.max(np.abs(d.pra.to_numpy() - p.pra.values)) < 1.0e-11
    d["east"] = d.pwcs_e - d.pwcs_e.iloc[0]
    d["north"] = d.pwcs_n - d.pwcs_n.iloc[0]
    v = np.arange(-220, 221) * 0.025
    x, y = np.meshgrid(v, v, indexing="ij")
    r = np.hypot(x, y)
    take = (r >= 0.35) & (r <= 5.50)
    trial = np.vstack([np.zeros((1, 2)), np.column_stack([x[take], y[take]])])
    scores = []
    coverage = []
    points = []
    for a in d.itertuples(index=False):
        z, info, _, w = loads(a)
        cos = np.cos(np.deg2rad(a.pde))
        ra = a.pra + (trial[:, 0] + a.east) / cos / 3600.0
        de = a.pde + (trial[:, 1] + a.north) / 3600.0
        x, y = w.all_world2pix(ra, de, 0)
        uv = [y - info["y1"], x - info["x1"]]
        sn = map_coordinates(z["z"].astype("f4") / 20.0, uv, order=1, cval=0)
        mask = (
            map_coordinates(z["coverage"].astype("f4") / 250.0, uv, order=1, cval=0)
            > 0.55
        )
        scores.append(np.where(mask, sn, 0))
        coverage.append(mask)
        points.append(
            [
                a.obs_id,
                a.east,
                a.north,
                x[0],
                y[0],
                mask[0],
                sn[0] if mask[0] else np.nan,
            ]
        )
    pd.DataFrame(
        points, columns=["obs_id", "east", "north", "x", "y", "covered", "forced"]
    ).to_csv("field_positions.csv", index=False)
    f = np.stack(scores, axis=1)
    m = np.stack(coverage, axis=1)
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
        for sign in (1, -1):
            x = f[:, idx] * sign
            totals = x.sum(1) / np.sqrt(np.maximum(1, n))
            clip = np.clip(x, -6.0, 6.0).sum(1) / np.sqrt(np.maximum(1, n))
            count = (x > 4.5).sum(1)
            rows.append(
                dict(
                    group=tag,
                    sign=sign,
                    usable=n[0],
                    positive=(x[0] > 0).sum(),
                    gt45=count[0],
                    gt45_max=count[1:][equal].max(),
                    min=x[0, m[0, idx]].min(),
                    median=np.median(x[0, m[0, idx]]),
                    equal=equal.sum(),
                    raw=totals[0],
                    raw_max=totals[1:][equal].max(),
                    clip6=clip[0],
                    clip6_max=clip[1:][equal].max(),
                    clip6_exceed=(clip[1:][equal] >= clip[0]).sum(),
                )
            )
    out = pd.DataFrame(rows)
    print(out.round(3).to_string(index=False))
    out.to_csv("field_scores.csv", index=False)


if __name__ == "__main__":
    os.chdir(sys.argv[1] if len(sys.argv) > 1 else "scratch")
    evaluate()
