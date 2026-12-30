#!/usr/bin/env python3
"""Reproduce the JW1837A summary numbers from the CSV and PSV files.
Credit: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)."""
import csv
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parents[1] / "assets" / HERE.name
AU = 149597870.7
C = 299792.458 * 86400 / AU
GM = 0.01720209895 ** 2 * (1 + 1 / 1047.348644 + 1 / 3497.9018 + 1 / 22902.98 + 1 / 19412.26 + 1 / 328900.56 + 1 / 408523.7)


def main():
    o = next(csv.DictReader((HERE / "objects.csv").open()))
    ast = list(csv.DictReader((HERE / "astrometry.csv").open()))
    sw = [r for r in ast if r["channel"] == "SW"]
    assert len(sw) == int(o["n_sw_frames"]) == 8 and len(ast) - len(sw) == int(o["n_lw_frames"])

    psv = [ln.split("|") for ln in (HERE / "astrometry.psv").read_text().splitlines() if ln.startswith("JW1837A|")]
    assert len(psv) == len(sw)
    for r, p in zip(sw, psv):
        assert p[2] == "274" and r["obs_utc"] == p[8] and r["ra_deg"] == p[9] and r["dec_deg"] == p[10]
        assert all(abs(float(p[5 + k]) - float(r[f"jwst_{a}_km"])) < 1 for k, a in enumerate("xyz"))

    col = lambda rows, k: np.array([float(r[k]) for r in rows])
    t, ra, dec = col(sw, "mjd_utc"), col(sw, "ra_deg"), col(sw, "dec_deg")
    w = 1 / np.hypot(col(sw, "rms_ra_arcsec"), col(sw, "rms_dec_arcsec"))
    t0 = float(o["epoch_mjd_utc"])
    h = (t - t0) * 24
    cd = math.cos(math.radians(float(o["dec_deg"])))
    x, y = (ra - float(o["ra_deg"])) * cd * 3600, (dec - float(o["dec_deg"])) * 3600
    px, py = np.polyfit(h, x, 1, w=w), np.polyfit(h, y, 1, w=w)
    rate = math.hypot(px[0], py[0])
    pa = math.degrees(math.atan2(px[0], py[0])) % 360
    rms = math.sqrt(np.mean((x - np.polyval(px, h)) ** 2 + (y - np.polyval(py, h)) ** 2)) * 1000
    assert abs(rate - float(o["rate_arcsec_hr"])) < 0.002 and abs(pa - float(o["pa_deg"])) < 0.1
    assert abs(rms - float(o["rms_sw_mas"])) < 0.5 and abs((t.max() - t.min()) * 24 - float(o["arc_hours"])) < 0.001

    for f in ("F090W", "F115W", "F150W", "F200W", "F277W", "F356W", "F410M", "F444W"):
        with (HERE / "photometry.csv").open() as fh:
            rows = [r for r in csv.DictReader(fh) if r["band"] == f and r["used"] == "1"]
        iv = 1 / col(rows, "err_njy") ** 2
        flux = float((iv * col(rows, "flux_njy")).sum() / iv.sum())
        assert abs(31.4 - 2.5 * math.log10(flux) - float(o[f"ab_{f.lower()}"])) < 0.005

    # two-body distance scan from the JWST barycentric state in the FITS headers (middle of the arc)
    k = int(np.argmin(np.abs(t - t0)))
    xyz = lambda fmt: np.array([float(sw[k][fmt.format(a)]) for a in "xyz"])
    vo = xyz("jwst_bary_v{}_kms") * 86400 / AU
    obs = xyz("jwst_bary_{}_km") / AU + vo * (t0 - t[k])
    a, b = math.radians(float(o["ra_deg"])), math.radians(float(o["dec_deg"]))
    n = np.array([math.cos(b) * math.cos(a), math.cos(b) * math.sin(a), math.sin(b)])
    e = np.array([-math.sin(a), math.cos(a), 0.0])
    u = np.cross(n, e)
    wv = np.array([px[0], py[0]]) * 24 * math.pi / 180 / 3600
    bound, circ = [], []
    for d in np.geomspace(1.0, 600, 700):
        r = obs + d * n
        vesc = math.sqrt(2 * GM / np.linalg.norm(r))
        rd = np.linspace(-1.02, 1.02, 1201) * vesc - vo @ n
        v = vo + rd[:, None] * n + (wv[0] * e + wv[1] * u) * (d / (1 - rd / C))[:, None]
        h_ = np.cross(r, v)
        ecc = np.linalg.norm(np.cross(v, h_) / GM - r / np.linalg.norm(r), axis=1)
        if ecc.min() < 1:
            bound.append(d)
        if ecc.min() < 0.1:
            circ.append(d)
    assert abs(max(bound) / float(o["bound_d_max_au"]) - 1) < 0.03
    assert abs(min(circ) / float(o["e_lt_0p1_d_min_au"]) - 1) < 0.05 and abs(max(circ) / float(o["e_lt_0p1_d_max_au"]) - 1) < 0.05

    assert (ASSETS / "figure.webp").is_file() and len(list(ASSETS.glob("[sl]w?_f*.webp"))) == 16
    print(f"JW1837A verified: {len(sw)} SW + {len(ast) - len(sw)} LW positions over {o['arc_hours']} h")
    print(f"rate {rate:.4f} arcsec/hr, PA {pa:.2f} deg, SW RMS {rms:.1f} mas")
    print(f"bound (e<1) out to {max(bound):.1f} au; e<0.1 possible {min(circ):.1f}-{max(circ):.1f} au; distance is not measured")


if __name__ == "__main__":
    main()
