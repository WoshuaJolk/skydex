"""Measure relative pattern displacements in HH 666. See README.md."""

from pathlib import Path
from itertools import combinations, product
import csv
import numpy as np
from astropy.wcs import WCS
from astropy.io import fits
from scipy.ndimage import median_filter, map_coordinates
import register as reg
from correlate import shift, filt
from direct import fit
import fetch

HERE = Path(__file__).resolve().parent


def read(f):
    with (HERE / f).open() as stream:
        return list(csv.DictReader(stream))


def write(name, rows):
    with Path(name + ".csv").open("w", newline="") as stream:
        w = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        for rec in rows:
            w.writerow(
                {
                    k: round(float(v), 7) if isinstance(v, (float, np.floating)) else v
                    for k, v in rec.items()
                }
            )


DELTA = np.array([500, 750, 0, 0])
boxes = {
    k["label"]: np.array([int(k[a]) for a in ("x14", "y14", "hx", "hy")])
    for k in read("windows.csv")
}
times = {r["tag"]: float(r["start_mjd"]) for r in read("inputs.csv")}
ACS = ["E05", "E14", "E25"]
WFC = ["W01", "W03"]
singles = [k for k in times if len(k) == 5]


def align():
    """All maps on the 2014 grid, with its first (500,750) pixels trimmed."""
    maps = {}
    info = []
    ref, rhdr = reg.load("E14")
    base = reg.detect(ref)
    for n in ACS:
        v, h = reg.load(n)
        assert np.allclose(
            WCS(h).pixel_scale_matrix * 3600, np.diag([-0.05, 0.05]), atol=0.00001
        )
        if n == "E14":
            p = np.zeros((3, 2))
        else:
            pt = reg.detect(v)
            p, r, matches = reg.match(base, rhdr, pt, h)
            alt, _, _ = reg.match(base, rhdr, pt, h, affine=False)
            # How large is the relative effect of linear terms on our axis?
            dv = boxes["M3"][:2] - boxes["O3"][:2]
            impact = 50 * (dv @ p[1:]) @ dv / np.linalg.norm(dv)
            info.append(
                dict(
                    tag=n,
                    n_stars=len(r),
                    rms_x=r[:, 0].std(),
                    rms_y=r[:, 1].std(),
                    dx=p[0, 0],
                    dy=p[0, 1],
                    dxx=p[1, 0],
                    dxy=p[1, 1],
                    dyx=p[2, 0],
                    dyy=p[2, 1],
                    linear_mas=impact,
                )
            )
            maps[n + "-translation"] = reg.remap(v, alt)
        maps[n] = reg.remap(v, p)
        for s in singles:
            if not s.startswith(n):
                continue
            a, j = reg.load(s)
            # Same output grid as the corresponding combined product.
            delta = np.array([h["X0"] - j["X0"], h["Y0"] - j["Y0"]])
            world = WCS(h).all_pix2world([boxes[k][:2] for k in ["M3", "O3"]], 0)
            pix = WCS(j).all_world2pix(world, 0)
            assert (
                np.max(
                    abs(pix - delta - np.array([boxes[k][:2] for k in ["M3", "O3"]]))
                )
                < 0.01
            )
            t = p.copy()
            t[0] += delta
            med = median_filter(a, size=3)
            # Isolated extreme pixels in individual drizzles.
            a = np.where(abs(a - med) > 0.22, med, a)
            maps[s] = reg.remap(a, t)
    write("registration", info)
    # Independent camera check only. Do not pool F656N into F658N rates.
    yy, xx = np.mgrid[750:1350, 500:1500]
    sky = WCS(rhdr).all_pix2world(np.c_[xx.ravel(), yy.ravel()], 0)
    for s in WFC:
        a, h = reg.load(s)
        xy = WCS(h).all_world2pix(sky, 0)
        maps[s] = map_coordinates(
            np.nan_to_num(a, nan=0.0), xy.T[::-1], order=3
        ).reshape(xx.shape)
    return maps


def axis(m, o):
    d = boxes[m][:2] - boxes[o][:2]
    return d / np.linalg.norm(d)


def pair(a, b, m="M3", o="O3", move=(0, 0), expand=0):
    pm = []
    for tag in [m, o]:
        x, y, hx, hy = boxes[tag] - DELTA
        pm.append(shift(a, b, x + move[0], y + move[1], hx + expand, hy + expand))
    u = axis(m, o)
    v = 50 * (pm[0][:2] - pm[1][:2])
    return dict(
        projected_mas=v @ u,
        across_mas=v @ np.array([-u[1], u[0]]),
        M_x=pm[0][0],
        M_y=pm[0][1],
        M_cc=pm[0][2],
        M_zero=pm[0][3],
        O_x=pm[1][0],
        O_y=pm[1][1],
        O_cc=pm[1][2],
        O_zero=pm[1][3],
    )


def report(maps):
    data = {k: filt(a) for k, a in maps.items()}

    def measure(a, b, **kw):
        return pair(data[a], data[b], **kw)

    # All trial windows in both ACS epochs. Includes unsuitable patches.
    sky = WCS(fits.getheader("inputs/E14.fits"))
    scan = []
    for tag, box in boxes.items():
        ra, dec = sky.all_pix2world([box[:2]], 0)[0]
        for n in ["E05", "E25"]:
            dx, dy, cc, zero = shift(data["E14"], data[n], *(box - DELTA))
            scan.append(
                dict(
                    window=tag,
                    ra_deg=ra,
                    dec_deg=dec,
                    tag=n,
                    dx_pix=dx,
                    dy_pix=dy,
                    peak=cc,
                    unshifted=zero,
                )
            )
    write("exploratory", scan)
    # Measurements relative to the 2014 reference, controls, alternative pair.
    rows = []
    combos = list(combinations(ACS + WFC, 2)) + list(combinations(singles, 2))
    combos += [("E14", t + "-translation") for t in ["E05", "E25"]]
    for m, o in [("M3", "O3"), ("M1", "O1")]:
        for a, b in combos:
            for i, j in [(a, b), (b, a)]:
                res = measure(i, j, m=m, o=o)
                rows.append(dict(pair=m + "-" + o, template=i, target=j, **res))
    write("motions", rows)
    for tag in ["E05", *WFC, "E25", "E05-translation", "E25-translation"]:
        print("E14 to", tag, round(measure("E14", tag)["projected_mas"], 2), "mas")
    dt1 = (times["E14"] - times["E05"]) / 365.25
    dt2 = (times["E25"] - times["E14"]) / 365.25
    # Reiter et al. 2015 Table 2, signs oriented according to Figure 4.
    relative = np.array([113 + 108, 32 + 54])
    print("Table 2 extrapolation (mas)", relative @ axis("M3", "O3") * dt2 / 8.9)
    print(
        "2005-14 extrapolation (mas)",
        -measure("E14", "E05")["projected_mas"] * dt2 / dt1,
    )
    print("Time spans (yr)", dt1, dt2)
    rows = []
    for s1, s2 in product([0.9, 1.2, 1.5], [8, 12, 18]):
        images = {k: filt(maps[k], s1, s2) for k in ACS}
        for r, move in product(
            [-2, 0, 2, 4], [(0, 0), (-2, 0), (2, 0), (0, -2), (0, 2)]
        ):
            vals = [
                pair(images["E14"], images[n], move=move, expand=r)["projected_mas"]
                for n in ["E05", "E25"]
            ]
            rows.append(
                dict(
                    sigma=s1,
                    background=s2,
                    expand=r,
                    x=move[0],
                    y=move[1],
                    early_mas=-vals[0],
                    late_mas=vals[1],
                    sum_mas=vals[1] - vals[0],
                )
            )
    write("sensitivity", rows)
    raw = {k: fits.getdata("inputs/" + k + ".fits") for k in ACS}
    rows = []
    for (i, j), s, r in product(combinations(ACS, 2), [0.8, 1.3, 1.9], [0, 2, 5]):
        p, q = [fit(raw[i], raw[j], *boxes[k], s, r) for k in ["M3", "O3"]]
        d = (p[:2] - q[:2]) @ axis("M3", "O3") * 50
        rows.append(dict(template=i, target=j, sigma=s, expand=r, projected_mas=d))
    write("robust", rows)


if __name__ == "__main__":
    fetch.verify()
    maps = align()
    report(maps)
