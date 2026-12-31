#!/usr/bin/env python3
"""Offline verifier for wdj162608-m-dwarf-triple-quadruple."""
from __future__ import annotations
import json
from pathlib import Path

def main() -> int:
    res = json.loads((Path(__file__).resolve().parent / "results.json").read_text(encoding="utf-8"))
    assert res["id"] == 'wdj162608-m-dwarf-triple-quadruple'
    assert res["verdict"] == "SURVIVES_FOR_DRAFT_SKYDEX"
    assert res["owed_checks"] == []
    assert res["outer_orbit"]["dbic_vs_single"] > 1000.0
    assert res["inner_orbit"]["dbic_vs_outer_only"] > 50.0
    assert res["inner_orbit"]["blind_dchi2"] > 4.0 * res["inner_orbit"]["null_max_dchi2_300"]
    assert res["light_budget"]["p_both_dark"] < 0.02
    assert res["outer_binding"]["dv_tan_kms"] < res["outer_binding"]["v_esc_kms"]
    print(f"PASS {res['id']}: P_in={res['inner_orbit']['period_days']} d (dchi2={res['inner_orbit']['blind_dchi2']}), P_out={res['outer_orbit']['period_days']} d, over_lum={res['light_budget']['over_luminosity_mag']} mag")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
