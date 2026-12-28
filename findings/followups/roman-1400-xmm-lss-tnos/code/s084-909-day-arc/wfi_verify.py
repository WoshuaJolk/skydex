"""Offline checks for the supplied WFI flux tables, including same-sky controls."""

from pathlib import Path
from tempfile import TemporaryDirectory
import pandas as pd, numpy as np
import wfi_pair as p
import wfi_color as w

source = Path(__file__).resolve().parent / "wfi_data"


def verify():
    tab = pd.read_csv(source / "S084-paired-f213-translations.csv")
    sel = tab[tab.radius == 2.4]
    assert sel.usable.iloc[0]
    assert len(sel[sel.usable]) == 217
    for name in ("direct", "off", "paired", "first", "last"):
        a = p.reference(sel[name].to_numpy())
        print(
            "2.4px",
            name,
            "robust S %.3f, max |shift| %.3f in %d"
            % (a["z"], max(-a["min_ctrl"], a["max_ctrl"]), a["n"]),
        )
    np.testing.assert_allclose(
        (sel.direct - sel.off).to_numpy(), sel.paired, atol=2.0e-5
    )
    np.testing.assert_allclose(
        ((sel["first"] + sel["last"]) / 2).to_numpy(), sel.paired, atol=2.0e-5
    )
    with TemporaryDirectory() as temp:
        root = Path(temp)
        w.root = root
        tab = pd.read_csv(source / "S084-estimates.csv")
        ctrl = pd.read_csv(source / "aperture-scores.csv")
        np.savez(root / "S084-apertures.npz", S=ctrl.iloc[:, 2:].to_numpy(float))
        for tag in ["paired-f213-results", "paired-f213-phot"]:
            f = "S084-" + tag + ".csv"
            (root / f).write_bytes((source / f).read_bytes())
        correction = w.calibration(pd.read_csv(source / "S084-zeropoints.csv"))
        solar = pd.read_csv(source / "solar.csv")
        result = w.summarize(tab, correction, solar)
        ref = pd.read_csv(source / "S084-colors.csv").set_index("band")
        for name in ("flux_nJy", "error_nJy", "AB", "R"):
            np.testing.assert_allclose(result[name], ref[name], rtol=2.0e-7)
        print("Five WFI bands reproduced")


if __name__ == "__main__":
    verify()
