"""Optional replay of the 2025 search, including the complete translated scans.

Read the original 32 images with rebuild.py first. A Linux C++ compiler is
needed only for this high-throughput grid sweep. No chip from 2024 or 2023 is
read here. The stored basis was constructed from the Roman detections alone.
"""

from rebuild import *
from dynamics import *
from fit import roman, seed_model
from scipy.ndimage import maximum_filter
from scipy.signal import fftconvolve
from numpy.polynomial import chebyshev as cheb
import ctypes as ct
import subprocess, tempfile
import rebuild as rb

directory = base / "search"


def bank():
    d = pd.read_csv(directory / "grids.csv")
    basis = np.loadtxt(directory / "basis.csv", delimiter=",").reshape((6, len(d), 2))
    aux = np.loadtxt(directory / "nonlinear.csv", delimiter=",")
    prior = np.loadtxt(directory / "initial.csv", delimiter=",")
    draws = np.loadtxt(directory / "pca_draws.csv", delimiter=",")
    return dict(
        k="S084",
        rows=d,
        bounds=d,
        basis=basis,
        origin=d[["u", "v"]].values,
        m=draws[:, :3],
        p=pd.DataFrame({"vr": draws[:, 3]}),
        aux=aux,
        prior=prior,
        s=np.loadtxt(directory / "radii.csv", delimiter=","),
    )


def projection(tiles):
    out = {}
    values = []
    for j, r in enumerate(tiles.itertuples(index=False)):
        if r.status != "search":
            continue
        key = rb.manifest.loc[r.tile]
        meta, psf = recalc(key)
        z, b, d = project(key, r, meta, psf)
        out[r.tile] = [z, b]
        d.update(z0=key.z0)
        values.append(d)
    return out, pd.DataFrame(values)


def compile_core(dest):
    global FN
    obj = Path(dest) / "motion.so"
    subprocess.run(
        [
            "c++",
            "-O3",
            "-march=native",
            "-std=c++17",
            "-shared",
            "-fPIC",
            str(base / "stack.cpp"),
            "-o",
            str(obj),
        ],
        check=True,
    )
    I, F, P = ct.c_int, ct.c_float, ct.c_void_p
    FN = ct.CDLL(str(obj.resolve())).score
    FN.argtypes = [I, I, I, I, F, F, F, P, P, P, P, P]
    FN.restype = None


def skydir(grid, x, y):
    a, e, n = axes(grid.ra, grid.dec)
    u = ((grid.nx - 1) / 2 - x) * grid.pix / sec
    v = (y - (grid.ny - 1) / 2) * grid.pix / sec
    return unit(a + u[..., None] * e + v[..., None] * n)


def regpoly(grid, w, info, nx, ny, degree=4):
    # Transform the gnomonic sky grid to native pixels with explicit residual checks.
    def coords(t):
        u, v = np.meshgrid(t, t)
        xy = np.stack((u, v), axis=-1).reshape(-1, 2)
        a, b = ang(
            skydir(
                grid,
                (xy[:, 0] + 1) * (grid.nx - 1) / 2,
                (xy[:, 1] + 1) * (grid.ny - 1) / 2,
            )
        )
        uv = np.column_stack(w.all_world2pix(a, b, 0, quiet=True))
        uv += np.array([info["dx"], info["dy"]])
        return xy, uv

    fit, px = coords(np.linspace(-1, 1, 28))
    valid = (
        (px[:, 0] > -100)
        & (px[:, 0] < nx + 100)
        & (px[:, 1] > -100)
        & (px[:, 1] < ny + 100)
    )
    if valid.sum() < 20:
        raise ValueError("little to no coverage")
    terms = cheb.chebvander2d(*fit.T, [degree, degree])
    coeff = np.linalg.lstsq(terms[valid], px[valid], rcond=None)[0].reshape(
        (degree + 1, degree + 1, 2)
    )
    check, test = coords(np.linspace(-0.971, 0.971, 25))
    r = cheb.chebvander2d(*check.T, [degree, degree]) @ coeff.reshape((-1, 2)) - test
    good = (
        (test[:, 0] > 3)
        & (test[:, 0] < nx - 3)
        & (test[:, 1] > 3)
        & (test[:, 1] < ny - 3)
    )
    err = np.linalg.norm(r[good], axis=1).max()
    if err > 0.003:
        if degree < 7:
            return regpoly(grid, w, info, nx, ny, degree + 1)
        raise ValueError(f"large interpolation error {err} px")
    x = cheb.chebvander(np.linspace(-1, 1, grid.nx), degree).astype("f4")
    y = cheb.chebvander(np.linspace(-1, 1, grid.ny), degree).astype("f4")
    xx, yy = [(y @ a.T.astype("f4")) @ x.T for a in np.moveaxis(coeff, -1, 0)]
    return xx, yy, err


def matched(psf):
    u = np.arange(len(psf)) - len(psf) // 2
    sigma = 1.0 / np.sqrt(4 * np.pi * np.sum(psf**2))
    v = np.exp(-0.5 * (u / max(5, 3.5 * sigma)) ** 2)
    b = v[:, None] * v[None, :]
    kernel = psf - b / b.sum()
    kernel /= np.sum(kernel * psf)
    return kernel.astype("f4")


def native(im, kernel, xx, yy):
    ny, nx = im.shape
    mask = (xx > 19) & (xx < nx - 20) & (yy > 19) & (yy < ny - 20)
    if mask.sum() < 2000:
        raise ValueError("off edge of chip")
    x1 = max(0, int(xx[mask].min()) - 28)
    x2 = min(nx, int(xx[mask].max()) + 29)
    y1 = max(0, int(yy[mask].min()) - 28)
    y2 = min(ny, int(yy[mask].max()) + 29)
    v = im[y1:y2, x1:x2].astype("f4")
    # Corrupt pixels, charge bleeds or mast-flat masks
    v -= np.nanmedian(v[::8, ::8])
    medsig = robust(v[::7, ::7])
    bad = (~np.isfinite(v)) | (v < -25 * medsig) | (v > 20000)
    v[bad] = 0
    flux = fftconvolve(v, kernel, mode="same")
    scene = map_coordinates(
        flux, [yy - y1, xx - x1], order=3, mode="constant", cval=0.0
    )
    mask &= ~map_coordinates(
        maximum_filter(bad, size=17),
        [yy - y1, xx - x1],
        order=0,
        mode="constant",
        cval=True,
    )
    return scene, mask, float(medsig)


def solve(d, z0, report=False, maxiter=15):
    t = d.tdb.values
    ob = np.ascontiguousarray(d[["ox", "oy", "oz"]].to_numpy())
    h, e, n = axes(d.ra.values, d.de.values)
    err = d.sig.values[:, None]

    def calc(z):
        return tangent(pred(z, t, ob) - h, e, n) / err

    def raw(z):
        return calc(z).ravel()

    def jac(z):
        ds = np.array([1.0e-6] * 3 + [1.0e-8] * 3)
        return np.column_stack(
            [(raw(z + v) - raw(z - v)) / (2 * s) for v, s in zip(np.diag(ds), ds)]
        )

    result = least_squares(
        raw, z0, jac=jac, x_scale="jac", max_nfev=maxiter, xtol=2.0e-14, ftol=1.0e-12
    )
    z = result.x
    res = calc(z)
    J = result.jac
    l, s, hv = np.linalg.svd(J, full_matrices=False)
    basis = hv.T / s
    d = d.copy().reset_index(drop=True)
    d[["dra", "dde"]] = res * err
    d["chi2"] = (res * res).sum(axis=1)
    if report:
        print(
            "orbit",
            len(d),
            round(d.chi2.sum(), 2),
            "dof",
            2 * len(d) - 6,
            "aeq",
            np.round(elements(z[None, :])[0], 5),
            "nfev",
            result.nfev,
            flush=True,
        )
    return z, basis, d


def poly(u):
    a, b, c = u.T
    return np.column_stack(
        [
            np.ones_like(a),
            a,
            b,
            c,
            a * a,
            b * b,
            c * c,
            a * b,
            a * c,
            b * c,
            a**3,
            b**3,
            a * a * b,
            a * b * b,
        ]
    )


def cform(a):
    return np.ascontiguousarray(a, dtype="f4")


def score(pars, xyz, kclip=4.25, dclip=4.6, mindates=None):
    nc = pars["nc"]
    if mindates is None:
        mindates = pars["mindates"]
    a = cform(xyz)
    o = np.zeros((len(xyz), nc), dtype="f4")
    FN(
        len(a),
        len(pars["f"]),
        nc,
        mindates,
        pars["minw"],
        kclip,
        dclip,
        a.ctypes.data,
        pars["par"].ctypes.data,
        pars["ptr"].ctypes.data,
        pars["sx"].ctypes.data,
        o.ctypes.data,
    )
    return o


def model(bank, x):
    u = x / bank["s"][:3]
    return np.column_stack([x, poly(u) @ bank["aux"]])


def trials(bank, step=0.42, radius=3.85, chunk=16, vrmargin=0.18):
    scale = bank["s"][:3]
    axis = [
        np.arange(-int(radius * s / step), int(radius * s / step) + 1) * step
        for s in scale
    ]
    y, z = np.meshgrid(*axis[1:], indexing="ij")
    raw = np.column_stack([y.ravel(), z.ravel()])
    quad = ((raw / scale[1:]) ** 2).sum(axis=1)
    m = bank["m"][:, :3]
    p = bank["p"]
    vr = p.vr.values
    u = np.linalg.lstsq(np.column_stack([np.ones(len(m)), m]), vr, rcond=None)[0]
    lo, hi = vr.min() - vrmargin * np.ptp(vr), vr.max() + vrmargin * np.ptp(vr)
    vz = (raw / scale[1:]) @ u[2:] + u[0]
    for j in range(0, len(axis[0]), chunk):
        q = []
        for x in axis[0][j : j + chunk]:
            a = x / scale[0]
            take = (
                (quad <= radius**2 - a * a)
                & (vz + a * u[1] >= lo)
                & (vz + a * u[1] <= hi)
            )
            if take.any():
                q.append(np.column_stack([np.full(take.sum(), x), raw[take]]))
        if q:
            yield model(bank, np.vstack(q))


def project(r, grid, info, psf):
    a, h, im = load(r)
    kernel = matched(psf)
    ny, nx = im.shape
    xx, yy, err = regpoly(grid, WCS(h), info, nx, ny)
    scene, mask, skynoise = native(im, kernel, xx, yy)
    med = np.median(scene[mask])
    noise = robust(scene[mask])
    z = (scene - med) / noise
    mask &= (z < 9) & (z > -9)
    mean = np.clip(z[mask], -3.5, 3.5).mean()
    z -= mean
    vals = z[mask]
    stats = dict(
        tile=r.tile,
        grid=grid.grid,
        target="S084",
        sigma=noise,
        skynoise=skynoise,
        median=med,
        mean=mean,
        sd=np.std(vals),
        neg4=np.mean(vals < -4),
        pos4=np.mean(vals > 4),
        n=len(vals),
        fwhm=info["fwhm"] * 0.263,
        err=err,
    )
    nz = np.where(mask.any(axis=0))[0]
    zl = np.where(mask.any(axis=1))[0]
    box = np.array([nz[0], nz[-1] + 1, zl[0], zl[-1] + 1], int)
    codes = np.where(mask, np.clip(np.round(z * 10), -125, 125), -128).astype("i1")
    return codes[box[2] : box[3], box[0] : box[1]].copy(), box, stats


def setup(k, nc, bank):
    maps, d = projection(bank["rows"])
    f = bank["rows"].copy()
    f["i"] = np.arange(len(f))
    f = f[f.tile.isin(d.tile)].sort_values(["date", "mjd"]).reset_index(drop=True)
    d = d.set_index("tile").loc[f.tile].reset_index()
    ext = f.band.map({"r": 0.50, "i": 0.20, "g": 1.25, "z": 0.10}).to_numpy()
    w = 10 ** (0.4 * (d.z0.to_numpy() - ext - 24.0)) / d.sigma.to_numpy()
    bad = (~np.isfinite(w)) | (w > 18) | (w <= 0)
    if bad.any():
        w[bad] = 5.0 * 10 ** (0.4 * (f.depth_pred.to_numpy()[bad] - 24.0 - ext[bad]))
    last = np.r_[np.diff(f.mjd.values) > 0.6, True]
    par = []
    box = []
    arr = []
    for j, r in enumerate(f.itertuples(index=False)):
        a, b = maps[r.tile]
        arr.append(a)
        box.append(b)
        par.append(
            np.r_[
                bank["origin"][r.i] - b[[0, 2]],
                bank["basis"][:, r.i].ravel(),
                a.shape[1],
                a.shape[0],
                w[j],
                last[j],
            ]
        )
    ptr = np.array([v.ctypes.data for v in arr], dtype=np.uintp)
    sx = np.zeros((len(f), nc, 2), dtype="f4")
    rng = np.random.default_rng(1400)
    for j in range(1, nc, 2):
        m = (j - 1) // 2
        if m < 3:
            shift = np.array([0.0, [25.0, 45.0, 60][m]])
        else:
            a = rng.uniform(0, 2 * np.pi, len(f.date.unique()))
            shift = (
                np.column_stack([np.cos(a), np.sin(a)])
                * rng.uniform(20.0, 52.0, len(a))[:, None]
            )
            shift = shift[pd.factorize(f.date)[0]]
        sx[:, j, :] = shift / 0.30
        if j + 1 < nc:
            sx[:, j + 1, :] = -sx[:, j, :]
    return dict(
        k=k,
        bank=bank,
        f=f,
        d=d,
        nc=nc,
        par=cform(par),
        maps=arr,
        ptr=ptr,
        sx=sx,
        minw=0.22 * np.sum(w * w),
        mindates=3,
        weights=w,
        box=np.array(box),
    )


def reconstruct(state, b):
    # A fit to path coordinates initializes the pixel likelihood. Those path
    # coordinates are never counted as measured detections in the likelihood.
    path = b["origin"] + np.einsum("k,kij->ij", state, b["basis"])
    u = np.stack(
        [
            skydir(g, np.asarray(x), np.asarray(y))
            for g, (x, y) in zip(b["bounds"].itertuples(), path)
        ]
    )
    ra, de = ang(u)
    seed = (poly((state[:3] / b["s"][:3])[None, :]) @ b["prior"])[0]
    q = b["rows"].copy()
    q["pra"] = ra
    q["pde"] = de
    d = q[q.status == "search"].sort_values(["date", "mjd"])
    initial = (
        pd.read_csv(directory / "centroid_audit.csv").set_index("tile").loc[d.tile]
    )
    compare(
        "seed sky", d[["pra", "pde"]].values, initial[["ra0", "de0"]].values, 1.0e-6
    )
    fake = observations(
        d.tdb.values,
        d[["ox", "oy", "oz"]].values,
        d.pra.values,
        d.pde.values,
        0.17,
        d.tile.values,
    )
    z, _, res = solve(pd.concat([roman("S084"), fake], ignore_index=True), seed)
    check = seed_model()["z"]
    compare("starting state", z, check, 2.0e-5)
    print(
        "Seed orbit from the recorded maximum",
        np.round(elements(z[None])[0], 5),
        flush=True,
    )


def replay(path, full=False):
    use_cache(path)
    with tempfile.TemporaryDirectory() as tmp:
        compile_core(tmp)
        b = bank()
        nc = 63 if full else 1
        a = setup("S084", nc, b)
        assert len(a["f"]) == 32
        control = pd.read_csv(directory / "search_maxima.csv")
        winner = np.zeros((nc, 7))
        winner[:, 0] = -1.0e9
        n = 0
        start = time.time()
        for t in trials(b):
            z = score(a, t, kclip=3.50, dclip=4.60)
            n += len(t)
            for j in range(nc):
                i = z[:, j].argmax()
                if z[i, j] > winner[j, 0]:
                    winner[j] = np.r_[z[i, j], t[i]]
        assert n == 11255524
        print(
            "trials",
            n,
            "offset runs",
            nc - 1,
            "time",
            round(time.time() - start, 1),
            "seconds",
        )
        print("observed", np.round(winner[0], 6))
        if nc > 1:
            print("largest offset", winner[1:, 0].max())
        compare("maxima", winner[:, 0], control["max"].values[:nc], 0.01)
        reconstruct(winner[0, 1:], b)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python search.py CACHE_DIR [full]")
    replay(sys.argv[1], full="full" in sys.argv)
