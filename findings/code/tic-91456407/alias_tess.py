"""Compare the SCoPe period as an equally spaced dip train to the ZTF two-dip prediction.
Run python3 alias_tess.py FITS_DIR next to pixel.py. Uses numpy only.
"""
import sys
from pathlib import Path

import numpy as np
from pixel import PERIOD, PHASE, T0, event, mask, read

SCOPE = 5.173316388889545
NGRID = 802
SECTORS = (54, 75, 81, 82)


def load(folder):
    for sector in SECTORS:
        file, = folder.glob(f"tess-s{sector:04d}-*-*_302.247802_31.276594_9x9_astrocut.fits")
        times, values, xy, _ = read(file)
        signal = values.reshape(len(times), 81) @ mask(*xy).ravel()
        yield sector, times, signal


def predict(data, period, phase, shift):
    """Return all centers inside the observing spans, including coverage gaps."""
    rows = []
    for sector, t, signal in data:
        epoch = T0 + shift
        for j, frac in enumerate((0., phase)):
            first = int(np.ceil((t[0] - epoch) / period - frac))
            last = int(np.floor((t[-1] - epoch) / period - frac))
            for i in range(first, last + 1):
                center = epoch + (i + frac) * period
                depth = event(t, signal, center)
                rows.append((sector, j, center, np.nan if depth is None else float(depth)))
    return sorted(rows)


def metrics(rows):
    values = np.array([x[3] for x in rows if np.isfinite(x[3])])
    groups = [[v for _, j, _, v in rows if j == k and np.isfinite(v)] for k in (0, 1)]
    medians = [np.median(g) if g else np.nan for g in groups]
    return (len(values), int(np.sum(values > 0)), np.median(values) if len(values) else np.nan,
            len(groups[0]), len(groups[1]), *medians, np.mean(medians))


def report(label, rows):
    print(label)
    print("sector in-span usable positive median nA nB median_A median_B balanced")
    for sector in (*SECTORS, "all"):
        subset = [r for r in rows if sector == "all" or r[0] == sector]
        n, pos, med, na, nb, ma, mb, score = metrics(subset)
        print(f"{sector!s:>6} {len(subset):7d} {n:6d} {pos:8d} {med:6.4f} {na:2d} {nb:2d}"
              f" {ma:8.4f} {mb:8.4f} {score:8.4f}")
    print("sector group predicted_approx_HMJD weighted_amplitude")
    for sec, j, t, v in sorted(rows, key=lambda r: r[2]):
        print(f"{sec} {'AB'[j]} {t:.6f} {v:.4f}")


def main(folder):
    data = list(load(folder))
    print("Same WCS aperture, sky annulus, local quadratic and Gaussian as pixel.py.")
    print("Positive means dimming in weighted e-/s. Balanced = mean of A and B medians.")
    print("In-span counts include gaps. Missing coverage = nan. Times approximate.")
    ref = predict(data, PERIOD, PHASE, 0.)
    report(f"Fixed ZTF prediction T0={T0} P={PERIOD} phase={PHASE}", ref)
    shifts = SCOPE * np.arange(NGRID) / NGRID
    # A and B are consecutive even/odd events in a one-dip-per-SCoPe-period
    # model. Grouping them in pairs preserves the metric used in pixel.py.
    scans = [predict(data, 2 * SCOPE, .5, s) for s in shifts]
    results = np.array([metrics(rows) for rows in scans])
    best = np.nanargmax(results[:, -1])
    print(f"SCoPe P={SCOPE} d. One globally shared shift on {NGRID} grid points in [0, P).")
    print(f"Grid step {SCOPE/NGRID:.8f} d. Best balanced shift {shifts[best]:.8f} d."
          f" Epoch {T0 + shifts[best]:.8f}.")
    print(f"Valid balanced scores {np.isfinite(results[:, -1]).sum()}/{NGRID}."
          f" Usable counts range {int(results[:,0].min())} to {int(results[:,0].max())}.")
    report("Best SCoPe balanced score, shared epoch across sectors", scans[best])
    other = np.nanargmax(results[:, 2])
    print(f"Optimizing the pooled median instead gives {results[other, 2]:.4f}"
          f" at shift {shifts[other]:.8f} d, usable {int(results[other, 0])}"
          f" positive {int(results[other, 1])}.")
    print("Descriptive template test, no formal false-alarm probability or exclusion of other shapes.")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
