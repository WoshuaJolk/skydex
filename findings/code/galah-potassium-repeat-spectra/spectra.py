"""Request only 58 CCD4 spectra. Cache each response. Store derived line integrals."""

import sys
import time
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits


def flux(row, key, cache):
    sid = row["sobject_id_" + key]
    f = cache / f"{sid}_0.fits"
    if not f.exists():
        url = f"https://datacentral.org.au/vo/slink/links?ID={sid}&DR=galah_dr4&IDX=0&FILT=I&RESPONSEFORMAT=fits"
        time.sleep(2)
        req = urllib.request.Request(url, headers={"User-Agent": "GALAH-K-repeats/1.0"})
        with urllib.request.urlopen(req, timeout=90) as r:
            data = r.read()
        assert data.startswith(b"SIMPLE")
        f.write_bytes(data)
    y, h = fits.getdata(f, header=True)
    if int(h["OBJECT"]) != sid:
        print("Excluded header mismatch", sid, h["OBJECT"])
        return None
    assert h["BAND"] == "I" and abs(h["RV"] - row["v_bary_eff_" + key]) < 0.01
    wl = h["CRVAL1"] + (np.arange(len(y)) + 1 - h["CRPIX1"]) * h["CDELT1"] * h["PC1_1"]
    x = wl / (1 + row["rv_comp_1_" + key] / 299792.458) - 7698.9643
    assert x.min() < -2 and x.max() > 2 and np.all(np.diff(x) > 0)
    med = np.median(y[(abs(x) > 0.6) & (abs(x) < 1)])
    assert np.isfinite(med) and med > 0
    return x, y / med


def measure(p, cache):
    cache.mkdir(exist_ok=True, parents=True)
    v = p.rv_comp_1_out - p.v_bary_eff_out
    use = (
        ~p.train
        & (abs(v + 80) > 25)
        & (p.snr_px_ccd4_in > 60)
        & (p.snr_px_ccd4_out > 60)
    )
    assert use.sum() == 29
    result = []
    for _, row in p[use].iterrows():
        for key in ["in", "out"]:
            f = flux(row, key, cache)
            y = [row.id, key, row["sobject_id_" + key]]
            if f is not None:
                x, counts = f
                for w, off in [
                    (0.25, 0),
                    (0.35, 0),
                    (0.50, 0),
                    (0.35, -1.5),
                    (0.35, 1.5),
                ]:
                    grid = np.linspace(-w, w, 141) + off
                    y.append(1000 * np.trapezoid(1 - np.interp(grid, x, counts), grid))
            result.append(y)
    out = pd.DataFrame(
        result, columns=["id", "visit", "sid", "core25", "core35", "core50", "blue", "red"]
    )
    assert out.core35.notna().sum() == 57
    out.to_csv("integrals.csv", index=False, float_format="%.7f")


if __name__ == "__main__":
    measure(pd.read_csv("pairs.csv"), Path(sys.argv[1]))
