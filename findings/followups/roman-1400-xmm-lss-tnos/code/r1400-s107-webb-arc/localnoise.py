"""Local noise estimates, masked-pixel counts and alternate detection thresholds."""

from extract import *


def local_noise():
    q = pd.read_csv(base / "nircam.csv")
    rows = []
    for r in q.itertuples(index=False):
        a, d, h, w = loads(r)
        v = a["z"].astype("f4") / 20.0
        good = a["coverage"].astype("f4") / 250.0 > 0.55
        yy, xx = np.indices(v.shape)
        radius = (
            np.hypot(xx + d["x1"] - d["det_x"], yy + d["y1"] - d["det_y"]) * d["pix"]
        )
        use = good & (radius > 0.35) & (radius <= 5.50)
        sample = v[use]
        loc = med(sample)
        scatter = mad(sample)
        center = radius <= 0.10
        dq = a["dq"][center]
        nfin = np.isfinite(a["im"][center]).sum()
        rows.append(
            dict(
                obs_id=r.obs_id,
                visit=r.visit,
                subset=r.subset,
                passband=r.band,
                ncenter=center.sum(),
                finite=nfin,
                cleardq=(dq == 0).sum(),
                unusable=((dq & 1) != 0).sum(),
                dq_modes=" ".join(str(int(x)) for x in np.unique(dq)),
                sky_median=loc,
                sky_mad=scatter,
                forced=(r.snr0 - loc) / scatter if r.coverage > 0.55 else np.nan,
                peak=(r.snr_peak - loc) / scatter if r.found else np.nan,
            )
        )
    a = pd.DataFrame(rows)
    print(
        a[a.finite == 0][
            ["obs_id", "ncenter", "finite", "cleardq", "unusable", "dq_modes"]
        ].to_string(index=False)
    )
    for fld in ["sky_mad", "forced", "peak"]:
        print(fld, a[fld].min(), a[fld].median(), a[fld].max())
    for t in (3.0, 4.5, 5.0, 7.0, 10.0):
        print(
            "threshold",
            t,
            "local counts",
            [
                (name, int((g.forced > t).sum()), int((g.peak > t).sum()))
                for name, g in a.groupby(["visit", "subset"])
            ],
        )
    a.to_csv("localnoise.csv", index=False)


if __name__ == "__main__":
    os.chdir(sys.argv[1] if len(sys.argv) > 1 else "scratch")
    local_noise()
