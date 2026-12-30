"""Long-channel replay from MAST. No positional fitting."""

from pathlib import Path
import numpy as np, pandas as pd, sys, os, io, warnings, hashlib
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.ndimage import map_coordinates
from scipy.signal import fftconvolve
from astropy.io import fits

root = Path(__file__).resolve().parent
src = Path(os.environ.get("CUTOUTS", root / "cutouts"))


def obtain(r):
    f = src / (r.obs + ".npz")
    if not f.exists():
        import requests

        src.mkdir(exist_ok=True)
        url = "https://mast.stsci.edu/api/v0.1/Download/file"
        with requests.get(
            url,
            params={"uri": "mast:JWST/product/" + r.obs + "_cal.fits"},
            stream=True,
            timeout=100,
        ) as z:
            z.raise_for_status()
            data = bytearray()
            for b in z.iter_content(262144):
                data.extend(b)
                if len(data) >= 50760000:
                    break
        if hashlib.sha256(data[:17280000]).hexdigest() != r.sha256_first17280000:
            raise ValueError("MAST calibration changed for " + r.obs)
        with fits.open(io.BytesIO(data)) as hd:
            assert abs(hd[0].header["EXPMID"] - r.mjd) < 1 / 86400
            sub = np.s_[r.y0 : r.y0 + 204, r.x0 : r.x0 + 204]
            np.savez_compressed(
                f,
                im=hd["SCI"].data[sub],
                err=hd["ERR"].data[sub],
                dq=hd["DQ"].data[sub],
            )
    return np.load(f)


def psf(b, s):
    q = pd.read_csv(root / "apertures.csv")
    q = q[q.band == b]
    x = q.r.values**2 * s**2
    y = q.ee.values
    d = PchipInterpolator(x, y, extrapolate=False).derivative()
    sl = np.clip(d(x[0]) * x[0] / y[0], 0.1, 0.98)
    k = brentq(lambda t: t / np.expm1(t) - sl, 1e-6, 10) / x[0]
    a = y[0] * k / (-np.expm1(-k * x[0]))

    def evaluate(r2):
        return (
            np.maximum(
                0, np.nan_to_num(np.where(r2 < x[0], a * np.exp(-k * r2), d(r2)))
            )
            / np.pi
        )

    return evaluate


def cross(x, y):
    return fftconvolve(x, y[::-1, ::-1], mode="same")


def maps(rows, strict, scale):
    law = psf(rows.band.iloc[0], scale)
    step = 0.0315
    n = 184
    axis = np.arange(-n, n + 1) * step
    X, Y = np.meshgrid(axis, axis)
    ra, dec = rows[["ra", "dec"]].mean()
    imgs = []
    ws = []
    ps = []
    for r in rows.itertuples():
        a = obtain(r)
        J = np.array([[r.Jxx, r.Jxy], [r.Jyx, r.Jyy]])
        offset = J @ np.array(
            [(r.ra - ra) * 3600 * np.cos(np.radians(r.dec)), (r.dec - dec) * 3600]
        )
        mid = np.array([r.x - r.x0, r.y - r.y0]) - offset
        v = mid[1] + J[1, 0] * X + J[1, 1] * Y
        u = mid[0] + J[0, 0] * X + J[0, 1] * Y
        img, err, mask = a["im"], a["err"], a["dq"]
        ok = (
            np.isfinite(img)
            & np.isfinite(err)
            & (err > 0)
            & ((mask == 0) if strict else ((mask & 1) == 0))
        )
        amp = r.pixel_sr * 1e15

        def sample(x):
            return map_coordinates(x, [v, u], order=1)

        frac = sample(ok.astype(float))
        imgs.append(
            sample(np.where(ok, (img - r.sky) * amp, 0.0)) / np.maximum(frac, 0.9)
        )
        ws.append((frac > 0.95) / (r.sig * amp) ** 2)
        t = (np.arange(r.ng)[:, None] * r.tg + np.arange(r.nf) * r.tf).ravel()
        w = -np.cumsum(np.repeat(np.arange(r.ng) - (r.ng - 1) / 2, r.nf))[
            :-1
        ] * np.diff(t)
        shift = np.outer((t[1:] + t[:-1] - t[0] - t[-1]) / 7200, J @ [r.ve, r.vn])
        models = []
        for sign in [1, -1]:
            x, y = mid + sign * offset
            h, k = np.rint([x, y]).astype(int)
            j, i = np.mgrid[k - 10 : k + 11, h - 10 : h + 11]
            m = np.zeros_like(img, dtype=float)
            d = (i[:, :, None] - x - shift[:, 0]) ** 2 + (
                j[:, :, None] - y - shift[:, 1]
            ) ** 2
            m[j, i] = law(d) @ (w / w.sum())
            models.append(sample(m))
        ps.append(models)
    D, W, P = map(np.array, (imgs, ws, ps))
    wt = W.sum(axis=0)
    wt[wt == 0] = 1
    residual = W * (D - (W * D).sum(0) / wt)
    if rows.band.iloc[0] == "F250M" and not strict and scale == 1.0:
        n1 = np.maximum((W > 0).sum(0), 1)
        data = np.where((W > 0) & (n1 >= 2), D - (W * D).sum(0) / wt, np.nan)
        np.savez_compressed(
            root / ("scene" + str(rows.visit.iloc[0]) + ".npz"),
            im=data[:, n - 38 : n + 39, n - 38 : n + 39],
            model=P[:, 0, n - 38 : n + 39, n - 38 : n + 39],
        )
    box = np.s_[n - 25 : n + 26, n - 25 : n + 26]
    output = []
    for p in [P[:, 0], P[:, 1], P[:, 0] - P[:, 1]]:
        A = np.zeros_like(X)
        B = np.zeros_like(X)
        for j in range(3):
            A += cross(residual[j], p[j][box])
            B += cross(W[j], p[j][box] ** 2)
            for k in range(j + 1):
                B -= cross(W[j] * W[k] / wt, p[j][box] * p[k][box]) * (
                    1 if j == k else 2
                )
        B = np.maximum(B, 1e-9)
        cut = np.hypot(X, Y) < 5.01
        rel = B / np.median(B[cut])
        output.append(np.where(rel > 0.50, A / np.sqrt(B), np.nan))
        output.append(np.where(rel > 0.50, A / B, np.nan))
        output.append(rel)
    return np.stack(output)


if __name__ == "__main__":
    table = pd.read_csv(root / "pointings.csv")
    for name, strict, scale in [
        ("nominal", False, 1.0),
        ("strict", True, 1.0),
        ("narrow", False, 0.9),
        ("wide", False, 1.1),
    ]:
        outputs = {}
        for (band, v), rows in table.groupby(["band", "visit"]):
            a = maps(rows, strict, scale)
            n = a.shape[-1] // 2
            y, x = np.mgrid[-n : n + 1, -n : n + 1]
            mask = (
                (x % 4 == 0)
                & (y % 4 == 0)
                & (np.hypot(x, y) * 0.0315 >= 1)
                & (np.hypot(x, y) * 0.0315 <= 5)
            )
            key = band + str(v)
            outputs[key] = np.column_stack((a[:, n, n], a[:, mask])).astype("f4")
            if name == "nominal":
                outputs[key + "map"] = a[6, n - 25 : n + 26, n - 25 : n + 26].astype(
                    "f4"
                )
        outputs["xy"] = np.stack((x[mask], y[mask])).astype("i2")
        np.savez_compressed(root / (name + ".npz"), **outputs)
        print(name, "done", flush=True)
