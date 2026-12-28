"""Recompute profile fits, including date, frame-correlation and PSF tests.

Native-pixel fits run offline. To include difference-image fits, first run
gallery.py and then pass its cache directory here. Profile movement is a
sensitivity check. The correlated pixels are not separate significance trials.
"""

from fit import *
from scipy.linalg import solve_triangular


def covariance(a, mode):
    n = a["nR"]
    f = a["fun"]
    j = a["jac"]
    q = a["d"].iloc[:n]
    sig = q.sig.to_numpy()
    rows = np.array([x.split("_") for x in q.label])
    clusters = {
        "ut": np.floor(q.tdb.values - 0.0008),
        "pass": rows[:, 0].astype("U11"),
        "chip": rows[:, 2],
        "filter": rows[:, 3],
    }
    if mode == "nominal":
        return
    cases = {
        "shared": {"pass": 0.010, "ut": 0.012, "chip": 0.008},
        "large": {"pass": 0.025, "ut": 0.020, "chip": 0.016, "filter": 0.016},
        "common": {"ut": 0.040},
    }
    C = np.diag(sig**2)
    for key, s in cases[mode].items():
        z = clusters[key]
        C += s * s * (z[None, :] == z[:, None])
    W = np.kron(
        solve_triangular(np.linalg.cholesky(C), np.diag(sig), lower=True), np.eye(2)
    )

    def alter(arg):
        v = arg.copy()
        v[: 2 * n] = W @ arg[: 2 * n]
        return v

    a["fun"] = lambda g: alter(f(g))
    a["jac"] = lambda g: alter(j(g))


def paired(folder, use_late=False):
    k = "S084"
    sources = [k + "-2025-calibrate", k + "-2024-all"]
    if (base / "three-basis.csv").exists():  # Include only seasons that passed.
        sources.append(k + "-2023-joint")
    if use_late:
        sources.append(k + "-2025-late")
    frames = []
    images = []
    psfs = []
    jac = []
    for name in sources:
        full = folder / name
        table = pd.read_csv(str(full) + "-paired.csv")
        skyq = pd.read_csv(full.with_suffix(".csv"))
        skyq = skyq[skyq.role == "on"].set_index("tile").loc[table.tile]
        b = np.load(str(full) + "-sky.npz")
        pix = b["images"]
        step = float(b["step"])
        h = pix.shape[-1] // 2
        stage = {
            "S084-2025-calibrate": "search",
            "S084-2024-all": "test2024",
            "S084-2025-late": "late",
            "S084-2023-joint": "test2023",
        }[name]
        meta = (
            pd.read_csv(base / stage / "frames.csv").set_index("tile").loc[table.tile]
        )
        ts = meta.tdb.values
        ob = meta[["ox", "oy", "oz"]].values
        for j, r in table.iterrows():
            if r.nref < 1 or not np.isfinite(r.err) or not r.err > 0:
                continue
            d = pix[j, 3] - pix[j, 4]
            ps = pix[j, 5]
            cut = slice(h - 15, h + 16)
            crop = slice(h - 13, h + 14)
            on = (pix[j, 2] > 0.995) & (pix[j, 6] > 0.995)
            if np.mean(on[crop, crop]) < 0.985:
                continue
            q = skyq.loc[r.tile]
            i = d[cut, cut].astype(float)
            P = ps[crop, crop].astype(float)
            sigma = r.err * (P**2).sum() ** 0.5
            # A direct flux error under the native PSF becomes the matched
            # amplitude error used here to reduce smoothing-induced overweight.
            frames.append(
                dict(
                    tile=r.tile,
                    mjd=r.t,
                    date=r.date,
                    band=r.band,
                    ra0=q.ra,
                    de0=q.de,
                    xmid=24.0,
                    ymid=24.0,
                    native_sig=sigma,
                    eff_sig=sigma,
                    z0=24.0,
                    tdb=ts[j],
                    ox=ob[j, 0],
                    oy=ob[j, 1],
                    oz=ob[j, 2],
                    season=int(name.split("-")[1]),
                )
            )
            images.append(i)
            psfs.append(P)
            jac.append(-np.eye(2) / step)
    return pd.DataFrame(frames), np.array(images), np.array(psfs), np.array(jac)


def stress(model, tag, arrays, prior, drop=(), method=None):
    q, im, psf, J = arrays
    alt = method is not None
    work = q.copy()
    sel = np.ones(len(q), bool)
    if tag.startswith("omit_"):
        sel = q.date.values != tag[5:]
    if tag.startswith("only"):
        sel = q.season.values == int(tag[4:])
    if tag == "drop2":
        dates = ["2025-09-16", "2025-11-09"] if alt else drop
        sel = ~q.date.isin(dates).to_numpy()
    if tag in ["dropSep", "drop2025sep"]:
        sel = q.date.to_numpy() != "2025-09-16"
    if tag in ["i", "r"]:
        sel = q.band.to_numpy() == tag
    if tag == "split":
        work["band"] = work.band + "_" + work.season.astype(str)
    loss = "linear" if tag == "linear" else "soft_l1"
    radius = {"tight": 8, "wide": 14}.get(tag, 12 if alt and method != "native" else 11)
    # Both additional F129 detections are point sources, hence roman_tight = all.
    a = prep(
        "S084",
        work,
        im,
        psf,
        J,
        sel,
        rad=radius,
        inflate=1.8 if tag == "inflate" else 1.0,
        include_extra=tag not in ["roman_orig", "n73"],
        floor=0.020 if tag in ["roman20", "floor20"] else 0.009,
    )
    if tag in ["shared", "large", "common"]:
        covariance(a, tag)
    if alt or model != "train":
        z0 = prior[["x", "y", "z", "vx", "vy", "vz"]].to_numpy(float)
        a["g0"][:6] = np.linalg.solve(a["basis"], z0 - a["z"])
        Fi, Fr = (0.75, 0.64) if alt else (prior.Fi, prior.Fr)
        a["g0"][6:] = [Fi if wr[0] == "i" else Fr for wr in a["bands"]]
    out, z, A, g, C = fit("S084", a, tag=tag, report=False, loss=loss, save=False)
    return out, z, A


def compare_case(label, out, z, r):
    assert out.use.sum() == (r.kept if "kept" in r else r.n)
    expected = r[
        (
            ["x", "y", "z", "vx", "vy", "vz"]
            if "x" in r
            else ["sx", "sy", "sz", "vx", "vy", "vz"]
        )
    ].to_numpy(float)
    delta = norm(directions(z, out) - directions(expected, out)) * sec
    print(
        label,
        out.use.sum(),
        "frames, largest angular difference",
        format(delta.max(), ".7f"),
        "arcsec",
        flush=True,
    )
    assert np.max(delta) < 0.002


def native(model, prior, arrays):
    q = arrays[0]
    sel = q.season >= prior.loc[model, "earliest"]
    block = (q[sel].copy(), *[a[sel.values] for a in arrays[1:]])
    cases = pd.read_csv(base / (model + "-sensitivity.csv"))
    strongest = []
    for _, r in cases.iterrows():
        out, z, A = stress(model, r.tag, block, prior.loc["train"], strongest)
        if not strongest:
            strongest = out[out.use].groupby("date").d2.sum().nlargest(2).index.tolist()
        compare_case(model + " " + r.tag, out, z, r)


def alternatives(prior, arrays, cache=None):
    cases = pd.read_csv(base / "alternative.csv")
    for method, subset in cases.groupby("method"):
        if method == "native":
            data = arrays
        elif cache is None:
            continue
        else:
            data = paired(cache, method == "pairedlate")
        for _, r in subset.iterrows():
            out, z, A = stress("all", r.model, data, prior.iloc[-1], method=method)
            compare_case(method + " " + r.model, out, z, r)


def main():
    prior = pd.read_csv(base / "models.csv").set_index("model")
    arrays = read_stamps()
    cache = None
    for opt in sys.argv[1:]:
        if Path(opt, "gallery").is_dir():
            cache = Path(opt, "gallery")
    if not set(sys.argv).intersection([*prior.index, "alternative"]):
        models = list(prior.index)
        do_alt = True
    else:
        models = [key for key in prior.index if key in sys.argv]
        do_alt = "alternative" in sys.argv
    for name in models:
        native(name, prior, arrays)
    if do_alt:
        alternatives(prior, arrays, cache)


if __name__ == "__main__":
    main()
