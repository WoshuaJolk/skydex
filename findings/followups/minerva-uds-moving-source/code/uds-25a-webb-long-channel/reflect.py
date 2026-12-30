from pathlib import Path
from astropy.io import fits
from astropy.io.votable import parse_single_table
import hashlib, sys
import pandas as pd, numpy as np
from stats import root, bands, rank, norm
from solarfetch import files


def sun():
    a = fits.getdata(root / "sun2.fits")
    w = a["WAVELENGTH"].astype(float)
    fl = a["FLUX"].astype(float)
    rows = []
    for b in ["F140M", "F162M", "F182M", "F210M"] + bands:
        v = parse_single_table(str(root / (b + ".xml"))).to_table()
        x, y = (np.array(v[k], float) for k in v.colnames[:2])
        y = np.interp(w, x, y, left=0, right=0)
        lam = np.sqrt(np.trapezoid(w * y, w) / np.trapezoid(y / w, w))
        f = np.trapezoid(fl * w * y, w) / np.trapezoid(y / w, w) / 2.99792458e18 * 1e23
        rows.append([b, lam / 10000, f, -2.5 * np.log10(f / 3631)])
    pd.DataFrame(rows, columns="band pivot_um sun_Jy sun_AB".split()).to_csv(
        root / "solar.csv", index=False
    )
    pd.DataFrame(
        [
            [k, url, hashlib.sha256((root / k).read_bytes()).hexdigest()]
            for k, url in files.items()
            if k != "sun.fits"
        ],
        columns="filename link sha256".split(),
    ).to_csv(root / "references.csv", index=False)


def calc(name="nominal"):
    s = pd.read_csv(root / "solar.csv").set_index("band")
    z = np.load(root / (name + ".npz"))
    cols = []
    flux = []
    for b in bands:
        a = np.stack([z[b + str(i)].astype(float) for i in range(2)])
        f = a[:, 1, :]
        c = f - np.nanmedian(f[:, 1:], axis=1, keepdims=True)
        noise = np.nanmedian(abs(c[:, 1:]), axis=1) * 1.4826
        v = np.average(c, axis=0, weights=noise**-2)
        e = 1.4826 * np.nanmedian(abs(v[1:] - np.nanmedian(v[1:])))
        cols.append([b, f[0, 0], f[1, 0], v[0], e, s.sun_Jy[b]])
        flux.append(v)
    data = pd.DataFrame(cols, columns="band A B nJy error sun_Jy".split())
    unit = 68.184 / s.sun_Jy["F140M"]
    al = np.stack(flux) / data.sun_Jy.to_numpy()[:, None] / unit
    data["ratio"] = al[:, 0]
    data["err_ratio"] = data.error / data.sun_Jy / unit
    p = s.pivot_um
    t = (p.F300M - p.F250M) / (p.F360M - p.F250M)
    trough = al[0] * (1 - t) + al[2] * t - al[1]
    print(name, "dip", rank(norm(trough)), "relative", trough[0])
    if name == "nominal":
        data.to_csv(root / "flux.csv", index=False)
        print(data.round(3).to_string(index=False))


def size():
    s = pd.read_csv(root / "solar.csv").set_index("band")
    u = 68.184e-9 / s.sun_Jy.F140M
    print("F140M Solar", s.sun_AB.F140M, "target", -2.5 * np.log10(68.184e-9 / 3631))
    for r in (23, 28, 36, 51, 63):
        print(
            "au",
            r,
            "diameter km, p=0.2,0.04",
            np.round(2 * r * r * 149597870.7 * np.sqrt(u / np.array([0.2, 0.04])), 1),
            "p_eff for 400km",
            u * (2 * r * r * 149597870.7 / 400) ** 2,
        )


if __name__ == "__main__":
    if "--solar" in sys.argv:
        sun()
    for n in ["nominal", "strict", "narrow", "wide"]:
        calc(n)
    size()
