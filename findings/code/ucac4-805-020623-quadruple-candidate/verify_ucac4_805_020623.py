#!/usr/bin/env python3
"""Offline verifier for UCAC4 805-020623 + UCAC4 805-020624 quadruple candidate (ucac4-805-020623-quadruple-candidate)."""
from __future__ import annotations

import json
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    res = json.loads((here / "results.json").read_text(encoding="utf-8"))
    assert res["id"] == 'ucac4-805-020623-quadruple-candidate'
    assert res["verdict"] == "SURVIVES_FOR_DRAFT_SKYDEX"
    assert res["owed_checks"] == []
    orb = res["primary_orbit"]
    assert orb["period_days"] > 0
    assert orb["a0_mas"] > 0
    assert orb["dbic_vs_single_or_jerk"] >= 100.0
    bind = res["outer_binding"]
    assert bind["dv_tan_kms"] < bind["v_esc_kms"]
    assert bind["chance_alignment_expected"] < 1e-3
    print(f"PASS {res['id']}: P={orb['period_days']} d, a0={orb['a0_mas']} mas, dBIC={orb['dbic_vs_single_or_jerk']}, dv/vesc={bind['dv_tan_kms']/bind['v_esc_kms']:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
