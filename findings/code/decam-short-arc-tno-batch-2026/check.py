#!/usr/bin/env python3
"""Offline consistency verifier for decam-short-arc-tno-batch-2026."""
from __future__ import annotations

import csv
import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED_COUNT = 5
EXPECTED_IDS = ["DEC-SA01", "DEC-SA02", "DEC-SA03", "DEC-SA04", "DEC-SA05"]
FORBIDDEN = (
    "ADHOC-",
    "SKX_3N",
    "SKX_2N",
    "2016 TV93",
    "215.9071",
    "T09:H444983",
    "former DEC-SA02",
    "C:\\Users\\",
    "F:\\",
    "/Users/",
    "/home/",
)


def mjd_to_utc_date(mjd: float) -> str:
    dt = datetime(1858, 11, 17, tzinfo=timezone.utc) + timedelta(days=mjd)
    return dt.strftime("%Y-%m-%d")


def main() -> None:
    rows = list(csv.DictReader((HERE / "catalog.csv").open("r", encoding="utf-8")))
    meas = json.loads((HERE / "measurements.json").read_text(encoding="utf-8"))
    ctrl = json.loads((HERE / "controls.json").read_text(encoding="utf-8"))
    cats = json.loads((HERE / "catalogs.json").read_text(encoding="utf-8"))

    assert len(rows) == EXPECTED_COUNT, f"Expected {EXPECTED_COUNT} rows, got {len(rows)}"
    assert meas["count"] == EXPECTED_COUNT
    assert len(meas["objects"]) == EXPECTED_COUNT
    ids = [r["public_id"] for r in rows]
    assert ids == EXPECTED_IDS, f"Unexpected IDs: {ids}"
    assert [o["public_id"] for o in meas["objects"]] == EXPECTED_IDS

    # Parity, epoch consistency, kinematics, and catalog clearance checks
    for r, mo in zip(rows, meas["objects"]):
        pid = r["public_id"]
        ra, dec = float(r["ra_deg"]), float(r["dec_deg"])
        mjd = float(r["epoch_mjd"])
        assert 0.0 <= ra <= 360.0 and -90.0 <= dec <= 90.0
        assert r["epoch_utc"] == mjd_to_utc_date(mjd), f"{pid}: epoch_utc {r['epoch_utc']} != {mjd_to_utc_date(mjd)}"
        assert int(r["n_nights"]) >= 3
        assert float(r["span_days"]) >= 3.0
        assert 25.0 <= float(r["r_est_au"]) <= 100.0
        assert math.isclose(float(r["z_mf_center"]), float(mo["z_mf_center"]), abs_tol=1e-6)
        assert math.isclose(float(r["z_mf_center"]), float(ctrl["per_object_stack_controls"][pid]["z_mf_center"]), abs_tol=1e-6)
        assert float(r["split_a_z"]) > 2.0 and float(r["split_b_z"]) > 2.0
        assert cats["per_object"][pid]["mpcorb_1p6m_de440s_kinematic_match"] is False
        assert cats["per_object"][pid]["mpc_distant_match"] is False
        assert cats["per_object"][pid]["jpl_sbdb_local_match"] is False
        assert "ok_no_match" in cats["per_object"][pid]["jpl_sb_ident_2026_12_29"]

    # Pairwise separation sanity (at common epochs, must be > 60 arcsec)
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            if abs(float(rows[i]["epoch_mjd"]) - float(rows[j]["epoch_mjd"])) < 5.0:
                ddec = float(rows[i]["dec_deg"]) - float(rows[j]["dec_deg"])
                dra = ((float(rows[i]["ra_deg"]) - float(rows[j]["ra_deg"]) + 180.0) % 360.0) - 180.0
                sep = math.hypot(dra * math.cos(math.radians(float(rows[i]["dec_deg"]))), ddec) * 3600.0
                assert sep > 60.0, f"Too close: {rows[i]['public_id']} vs {rows[j]['public_id']} = {sep:.1f} arcsec"

    # Hygiene check across package text files (excluding this script's own literal tuple)
    for fn in ("catalog.csv", "measurements.json", "controls.json", "catalogs.json", "README.md"):
        txt = (HERE / fn).read_text(encoding="utf-8")
        for tok in FORBIDDEN:
            assert tok not in txt, f"{fn} contains forbidden token '{tok}'"

    print(f"OK: {EXPECTED_COUNT} distinct multi-night DECam short-arc TNO tracklets verified.")


if __name__ == "__main__":
    main()
