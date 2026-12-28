"""Recover the 11.94-day transit signal of EPIC 212761920 from public K2 Campaign 17 light curves.

Downloads the EVEREST v2 and K2SFF light curves from MAST, removes slow trends with a running median that ignores the
signal, runs a box least squares (BLS) search on each curve and on its inverted copy, and measures each dip.
Needs numpy and astropy. Run: python check_signal.py
Writes folded_light_curve.csv and transit_depths.csv next to this script.
"""
import time
import urllib.error
import urllib.request
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.timeseries import BoxLeastSquares

EPIC, C = "212761920", "17"
P, T0, DUR = 11.9393, 2458180.972 - 2454833, 3.57 / 24  # period, mid-transit (BJD - 2454833), duration; days
BASE = "https://archive.stsci.edu/missions/hlsp"
HERE = Path(__file__).resolve().parent


def load(url, columns, extension):
    path = HERE / url.rsplit("/", 1)[1]
    if not path.exists():
        for attempt in range(6):  # the archive sometimes answers 503
            try:
                path.write_bytes(urllib.request.urlopen(url, timeout=120).read())
                break
            except urllib.error.HTTPError as err:
                if err.code != 503 or attempt == 5:
                    raise
                time.sleep(10)
    with fits.open(path) as h:
        return [np.array(h[extension].data[c], dtype=float) for c in columns]


def phase(t):
    return (t - T0 + P / 2) % P - P / 2


def noise(y):
    return 1.4826 * np.median(np.abs(y - np.median(y)))


def flatten(t, f, mask=True, half_window=0.75):
    """Divide by a 1.5-day running median (transits left out when mask is True), then drop upward outliers."""
    out = np.abs(phase(t)) > DUR / 2 + 0.03 if mask else np.ones(len(t), bool)
    med = np.array([np.median(f[out][np.abs(t[out] - x) < half_window]) for x in t])
    y = f / med - 1
    keep = np.abs(y) < 5 * noise(y)
    return t[keep], y[keep]


def search(t, y, label):
    periods = np.exp(np.arange(np.log(1), np.log(25), 0.25 * DUR / np.ptp(t)))
    r = BoxLeastSquares(t, y, np.full(len(t), noise(y))).power(periods, [2.5 / 24, 3.5 / 24, 5 / 24], objective="snr")
    i = int(np.argmax(r.power))
    print(f"{label}: strongest period {r.period[i]:.4f} d, S/N {r.depth_snr[i]:.1f}, depth {1e6 * r.depth[i]:.0f} ppm")


def depths(t, y):
    rows, s = [], noise(y)
    for n in range(-50, 50):
        d = t - (T0 + n * P)
        i, o = np.abs(d) < DUR / 2 - 0.01, (np.abs(d) > DUR / 2 + 0.03) & (np.abs(d) < 0.5)
        if i.sum() >= 4 and o.sum() >= 10:
            rows.append((T0 + n * P + 2454833, 1e6 * (y[o].mean() - y[i].mean()), 1e6 * s * np.sqrt(1 / i.sum() + 1 / o.sum()), i.sum()))
    return np.array(rows)


if __name__ == "__main__":
    d = f"c{C}/{EPIC[:4]}00000/{EPIC[4:]}"
    te, fe, q = load(f"{BASE}/everest/v2/{d}/hlsp_everest_k2_llc_{EPIC}-c{C}_kepler_v2.0_lc.fits", ("TIME", "FLUX", "QUALITY"), 1)
    ts, fs = load(f"{BASE}/k2sff/{d}/hlsp_k2sff_k2_lightcurve_{EPIC}-c{C}_kepler_v1_llc.fits", ("T", "FCOR"), "BESTAPER")
    ok = np.isfinite(te) & np.isfinite(fe) & ((q.astype(np.int64) & (2**23 - 1)) == 0)
    curves = {"EVEREST": (te[ok], fe[ok]), "K2SFF": (ts[np.isfinite(fs)], fs[np.isfinite(fs)])}
    all_rows = []
    for name, (t, f) in curves.items():
        tu, yu = flatten(t, f, mask=False)
        search(tu, yu, f"{name}, blind")
        search(tu, -yu, f"{name}, inverted (control)")
        tm, ym = flatten(t, f)
        dd = depths(tm, ym)
        w = 1 / dd[:, 2] ** 2
        m, e = (w * dd[:, 1]).sum() / w.sum(), w.sum() ** -0.5
        n2 = np.arange(len(dd)) % 2
        parts = [(w[k] * dd[k, 1]).sum() / w[k].sum() for k in (n2 == 0, n2 == 1)]
        errs = [w[k].sum() ** -0.5 for k in (n2 == 0, n2 == 1)]
        half = np.abs(phase(tm)) > 0.5
        sec = np.abs(np.abs(phase(tm)) - P / 2) < DUR / 2
        slope = np.polyfit(np.arange(len(dd)), dd[:, 1], 1, w=1 / dd[:, 2], cov="unscaled")
        print(f"{name}: mean depth {m:.0f} +- {e:.0f} ppm ({m / e:.1f} sigma, {len(dd)} transits); odd {parts[0]:.0f} +- {errs[0]:.0f}, even {parts[1]:.0f} +- {errs[1]:.0f}")
        print(f"{name}: phase 0.5 depth {-1e6 * ym[sec].mean():.0f} +- {1e6 * noise(ym) / np.sqrt(sec.sum()):.0f} ppm; depth trend {slope[0][0]:.0f} +- {slope[1][0, 0] ** 0.5:.0f} ppm per transit; scatter {1e6 * noise(ym):.0f} ppm")
        for r in dd:
            print(f"   {r[0]:.3f}  {r[1]:.0f} +- {r[2]:.0f} ppm")
            all_rows.append(f"{name},{r[0]:.4f},{r[1]:.1f},{r[2]:.1f},{int(r[3])}")
        if name == "EVEREST":
            x = 24 * phase(tm)
            k = np.abs(x) < 12
            folded = [(b + 0.25, 1e6 * ym[k][(x[k] >= b) & (x[k] < b + 0.5)].mean(), 1e6 * noise(ym) / np.sqrt(((x[k] >= b) & (x[k] < b + 0.5)).sum())) for b in np.arange(-12, 12, 0.5)]
    (HERE / "transit_depths.csv").write_text("light_curve,mid_transit_bjd,depth_ppm,error_ppm,points_in_transit\n" + "\n".join(all_rows) + "\n")
    (HERE / "folded_light_curve.csv").write_text("hours_from_mid_transit,flux_change_ppm,error_ppm\n" + "\n".join(f"{a:.2f},{b:.1f},{c:.1f}" for a, b, c in folded) + "\n")
