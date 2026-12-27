#!/usr/bin/env python3
"""Standalone Skydex verification script for Wave 2B 100-giant UV audit, RVS refutation, and confirmations."""
import json
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent


def main() -> None:
    t3 = pd.read_csv(HERE / "track3_giant_uv_audit.csv")
    e4 = pd.read_csv(HERE / "stage4_elite_audit.csv")
    w2b = pd.read_csv(HERE / "wave2b_gaia_forensics.csv")
    summary = json.loads((HERE / "summary.json").read_text())
    print(f"Track 3 giant UV audit: n={len(t3)}, unlocked={(t3['uv_ir_status'] == 'DARK_UV_IR_CONFIRMED').sum()}, "
          f"UV_EXCESS_FLAGGED={(t3['uv_ir_status'] == 'UV_EXCESS_FLAGGED').sum()}, "
          f"IR_refuted={(t3['uv_ir_status'] == 'REFUTED_LUMINOUS_IR_EXCESS').sum()}, "
          f"eRASS1_xray={(t3['xray_detected'] == 1).sum()}")
    print(f"Wave 2B Gaia RVS gates (n={len(w2b)}): {w2b['rv_gate_wave2b'].value_counts().to_dict()}")
    print(f"Stage 4 elite swarm: n={len(e4)}, novelty={e4['novelty_flag'].value_counts().to_dict()}")
    assert len(t3) == 100, "Expected 100 Track 3 giants"
    assert int((t3["uv_ir_status"] == "DARK_UV_IR_CONFIRMED").sum()) == 0, "Expected 0 giants unlocked"
    assert int((t3["uv_ir_status"] == "UV_EXCESS_FLAGGED").sum()) == 3, "Expected 3 UV_EXCESS_FLAGGED giants"
    assert int((t3["uv_ir_status"] == "REFUTED_LUMINOUS_IR_EXCESS").sum()) == 2, "Expected 2 IR-excess refutations"
    print("\nKey Wave 2B Falsifications & Confirmations:")
    print(json.dumps({
        "gate4_rvs_refutation": summary["gate4_rvs_refutation"],
        "gate5b_uv_hot_wd_characterization": summary["gate5b_uv_hot_wd_characterization"],
        "independent_spherex_confirmation": summary["independent_spherex_confirmation"],
    }, indent=2))


if __name__ == "__main__":
    main()
