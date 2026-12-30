#!/usr/bin/env python3
"""Reproduce RP5006 summary metrics, arc length, and tangential parallax curvature from astrometry.csv.
Credit: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)."""
import csv
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def main():
    objs = list(csv.DictReader((HERE / "objects.csv").open()))
    ast = list(csv.DictReader((HERE / "astrometry.csv").open()))
    assert len(objs) == 1 and objs[0]["object"] == "RP5006"
    assert len(ast) == 5
    o = objs[0]
    mjd = np.array([float(r["mjd_utc"]) for r in ast])
    ra = np.array([float(r["ra_deg"]) for r in ast])
    dec = np.array([float(r["dec_deg"]) for r in ast])
    arc = float(mjd.max() - mjd.min())
    assert abs(arc - float(o["arc_days"])) < 0.01
    psv = [ln.split("|") for ln in (HERE / "astrometry.psv").read_text().splitlines() if ln.startswith("RP5006|")]
    assert len(psv) == len(ast)
    for r, p in zip(ast, psv):
        assert r["obs_utc"] == p[8].strip() and r["ra_deg"] == p[9].strip() and r["dec_deg"] == p[10].strip()
    t = mjd - mjd.mean()
    ra0, dec0 = float(ra.mean()), float(dec.mean())
    x = (ra - ra0) * math.cos(math.radians(dec0)) * 3600.0
    y = (dec - dec0) * 3600.0
    lin_res = np.hypot(x - np.polyval(np.polyfit(t, x, 1), t), y - np.polyval(np.polyfit(t, y, 1), t))
    quad_res = np.hypot(x - np.polyval(np.polyfit(t, x, 2), t), y - np.polyval(np.polyfit(t, y, 2), t))
    print(f"RP5006 verified: {len(ast)} epochs over {arc:.3f} d | AB {o['ab_mag']} | d={o['d_best_au']} au (95% CI {o['d_lo_95_au']}-{o['d_hi_95_au']} au)")
    print(f"Holdback confirmation: S/N {o['holdback_sn']} vs max ctrl {o['holdback_max_ctrl_sn']}, flux ratio {o['holdback_flux_ratio']}, rank {o['holdback_rank']}/{int(o['holdback_n_controls'])+1} ({o['holdback_n_usable']} usable exp)")
    print(f"Tangential RMS: linear {math.sqrt(np.mean(lin_res**2))*1000:.1f} mas -> quadratic {math.sqrt(np.mean(quad_res**2))*1000:.1f} mas")


if __name__ == "__main__":
    main()
