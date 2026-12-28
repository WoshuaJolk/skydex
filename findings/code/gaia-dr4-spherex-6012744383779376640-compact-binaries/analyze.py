#!/usr/bin/env python3
"""Standalone Skydex verification script for Gaia DR4 + SPHEREx DR1 7-gate dark-companion audit."""
import json
from pathlib import Path
import pandas as pd

HERE = Path(__file__).resolve().parent


def main() -> None:
    cat = pd.read_csv(HERE / "catalog.csv")
    print(f"Loaded {len(cat)} audited targets from {HERE.name}")
    cols = [
        c for c in [
            "source_id", "channel", "period_med_d", "m2_med_msun", "m2_p05_msun",
            "rv_verdict", "phot_verdict", "sed_status", "delta_bic_ir",
            "n_controls_fetched", "controls_pass", "final_tier", "overall_survivor",
        ] if c in cat.columns
    ]
    print(cat[cols].head(20).to_string(index=False))
    if (HERE / "summary.json").exists():
        summary = json.loads((HERE / "summary.json").read_text())
        print("\nAudit summary:", json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
