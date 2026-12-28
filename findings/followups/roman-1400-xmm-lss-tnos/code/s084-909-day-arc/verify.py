"""Replay fitted paths, native-position photometry and matched control ranks."""

from fit import *
from scipy.ndimage import map_coordinates
import hashlib


def daily(meta, z, w, mask=None, cap=3.5, daycap=4.60):
    good = np.isfinite(z) & np.isfinite(w) & (w > 0.0)
    if mask is not None:
        good = good & mask[:, None, None]
    ss = np.where(good, np.clip(z, -cap, cap), 0.0)
    ww = np.where(good, w, 0.0)
    date = meta.date.to_numpy()
    calendar = np.unique(date)
    U = []
    V = []
    nu = []
    for key in calendar:
        sel = date == key
        U.append((ss[sel] * ww[sel]).sum(0))
        V.append((ww[sel] ** 2).sum(0))
        nu.append(good[sel].sum(0))
    U = np.stack(U)
    V = np.stack(V)
    nu = np.stack(nu)
    lim = np.sqrt(V) * daycap
    clipped = np.clip(U, -lim, lim)
    den = V.sum(0) ** 0.5
    score = np.where(den > 0, clipped.sum(0) / np.maximum(den, 1.0e-12), np.nan)
    return score, nu.sum(0), (nu > 0).sum(0), (U > 0).sum(0), U, V, calendar


def compare(name, a, b, tol=1.0e-5):
    v = np.nanmax(np.abs(np.asarray(a) - np.asarray(b)))
    if v > tol:
        raise ValueError((name, v, tol))


def counts(image, psf, dx, dy, sky):
    # The input is a 31 by 31 crop of the archived native image.
    y, x = np.indices((23, 23)).reshape(2, -1) - 11
    center = np.array([15.0 + dx, 15.0 + dy])
    u, v = np.floor(center).astype(int)
    a, b = center - [u, v]
    assert min(u, v) >= 11 and max(u, v) <= 19
    r = image[y + v, x + u].astype(float)
    p = map_coordinates(psf, [y + 13.0 - b, x + 13.0 - a], order=3, mode="constant")
    design = np.column_stack([np.ones(len(x)), x, y])
    q = np.linalg.qr(design)[0]
    ps = p - q @ (q.T @ p)
    amp = (r @ ps) / (ps @ ps)
    se = sky / np.sqrt(ps @ ps)
    return amp, se


def run(stage, tiles):
    d = base / stage
    a = pd.read_csv(d / "frames.csv")
    scores = pd.read_csv(d / "tests.csv")
    refs = pd.read_csv(d / "same_sky.csv")
    off = pd.read_csv(d / "translated.csv")
    assert len(off) == 2777 and np.all(off.loc[0, ["east", "north"]].values == 0)
    mod = "train" if stage in ["search", "test2024"] else "joint"
    m = pd.read_csv(base / "models.csv").set_index("model").loc[mod]
    z = m[["x", "y", "z", "vx", "vy", "vz"]].to_numpy(float)
    p = pred(z, a.tdb.to_numpy(), a[["ox", "oy", "oz"]].values)
    compare(
        "forecast", norm(axes(a.rom0.values, a.dec0.values)[0] - p) * sec, 0.0, 1.0e-4
    )
    valid = a[np.isfinite(a.S)].copy().reset_index(drop=True)
    flag = valid.band.eq("i")
    q = valid
    f = []
    err = []
    for r in q.itertuples(index=False):
        if stage=="test2023":
            # Inconclusive season. Verify reduced amplitudes here and use rebuild.py for pixels.
            f.append(r.flux)
            err.append(r.err)
            continue
        x, y, img, psf = tiles[r.tile]
        amp, se = counts(img, psf, r.centerX - x, r.centerY - y, r.sky)
        f.append(amp)
        err.append(se)
    z = (np.array(f) / err - q.med.values) / q.noise_scale.values
    w = (
        10 ** (0.4 * (q.z0.values - np.where(flag, 24.0, 24.5)))
        / err
        / q.noise_scale.values
    )
    compare("measured", z, q.S, 5.0e-5)
    compare("weight", w, q.w, 1.0e-5)

    def score(mask=None):
        return daily(q, z[:, None, None], w[:, None, None], mask)

    primary = score()
    obs, n, days, pos = [v.item() for v in primary[:4]]
    ctrl = off[off.use.astype(bool) & off.index.to_series().ne(0)]
    compare(
        "five scores",
        [
            obs,
            score(flag.values)[0].item(),
            score(~flag.values)[0].item(),
            np.nanmin(ctrl.score),
            np.nanmax(ctrl.score),
        ],
        scores.iloc[0][["score", "i", "r", "minimum", "maximum"]].values.astype(float),
        1.0e-4,
    )
    assert [n, days, pos, len(ctrl)] == scores.iloc[0][
        ["frames", "days", "positive", "nctrl"]
    ].tolist()
    pairs = pd.read_csv(d / "reference_pairs.csv")
    flux = np.full(len(q), np.nan)
    noise = flux.copy()
    for j, r in q.iterrows():
        g = pairs[pairs.on == r.tile].copy()
        g = g[np.isfinite(g.offerr) & np.isfinite(g.offflux) & (g.offerr > 0.0)]
        if not len(g):
            continue
        a0 = 10 ** (0.4 * (r.z0 - 24.0))
        wt = 1.0 / g.offerr.to_numpy() ** 2
        flux[j] = (f[j] - r.med * err[j]) / a0 - np.average(g.offflux, weights=wt)
        noise[j] = np.hypot(err[j] * r.noise_scale / a0, wt.sum() ** -0.5)
    s = flux / noise
    wt = np.where(flag, 1.0, 10 ** (-0.2)) / noise
    paired = daily(q, s[:, None, None], wt[:, None, None])
    paired0, n1, days1 = [v.item() for v in paired[:3]]
    cc = off[off.use_paired.astype(bool)]
    compare(
        "paired",
        [paired0, cc.paired.min(), cc.paired.max()],
        refs.iloc[0][["score", "minimum", "maximum"]].values.astype(float),
        1.0e-4,
    )
    assert [n1, days1, len(cc)] == refs.iloc[0][["n", "nights", "nctrl"]].tolist()
    jack = [score(q.date.ne(t).values)[0].item() for t in q.date.unique()]
    compare(
        "date deletion", min(jack), pd.read_csv(d / "drop_date.csv").score.min(), 1.0e-4
    )
    if stage.startswith("test"):
        eligible = n >= 25 and days >= 8 and pos >= 6
        passed = (
            eligible
            and obs > 5.5
            and obs > np.abs(ctrl.score).max()
            and min(score(flag.values)[0].item(), score(~flag.values)[0].item()) > 1.5
        )
        assert passed == scores.passes.iloc[0]
        print(stage, "held test passed", passed)
    print(
        stage,
        "fixed score %.3f" % obs,
        "nights",
        days,
        "positive",
        pos,
        "null max %.3f / %d" % (np.abs(ctrl.score).max(), len(ctrl)),
    )
    print(
        stage,
        "same-sky score %.3f" % paired0,
        "nights",
        days1,
        "null max %.3f / %d" % (np.abs(cc.paired).max(), len(cc)),
    )


def main():
    q, im, p, j = read_stamps()
    tiles = {r.tile: (r.x0, r.y0, im[r.Index], p[r.Index]) for r in q.itertuples()}
    a = pd.read_csv(base / "late" / "frames.csv")
    li = np.loadtxt(base / "late" / "images.csv", delimiter=",")
    lp = np.loadtxt(base / "late" / "psf.csv", delimiter=",")
    for r in a.itertuples():
        tiles[r.tile] = (
            *li[r.Index, :2],
            li[r.Index, 2:].reshape(31, 31),
            lp[r.Index].reshape(27, 27),
        )
    stages = ["search", "test2024", "late"]
    stages.append("test2023")
    for stage in stages:
        run(stage, tiles)
    if "quick" not in sys.argv:
        solve_all()


if __name__ == "__main__":
    main()
