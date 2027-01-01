"""Offline check of Luna et al. (2024) via VIRAC2 and Gaia DR4.

ir_fields contains paper positions, VIRAC2 (IR) and Gaia DR4 field rows.
Units are degrees, Julian years, mag and mas/yr (pmra includes cos dec).
ir_frames pairs Ks photometry and seeing with ir_positions via (row, catid).
Time is UTC MJD. Offsets relative to the IR catalog position are
(delta_RA cos dec, delta_dec) with errors on those axes. Integer nanoarcsec
store precision for numerical replay, not observational accuracy.

At each published distance (kpc), subtract the solar reflex in the tangent
plane. Compare a five-parameter fit with one adding brightness and seeing
slopes per axis. Refit after omitting each Julian year, and separately
constrain the expanded fit's parallax to 1/d mas. Diagonal weights only.
All speeds are transverse in km/s. Year ranges test sensitivity only.
"""

import csv
from collections import Counter, defaultdict

import numpy as np
from astropy import units as u
from astropy.coordinates import (
    CartesianDifferential,
    Galactocentric,
    SkyCoord,
    get_body_barycentric,
)
from astropy.time import Time

K = 4.740470463
FRAME = Galactocentric(
    galcen_distance=8.122 * u.kpc,
    z_sun=20.8 * u.pc,
    galcen_v_sun=CartesianDifferential([12.9, 245.6, 7.78] * u.km / u.s),
)


def vector(r, a, b):
    return np.array([float(r[a]), float(r[b])])


def points(group):
    return SkyCoord(
        [float(r["ra"]) for r in group], [float(r["dec"]) for r in group], unit="deg"
    )


def solar_motion(c, distance):
    p = SkyCoord(c.ra, c.dec, distance=distance * u.kpc)
    xyz = p.transform_to(FRAME).cartesian.without_differentials()
    rest = FRAME.realize_frame(
        xyz.with_differentials(CartesianDifferential(np.zeros(3) * u.km / u.s))
    ).transform_to(p.frame)
    return -K * distance * np.array([rest.pm_ra_cosdec.value, rest.pm_dec.value])


def check_match(r, c, target, ir, gaia, distance, solar):
    assert not r["Gaia_DR4"]
    assert len(gaia) == int(r["Gaia_field_count"])
    if not gaia:
        assert not r["Neighbor_DR4"] and r["DR4_status"] == "Empty field"
        return
    # Propagate to the VIRAC2 epoch only when the source has a proper motion.
    pm = np.array(
        [
            vector(g, "pmra", "pmdec") if g["pmra"] and g["pmdec"] else [0.0, 0.0]
            for g in gaia
        ]
    )
    dt = np.array([float(target["epoch"]) - float(g["epoch"]) for g in gaia])
    p = points(gaia).spherical_offsets_by(*(pm.T * dt * u.mas))
    idx = c.separation(p).argmin()
    g = gaia[idx]
    sep = c.separation(p[idx]).arcsec
    assert g["id"] == r["Neighbor_DR4"] and round(sep, 5) == float(
        r["Separation_arcsec"]
    )
    if sep > 0.5:
        assert r["DR4_status"] == "No close match"
        return
    assert g["pmra"] and g["pmdec"]
    assert ir[p[idx].separation(points(ir)).argmin()]["id"] == target["id"]
    diff = vector(target, "pmra", "pmdec") - pm[idx]
    err = np.hypot(vector(target, "era", "edec"), vector(g, "era", "edec"))
    # Diagnostic threshold, ignoring covariances and frame alignment errors.
    status = (
        "Close, motions differ" if np.linalg.norm(diff / err) >= 3 else "Possible match"
    )
    assert status == r["DR4_status"]
    assert round(np.linalg.norm(diff), 2) == float(r["IR_Gaia_motion_difference_masyr"])
    v = np.linalg.norm(pm[idx] * K * distance + solar)
    assert round(v, 1) == float(r["If_same_Gaia_Vtan_kms"])


def refit(c, target, frames, distance, solar):
    # Keep the catalog count, excluding largest astrometric residuals first.
    n = int(target["used"])
    a = sorted(frames, key=lambda e: float(e["ast_res_chisq"]))[:n]

    def col(key):
        return np.array([float(e[key]) for e in a])

    t = Time(col("mjd"), format="mjd", scale="utc")
    years = t.jyear.astype(int)
    east = np.array([-np.sin(c.ra.rad), np.cos(c.ra.rad), 0])
    north = np.cross(c.cartesian.xyz.value, east)
    earth = get_body_barycentric("earth", t).xyz.to_value(u.au)
    fac = -np.array([east, north]) @ earth
    xy = np.array([col("east_nas"), col("north_nas")]) / 1e6
    err = np.array([col("east_err_nas"), col("north_err_nas")]) / 1e6
    design = np.zeros((2, n, 9))
    for axis in [0, 1]:
        design[axis, :, axis] = 1
        design[axis, :, 2 + axis] = t.jyear - 2014
        design[axis, :, 4] = fac[axis]
        design[axis, :, 5 + axis] = col("Ks") - np.median(col("Ks"))
        design[axis, :, 7 + axis] = col("seeing") - np.median(col("seeing"))

    def fit(mask, basic=False, fixed=False):
        x = design[:, :, :5] if basic else design
        if fixed:
            x = np.delete(x, 4, axis=2)
        y = xy - fac / distance if fixed else xy
        matrix = (x[:, mask] / err[:, mask, None]).reshape(-1, x.shape[-1])
        values = (y[:, mask] / err[:, mask]).ravel()
        coeff = np.linalg.lstsq(matrix, values, rcond=None)[0]
        speed = np.linalg.norm(coeff[2:4] * K * distance + solar)
        if basic and mask.all():
            assert np.max(abs(coeff[2:4] - vector(target, "pmra", "pmdec"))) < 0.001
        return speed, (y - x @ coeff)[:, ~mask]

    full = np.ones(n, dtype=bool)
    trials = [fit(years != y) for y in np.unique(years)]
    speeds = [v for v, _ in trials]
    rms = [
        np.sqrt(np.mean(np.concatenate([e for _, e in tests], axis=1) ** 2))
        for tests in ([fit(years != y, basic=True) for y in np.unique(years)], trials)
    ]
    v = [
        fit(full, basic=True)[0],
        fit(full)[0],
        fit(full, fixed=True)[0],
        min(speeds),
        max(speeds),
    ]
    return np.array(v), rms[1] < rms[0]


def check(root, rows):
    """Check the 69 Luna rows in the supplied census and print summary counts."""

    def read(file):
        with (root / file).open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    fields = defaultdict(list)
    for x in read("ir_fields.csv"):
        fields[x["row"], x["catalog"]].append(x)
    pos = {(x["row"], x["catid"]): x for x in read("ir_positions.csv")}
    frames = defaultdict(list)
    assert len(pos) == 8829
    for x in read("ir_frames.csv"):
        frames[x["row"]].append({**x, **pos.pop((x["row"], x["catid"]))})
    assert not pos
    luna = [r for r in rows if r["Study"] == "Luna 2024"]
    assert len(luna) == len({r["VIRAC2"] for r in luna}) == 69
    cols = [
        "IR_basic_kms",
        "Updated_kms",
        "IR_fixed_parallax_kms",
        "Omit_min_kms",
        "Omit_max_kms",
    ]
    values, better, mask = [], [], []
    for r in luna:
        name = r["Object"]
        ir, paper = fields[name, "IR"], fields[name, "paper"]
        separations = points(paper)[0].separation(points(ir)).arcsec
        target = ir[np.argmin(separations)]
        assert min(separations) < 0.07 and target["id"] == r["VIRAC2"]
        assert abs(float(target["Ks"]) - float(paper[0]["Ks"])) < 0.08
        assert target["used"] == r["IR_positions"]
        c = points([target])[0]
        d = float(r["Paper_distance_kpc"])
        solar = solar_motion(c, d)
        check_match(r, c, target, ir, fields[name, "DR4"], d, solar)
        v, improved = refit(c, target, frames[name], d, solar)
        printed = np.array([float(r[k]) for k in cols])
        assert np.all(abs(v - printed) < [0.0051] * 3 + [0.0501] * 2), (
            name,
            v,
            printed,
        )
        values.append(v)
        better.append(improved)
        mask.append(float(r["Reported_kms"]) > 1000)
    high = np.array(values)[mask]
    assert len(high) == 25
    print("Luna 2024: verified 69 fits, fields and year tests.")
    print(
        "Among 25 reports above 1000, still above by test:",
        dict(zip(cols, np.sum(high > 1000, axis=0).tolist())),
    )
    print(
        "Lower prediction RMS on withheld years:", sum(np.array(better)[mask]), "/ 25"
    )
    print(
        "DR4 among the 25:",
        dict(Counter(r["DR4_status"] for r, selected in zip(luna, mask) if selected)),
    )
