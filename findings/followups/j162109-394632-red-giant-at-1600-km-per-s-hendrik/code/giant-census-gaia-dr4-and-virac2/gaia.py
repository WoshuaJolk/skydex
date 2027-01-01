"""Check Gaia links and speeds using ESA source and neighbourhood extracts.

links.csv goes forward one release per row. Separations are in mas, delta_g
in mag. Use the nearest DR3 neighbour of a DR2 entry, then require a unique
DR4 probable_match. dr4.csv contains adopted Gaia IDs plus J162109. Native
Gaia units apply (degrees, mas, mas/yr, km/s and distance_gspphot in pc).
The two DR2 and nine LAMOST radial velocities are inputs from the census.
"""

import csv
from collections import Counter, defaultdict
from math import hypot, isclose
from pathlib import Path

import numpy as np
from astropy import units as u
from astropy.coordinates import CartesianDifferential, Galactocentric, SkyCoord

FRAME = Galactocentric(
    galcen_distance=8.122 * u.kpc,
    z_sun=20.8 * u.pc,
    galcen_v_sun=CartesianDifferential([12.9, 245.6, 7.78] * u.km / u.s),
)


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def verify_link(r, links):
    if r["Gaia_DR2"]:
        match = min(
            links["DR2", r["Gaia_DR2"]], key=lambda x: float(x["separation_mas"])
        )
        assert match["to_id"] == r["Gaia_DR3"], r["Object"]
    options = links["DR3", r["Gaia_DR3"]]
    good = [x for x in options if x["probable_match"] == "true"]
    if good:
        assert len(good) == 1 and good[0]["to_id"] == r["Gaia_DR4"], r["Object"]
        assert r["DR4_status"] == "Probable"
    else:
        nearest = min(options, key=lambda x: float(x["separation_mas"]))
        assert nearest["to_id"] == r["Neighbor_DR4"]
        assert r["DR4_status"] == "Unresolved" and not r["Gaia_DR4"]
        assert not r["Updated_kms"] and not r["RV_DR4_kms"]


def verify_speed(r, g):
    def compare(key, actual, tol=0.051):
        assert isclose(float(r[key]), actual, abs_tol=tol), (
            r["Object"],
            key,
            r[key],
            actual,
        )

    def xyz(d, rv):
        c = SkyCoord(
            ra=float(g["ra"]) * u.deg,
            dec=float(g["dec"]) * u.deg,
            distance=d * u.kpc,
            pm_ra_cosdec=float(g["pmra"]) * u.mas / u.yr,
            pm_dec=float(g["pmdec"]) * u.mas / u.yr,
            radial_velocity=rv * u.km / u.s,
        )
        return c.transform_to(FRAME).velocity.d_xyz.to_value(u.km / u.s)

    def transverse(d):
        # A unit radial velocity change supplies the sightline direction.
        v = xyz(d, 0)
        return np.linalg.norm(np.cross(xyz(d, 1) - v, v))

    assert bool(r["RV_DR4_kms"]) == bool(g["radial_velocity"])
    if g["radial_velocity"]:
        compare("RV_DR4_kms", float(g["radial_velocity"]), 0.00051)
    if r["DR4_motion_masyr"]:
        compare("DR4_motion_masyr", hypot(float(g["pmra"]), float(g["pmdec"])), 0.00051)

    if r["Measure"] == "Radial":
        if not g["radial_velocity"]:
            assert not r["Updated_kms"]
            return
        compare("Updated_kms", float(g["radial_velocity"]), 0.0051)
        return

    phot = float(g["distance_gspphot"]) / 1000
    if r["Measure"] == "Transverse":
        assert r["Study"] == "Luna 2019"
        if not r["Reported_kms"]:
            assert not r["Updated_kms"]
            return
        compare("Updated_kms", transverse(float(r["Paper_distance_kpc"])))
        compare("V_GSP_phot_kms", transverse(phot))
        return

    assert r["Measure"] == "Galactic total"
    origin = r["RV_source"]
    if origin == "DR4":
        rv = float(g["radial_velocity"])
        compare("RV_used_kms", rv, 0.00051)
    else:
        assert origin in {"LAMOST", "DR2"} and not g["radial_velocity"]
        rv = float(r["RV_used_kms"])
    at_phot = np.linalg.norm(xyz(phot, rv))
    compare("V_GSP_phot_kms", at_phot)
    if r["Basis"] == "DR4 corrected parallax" or r["V_inverse_kms"]:
        p = float(g["parallax"]) - float(g["tentative_parallax_bias"])
        assert p > 0
        at_inverse = np.linalg.norm(xyz(1 / p, rv))
        if r["V_inverse_kms"]:
            compare("V_inverse_kms", at_inverse)
        if r["V_plus_one_parallax_error_kms"]:
            d = 1 / (p + float(g["parallax_error"]))
            compare("V_plus_one_parallax_error_kms", np.linalg.norm(xyz(d, rv)))
    if r["Basis"] == "DR4 corrected parallax":
        compare("Distance_used_kpc", 1 / p, 0.00051)
        compare("Updated_kms", at_inverse, 0.0051 if r["Study"] == "Fu 2026" else 0.051)
    else:
        compare("Distance_used_kpc", phot, 0.000051)
        compare("Updated_kms", at_phot)


def check(root, rows):
    links = defaultdict(list)
    for q in load(root / "links.csv"):
        links[q["from_release"], q["from_id"]].append(q)
    src = {x["source_id"]: x for x in load(root / "dr4.csv")}
    assert len(src) == 249 and set(src) == {
        r["Gaia_DR4"] for r in rows if r["Gaia_DR4"]
    }
    counts = Counter()
    for r in rows:
        status = r["DR4_status"]
        if status in {"Probable", "Unresolved"}:
            verify_link(r, links)
        if status in {"Probable", "Native DR4"}:
            verify_speed(r, src[r["Gaia_DR4"]])
            counts["speed" if r["Updated_kms"] else "no speed"] += 1
            counts["RV"] += bool(r["RV_DR4_kms"])
        counts[status] += 1
    assert counts["Native DR4"] == 161 and counts["Probable"] == 87
    assert counts["Unresolved"] == 4 and counts["RV"] == 202
    assert counts["speed"] == 219 and counts["no speed"] == 29
    print(
        "Gaia: 248 comparisons, 202 DR4 radial velocities, 219 speed checks, 4 unresolved links"
    )


if __name__ == "__main__":
    directory = Path(__file__).resolve().parent
    check(directory, load(directory / "census.csv"))
