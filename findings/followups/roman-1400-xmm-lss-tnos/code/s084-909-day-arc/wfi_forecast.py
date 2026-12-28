"""Check every later WFI forecast against the frozen 2025 + 2024 fit."""

from pathlib import Path
import numpy as np, pandas as pd
from dynamics import pred, ang

base = Path(__file__).resolve().parent / "wfi_data"


def run():
    d = pd.read_csv(base / "S084-frozen-wfi.csv", float_precision="round_trip")
    ep = pd.read_csv(base / "observer.csv", float_precision="round_trip")
    m = pd.read_csv(base / "orbit.csv", float_precision="round_trip").iloc[0]
    z = m.to_numpy(float)
    assert list(d.exposure) == list(ep.exposure)
    ob = ep[["ox", "oy", "oz"]].to_numpy()
    ra, de = ang(pred(z, d.tdb.to_numpy(), ob))
    dist = np.hypot((ra - d.ra_deg) * np.cos(np.deg2rad(de)), de - d.dec_deg) * 3600.0
    assert max(dist) < 0.00002
    print(len(d), "forecasts verified,", sum(d.inside), "on-chip")
    p = pd.read_csv(base / "S084-local.csv")
    e = p.groupby("exposure")[
        ["sep", "sep_centroid", "sep_centroid_win", "sep_psf"]
    ].min()
    print("Nearest WFI catalog records in arcsec")
    print(e.round(3).to_string())
    q = pd.read_csv(base / "S084-apertures.csv")
    a = q[(q.visit == 73) & (q["filter"] == "F106")]
    print("F106 visit 73, from fixed forecasts")
    print(
        a[["exposure", "S", "s_formal", "east", "north"]]
        .round(4)
        .to_string(index=False)
    )
    assert len(a) == 3 and (a.S > 25.0).all()


if __name__ == "__main__":
    run()
