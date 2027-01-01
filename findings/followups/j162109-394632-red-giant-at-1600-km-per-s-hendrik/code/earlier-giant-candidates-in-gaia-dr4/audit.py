# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26", "astropy>=6"]
# ///
"""Offline Gaia and VIRAC2 checks of Luna (2024) and Pereira (2012).

queries.csv gives the public archive queries behind the attached small extracts.
Use IDs as strings. Angles are degrees, proper motions are mas/yr (RA includes
cos dec), parallaxes are mas, distances are kpc and speeds are km/s.
The fits are diagnostics, with no inference of an escape probability.
Run with --chart to regenerate distance.csv in the current directory.
"""

import csv
import sys
from pathlib import Path

import numpy as np
from astropy import units as u
from astropy.coordinates import (
    CartesianDifferential,
    Galactocentric,
    SkyCoord,
    get_body_barycentric,
)
from astropy.time import Time

ROOT = Path(__file__).resolve().parent
FRAME = Galactocentric(
    galcen_distance=8.122 * u.kpc,
    z_sun=20.8 * u.pc,
    galcen_v_sun=CartesianDifferential([12.9, 245.6, 7.78] * u.km / u.s),
)
K = 4.740470463


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


GAIA = {(r["release"], r["dr3_id"]): r for r in read("gaia.csv")}
# Table 2 coordinates, Ks and J-Ks, then Table 3 distances (Luna et al.).
LUNA = [
    ("4060857768397863040", "17:39:53.68", "-27:42:35.30", 13.82, 1.69, 10.46),
    ("4057025592419323520", "17:39:43.89", "-29:39:47.42", 14.19, 2.24, 10.72),
    ("4058312403271263360", "17:31:35.90", "-31:10:44.87", 13.62, 1.30, 9.42),
    ("4054179029853634816", "17:38:08.01", "-32:44:09.58", 14.04, 2.57, 9.72),
]


def pos(row):
    return SkyCoord(float(row["ra"]), float(row.get("de", row.get("dec"))), unit="deg")


def at_epoch(g, epoch):
    dt = epoch - float(g["ref_epoch"])
    return pos(g).spherical_offsets_by(
        dt * float(g["pmra"]) * u.mas, dt * float(g["pmdec"]) * u.mas
    )


def column(rows, key):
    return np.array([float(r[key]) for r in rows])


def ir_fit(star, epochs, distance):
    # Public Ks centroids, a common annual parallax and diagonal uncertainties.
    assert len(epochs) == int(star["astfit_epochs"])
    t = Time(column(epochs, "mjdobs"), format="mjd", scale="utc")
    c = pos(star)
    east = np.array([-np.sin(c.ra.rad), np.cos(c.ra.rad), 0])
    north = np.cross(c.cartesian.xyz.value, east)
    earth = get_body_barycentric("earth", t).xyz.to_value(u.au)
    xy = 3.6e6 * np.array(
        [
            (column(epochs, "ra") - c.ra.deg) * np.cos(c.dec.rad),
            column(epochs, "de") - c.dec.deg,
        ]
    )
    err = np.array([column(epochs, "era"), column(epochs, "edec")])
    design = np.zeros((2, len(epochs), 9))
    design[:, :, 4] = -np.array([east, north]) @ earth
    for axis in range(2):
        design[axis, :, axis] = 1
        design[axis, :, 2 + axis] = t.jyear - 2014
        for j, key in [(5, "mag"), (7, "seeing")]:
            v = column(epochs, key)
            design[axis, :, j + axis] = v - np.median(v)

    # Project solar reflex motion for a point at rest in the Galactic frame.
    s = SkyCoord(c.ra, c.dec, distance=distance * u.kpc)
    xyz = s.transform_to(FRAME).cartesian.without_differentials()
    zero = CartesianDifferential([0.0, 0.0, 0.0] * u.km / u.s)
    rest = FRAME.realize_frame(xyz.with_differentials(zero)).transform_to(s.frame)
    reflex = np.array([rest.pm_ra_cosdec.value, rest.pm_dec.value])
    years = t.jyear.astype(int)
    for width in (5, 9):
        x = design[:, :, :width]

        def fit(mask, x=x, width=width):
            a = (x[:, mask, :] / err[:, mask, None]).reshape(-1, width)
            b = (xy[:, mask] / err[:, mask]).ravel()
            coef = np.linalg.lstsq(a, b, rcond=None)[0]
            v = K * distance * np.linalg.norm(coef[2:4] - reflex)
            return v, coef, xy - x @ coef

        speed, coef, _ = fit(np.ones(len(years), dtype=bool))
        if width == 5:
            assert np.allclose(
                coef[2:4], [float(star["pmra"]), float(star["pmde"])], atol=0.001
            )
        heldout = np.zeros_like(xy)
        speeds = []
        for year in np.unique(years):
            keep = years != year
            v, _, residual = fit(keep)
            heldout[:, ~keep] = residual[:, ~keep]
            speeds.append(v)
        rms = np.sqrt(np.mean(heldout**2))
        print(
            f"  {width} parameters: {speed:.1f} km/s, omitted-year span "
            f"{min(speeds):.1f} to {max(speeds):.1f}, held-out RMS {rms:.2f} mas"
        )


def luna():
    fields, detections = read("virac.csv"), read("ks.csv")
    for i, (key, ra, dec, ks, color, distance) in enumerate(LUNA, 1):
        label = SkyCoord(ra, dec, unit=(u.hourangle, u.deg))
        field = [r for r in fields if r["field"] == str(i)]
        target = min(field, key=lambda r: label.separation(pos(r)).arcsec)
        center = pos(target)
        assert label.separation(center).arcsec < 0.041
        mag = float(target["phot_ks_mean_mag"])
        assert abs(mag - ks) < 0.01
        assert abs(float(target["phot_j_mean_mag"]) - mag - color) < 0.01
        ep = float(target["ref_epoch"])
        g3, g4 = [at_epoch(GAIA[release, key], ep) for release in ("3", "4")]
        print(
            f"Luna {i}, VIRAC2 {target['sourceid']}, Gaia {key}: DR3 and DR4 "
            f"offsets {g3.separation(center).arcsec:.5f}, "
            f"{g4.separation(center).arcsec:.5f} arcsec"
        )
        if i not in (2, 4):
            continue
        near = min(field, key=lambda r: g4.separation(pos(r)).arcsec)
        assert mag > float(near["phot_ks_mean_mag"])

        def images(star):
            result = {
                r["catid"]: r for r in detections if r["sourceid"] == star["sourceid"]
            }
            assert len(result) == int(star["ks_n_det"])
            return result

        a, b = images(target), images(near)
        ids = a.keys() & b.keys()
        assert all(
            abs(float(a[j]["mjdobs"]) - float(b[j]["mjdobs"])) < 1e-5 for j in ids
        )
        print(
            f"  nearest IR {near['sourceid']}, offset {g4.separation(pos(near)).mas:.2f} mas,"
            f" {len(ids)} shared Ks frames, parallax of target "
            f"{float(target['parallax']):.1f} +/- {float(target['parallax_error']):.1f} mas"
        )
        ir_fit(target, list(a.values()), distance)


def binary_check(star, orbits):
    # One row per accepted along-scan CCD. Years from J2017.5 include the
    # barycentric time correction. Sigma combines centroid error and source
    # excess noise in quadrature. The along-scan coordinate is in mas.
    a = [r for r in read("scans.csv") if r["source_id"] == star["source_id"]]
    angle = np.deg2rad(column(a, "angle"))
    s, c = np.sin(angle), np.cos(angle)
    t, sigma = column(a, "years"), column(a, "sigma")
    y = column(a, "al")
    base = np.column_stack(
        [s, c, s * t, c * t, column(a, "par_factor"), column(a, "colour")]
    )

    def solve(x):
        return np.linalg.lstsq(x / sigma[:, None], y / sigma, rcond=None)[0]

    original = [float(star[k]) for k in ("pmra", "pmdec", "parallax")]
    assert np.allclose(solve(base)[2:5], original, atol=0.001)
    for period, eccentricity, phase in orbits:
        mean = 2 * np.pi * (365.25 * t / period - phase)
        E = mean.copy()
        for _ in range(10):
            E -= (E - eccentricity * np.sin(E) - mean) / (1 - eccentricity * np.cos(E))
        X, Y = np.cos(E) - eccentricity, np.sqrt(1 - eccentricity**2) * np.sin(E)
        # Four free projection coefficients. This is a sensitivity check,
        # with fixed period and shape. The fit uses astrometry alone.
        coef = solve(np.column_stack([base, s * X, c * X, s * Y, c * Y]))
        d = 1 / (coef[4] - float(star["tentative_parallax_bias"]))
        yield speed(star, d, coef[2:4])


def speed(star, distance, motion=None):
    if motion is None:
        motion = [float(star[k]) for k in ("pmra", "pmdec")]
    g = SkyCoord(
        float(star["ra"]) * u.deg,
        float(star["dec"]) * u.deg,
        distance=np.asarray(distance) * u.kpc,
        pm_ra_cosdec=motion[0] * u.mas / u.yr,
        pm_dec=motion[1] * u.mas / u.yr,
        radial_velocity=float(star["radial_velocity"]) * u.km / u.s,
    )
    return g.transform_to(FRAME).velocity.norm().to_value(u.km / u.s)


def pereira():
    hd = GAIA["4", "2804008466216128640"]
    cd = GAIA["4", "6451102215021927040"]
    # Gaia DR4 nss_two_body_orbit SB1 solution for HD 5223.
    p = float(hd["period"])
    hd_orbits = [(p, float(hd["eccentricity"]), float(hd["t_periastron"]) / p)]
    # Dimoff et al. Table 6. Explore the entire phase range for CD.
    cd_orbits = [(358.18, 0.340, i / 72.0) for i in range(72)]
    points = {}
    for name, star, old, orbits in [
        ("HD 5223", hd, 1.20, hd_orbits),
        ("CD-62 1346", cd, 1.60, cd_orbits),
    ]:
        d = 1 / (float(star["parallax"]) - float(star["tentative_parallax_bias"]))
        trial = list(binary_check(star, orbits))
        print(
            f"{name}: at {old:.2f} kpc {speed(star, old):.1f} km/s, "
            f"at {d:.4f} kpc {speed(star, d):.2f} km/s, "
            f"orbit test {min(trial):.1f} to {max(trial):.1f} km/s"
        )
        points[d] = ("dr4", round(float(speed(star, d)), 3))
        points[old] = ("old", round(float(speed(star, old)), 3))
    if "--chart" in sys.argv:
        with open("distance.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["kpc", "HD", "CD", "dr4", "old"])
            for d in sorted(set(np.arange(40, 171, 2) / 100.0) | points.keys()):
                v, z = round(float(speed(hd, d)), 3), round(float(speed(cd, d)), 3)
                kind, point = points.get(d, ("", ""))
                w.writerow(
                    [
                        round(d, 6),
                        v,
                        z,
                        point if kind == "dr4" else "",
                        point if kind == "old" else "",
                    ]
                )


if __name__ == "__main__":
    luna()
    pereira()
