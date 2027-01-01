#!/usr/bin/env python3
"""Speed swing of the bright star in the M37 triple, from 32 public Gaia DR4 spectra.

Needs numpy. Downloads the EPOCH_SPECTRUM_RVS file (0.4 MB) from the ESA Gaia archive, or give
the path of a saved copy. Eight absorption lines with free depths and widths are fitted to all
spectra together; the level and slope of each spectrum are removed from data and model. 15 s.
"""
import csv, io, os, sys, urllib.request, zipfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
URL = ("https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_SPECTRUM_RVS&ID=Gaia+DR4+3451181560082149376"
       "&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv")
C = 299792.458
P1, T0 = 2.3980048, 2457915.87213                 # days; mid-eclipse, BJD
CALCIUM = [850.035, 854.444, 866.452]              # nm, vacuum
PASCHEN = [846.959, 850.482, 854.773, 860.075, 866.740]
W_CA, W_PA = [12, 20, 30, 45, 65, 90], [60, 110, 180, 280]   # line widths tried, km/s
V = np.arange(-170, 171, 4.0)
SWING, MEAN = np.arange(-112, 113, 8.0), np.arange(-20, 53, 8.0)
SCALE = 0.7436                                     # reduced chi2 of the best fit


def load():
    times = {r["transit_id"]: float(r["bjd_tdb"]) for r in csv.DictReader(open(os.path.join(HERE, "spectrum_times.csv")))}
    raw = open(sys.argv[1], "rb").read() if len(sys.argv) > 1 else urllib.request.urlopen(URL, timeout=120).read()
    spectra, phases = [], []
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        for name in sorted(z.namelist()):
            rows = [r for r in csv.DictReader(io.StringIO(z.read(name).decode())) if r["flux"] and r["flux_error"]]
            w, f, e = (np.array([float(r[k]) for r in rows]) for k in ("wavelength", "flux", "flux_error"))
            ok = np.isfinite(f) & (e > 0) & (abs(f - 1) < 6 * e)
            spectra.append((np.log(w[ok]) * C, f[ok] - 1, e[ok]))
            phases.append((times[rows[0]["transit_id"]] - T0) / P1 % 1)
    return spectra, np.array(phases)


def tables(spectra):
    nw = len(W_CA) * len(W_PA)
    N = np.zeros((len(spectra), len(V), nw, 8, 8)); B = np.zeros((len(spectra), len(V), nw, 8))
    line = lambda x, v, lam, w: np.exp(-0.5 * ((x - v - np.log(lam) * C) / w) ** 2)
    for i, (x, y, e) in enumerate(spectra):
        Q = np.linalg.qr(np.c_[np.ones(len(x)), x - x.mean()] / e[:, None])[0]
        yy = y / e; yy = yy - Q @ (Q.T @ yy)
        for j, v in enumerate(V):
            ca = [np.stack([line(x, v, l, w) for l in CALCIUM], 1) for w in W_CA]
            pa = [np.stack([line(x, v, l, w) for l in PASCHEN], 1) for w in W_PA]
            for k, (a, b) in enumerate((a, b) for a in ca for b in pa):
                A = np.c_[a, b] / e[:, None]; A = A - Q @ (Q.T @ A)
                N[i, j, k] = A.T @ A; B[i, j, k] = A.T @ yy
    return N, B


def profile(N, B, idx, wave):
    out = np.zeros(len(SWING))
    for a, K in enumerate(SWING):
        for g in MEAN:
            j = np.rint((K * wave[idx] + g + 170) / 4).astype(int)
            b = B[idx, j].sum(0); th = np.linalg.solve(N[idx, j].sum(0) + 1e-6 * np.eye(8), b[..., None])[..., 0]
            out[a] = max(out[a], (th * b).sum(1).max())
    return (out - out[len(SWING) // 2]) / SCALE


def peak(d):
    b = int(np.clip(d.argmax(), 1, len(d) - 2)); p = np.polyfit(SWING[b - 1:b + 2], d[b - 1:b + 2], 2)
    return -p[1] / 2 / p[0], (-1 / p[0]) ** 0.5, d.max()


def second_method(spectra, ph, smooth, swings, mean=14.3):
    """Compare each spectrum with the average of the other 31, moved to rest; chi2 for each swing."""
    step = 0.025 / 858 * C; n = 2600; x0 = np.log(845.5) * C          # bins of 0.025 nm
    half = int(np.ceil(3 * smooth)); kern = np.exp(-0.5 * (np.arange(-half, half + 1) / smooth) ** 2)
    out, pixels = [], 0
    for K in swings:
        F, W, rest = np.zeros((len(ph), n)), np.zeros((len(ph), n)), []
        for i, (x, y, e) in enumerate(spectra):
            r = x - (mean - K * np.sin(2 * np.pi * ph[i])); rest.append(r)
            j = np.rint((r - x0) / step).astype(int)
            np.add.at(F[i], j, y / e ** 2); np.add.at(W[i], j, 1 / e ** 2)
        total, pixels = 0.0, 0
        for i, (x, y, e) in enumerate(spectra):
            a, b = (np.convolve(Z.sum(0) - Z[i], kern, "same") for Z in (F, W))
            ok = (rest[i] > np.log(846.8) * C) & (rest[i] < np.log(869.2) * C)
            m = np.interp(rest[i][ok], x0 + step * np.arange(n), a / np.maximum(b, 1e-9))
            total += (((y[ok] - m) / e[ok]) ** 2).sum(); pixels += ok.sum()
        out.append(total)
    return np.array(out), pixels


def main():
    spectra, ph = load(); n = len(spectra); everything = np.arange(n)
    N, B = tables(spectra); wave = -np.sin(2 * np.pi * ph)
    K, err, gain = peak(profile(N, B, everything, wave))
    drop = np.array([peak(profile(N, B, np.delete(everything, i), wave))[0] for i in everything])
    jack = ((n - 1) / n * ((drop - drop.mean()) ** 2).sum()) ** 0.5
    print(f"{n} spectra: swing K = {K:.1f} km/s, fit error {err:.1f}, drop-one error {jack:.1f}; chi2 gain over no swing {gain:.1f}")
    for label, ix in (("even", everything[::2]), ("odd", everything[1::2]), ("first half", everything[:n // 2]), ("second half", everything[n // 2:])):
        print(f"  {label}: K = {peak(profile(N, B, ix, wave))[0]:.0f} km/s")
    rng = np.random.default_rng(1)
    sh = np.array([profile(N, B, everything, rng.permutation(wave)).max() for _ in range(200)])
    print(f"  200 shuffles of the dates: largest gain {sh.max():.1f}; as large as the real one: {(sh >= gain).sum()}")
    print("second method, each spectrum against the average of the others:")
    grid = np.arange(-120, 141, 5.0)
    for smooth in (1, 2, 4, 8, 16):
        c, pixels = second_method(spectra, ph, smooth, grid); b = int(np.clip(c.argmin(), 1, len(c) - 2)); red = c.min() / pixels
        q = np.polyfit(grid[b - 1:b + 2], c[b - 1:b + 2] / red, 2)
        print(f"  smoothing {smooth} bins: K = {-q[1] / 2 / q[0]:.0f} km/s, fit error {(1 / q[0]) ** 0.5:.1f}, chi2 gain {(c[24] - c.min()) / red:.1f}")
    def gain2(p):
        c, pixels = second_method(spectra, p, 2, np.arange(-100, 101, 10.0)); return (c[10] - c.min()) / (c.min() / pixels)
    real = gain2(ph); sh = np.array([gain2(rng.permutation(ph)) for _ in range(50)])
    print(f"  50 shuffles (smoothing 2): largest gain {sh.max():.1f}; as large as the real {real:.1f}: {(sh >= real).sum()}")


if __name__ == "__main__":
    main()
