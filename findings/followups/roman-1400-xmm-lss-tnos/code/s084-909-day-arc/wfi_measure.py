"""Re-measure WFI colors and same-field subtraction from native pixels."""

import sys, shutil
from pathlib import Path
import pandas as pd, numpy as np
import wfi_source as s
import wfi_pair as p
import wfi_color as w
import wfi_cross as c
import wfi_aperture as a


def main():
    if len(sys.argv) < 2:
        raise SystemExit("wfi_measure.py CACHE [newcal]")
    for r in s.manifest().itertuples(index=False):
        s.verify(r)
    for name in ("S084-cross-plan.csv", "S084-frozen-wfi.csv"):
        shutil.copy(s.source / name, s.out)
    a.run()
    p.compare()
    folder = s.out if "newcal" in sys.argv else s.source
    correction = w.calibration(pd.read_csv(folder / "S084-zeropoints.csv"))
    solar = pd.read_csv(folder / "solar.csv")
    estimates = w.measured()
    result = w.summarize(estimates, correction, solar)
    c.run()
    ref = pd.read_csv(s.source / "S084-colors.csv").set_index("band")
    for name in ("flux_nJy", "error_nJy", "AB", "R"):
        np.testing.assert_allclose(result[name], ref[name], rtol=3.0e-6)
    print("Five WFI bands verified against the public native crops")


if __name__ == "__main__":
    main()
