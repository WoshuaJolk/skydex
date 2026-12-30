#!/usr/bin/env python3
"""Offline consistency verification script for fdr0002 (FDR0002)."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    with (HERE / "astrometry.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    meas = json.loads((HERE / "measurements.json").read_text(encoding="utf-8"))
    ctrl = json.loads((HERE / "controls.json").read_text(encoding="utf-8"))
    cats = json.loads((HERE / "catalogs.json").read_text(encoding="utf-8"))

    orb = meas["orbit"]
    assert orb["frame"] == "heliocentric_ecliptic_J2000", orb["frame"]
    assert len(rows) == orb["n_obs"] == 10, len(rows)
    assert all(r["note"] == "included_in_fit" for r in rows)
    jds = sorted(float(r["jd_utc"]) for r in rows)
    assert len({(r["mpc_code"], float(r["jd_utc"])) for r in rows}) == len(rows)
    span_yr = (jds[-1] - jds[0]) / 365.25
    assert abs(span_yr - float(orb["arc_years"])) <= 0.001, (span_yr, orb["arc_years"])

    res = meas["residuals_east_north_arcsec"]
    assert len(res) == len(rows)
    rms = math.sqrt(math.fsum(x * x + y * y for x, y in res) / len(res))
    assert abs(rms - float(orb["fit_rms_arcsec"])) <= 5e-5, (rms, orb["fit_rms_arcsec"])

    assert ctrl["raw_ori_provenance"]["all_claimed_epochs_verified"] is True
    assert ctrl["empirical_controls"]["all_claimed_epochs_pass"] is True
    assert ctrl["contamination"]["all_claimed_epochs_clear"] is True
    assert len(cats.get("publication_checks", {})) >= 10

    print(
        f"OK fdr0002: {len(rows)} fitted obs, frame={orb['frame']}, "
        f"a={orb['a_au']:.4f} au, e={orb['e']:.4f}, i={orb['i_deg']:.4f} deg, "
        f"arc={span_yr:.3f} yr, RMS={rms:.5f} arcsec"
    )


if __name__ == "__main__":
    main()
