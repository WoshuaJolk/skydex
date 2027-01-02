#!/usr/bin/env python3
"""Read the 16 DESI spectra again, find each redshift with a blind scan, and recompute the numbers in the entry.
Needs numpy and scipy, runs offline in under a minute. Writes chart.csv."""
import csv, math, pathlib
import numpy as np
from scipy.ndimage import median_filter

HERE = pathlib.Path(__file__).parent
C = 299792.458
H0, OM = 70.0, 0.3
EMISSION = {"[OII]": 3728.8, "H beta": 4862.7, "[OIII]4960": 4960.3, "[OIII]5008": 5008.24, "H alpha": 6564.6,
            "[NII]": 6585.3, "[SII]6718": 6718.3, "[SII]6733": 6732.7}
ABSORPTION = {"Ca K": 3934.8, "Ca H": 3969.6, "H delta": 4102.9, "H gamma": 4341.7, "Mg b": 5176.6, "Na D": 5894.6}
RED = {"H alpha", "[NII]", "[SII]6718", "[SII]6733"}
GRID = np.arange(-0.0005, 0.5, 0.0001)


def line_strength(f, iv, sigma):
    """signal to noise of a Gaussian line of this width (Angstrom) at every pixel, after removing the continuum"""
    use = iv > 0
    x = np.interp(np.arange(len(f)), np.flatnonzero(use), f[use])
    r = (x - median_filter(x, 151, mode="nearest")) * use
    k = np.arange(-int(4 * sigma / 0.8), int(4 * sigma / 0.8) + 1)
    t = np.exp(-0.5 * (k * 0.8 / sigma) ** 2)
    top, low = np.convolve(r * iv, t, "same"), np.convolve(iv, t * t, "same")
    sn = top / np.sqrt(np.maximum(low, 1e-9))
    sn[low < 0.025 * np.median(low[low > 0])] = 0
    sn[np.convolve(use.astype(float), np.ones(len(k)) / len(k), "same") < 0.9] = 0
    return sn / np.maximum(1.4826 * median_filter(abs(sn), 501, mode="nearest"), 1)


def scan(w, f, e):
    iv = np.where(e > 0, 1 / np.where(e > 0, e, 1) ** 2, 0)
    narrow, wide = line_strength(f, iv, 1.6), line_strength(f, iv, 5.0)
    s = {n: np.interp(l * (1 + GRID), w, narrow, left=0, right=0) for n, l in EMISSION.items()}
    s.update({n: -np.interp(l * (1 + GRID), w, wide, left=0, right=0) for n, l in ABSORPTION.items()})
    j = int(np.argmax(sum(np.clip(v, 0, 15) ** 2 for v in s.values())))
    return GRID[j], {n: v[max(0, j - 2):j + 3].max() for n, v in s.items()}


def distance(z):
    """luminosity distance in Mpc"""
    x = np.linspace(0, z, 2001)
    y = 1 / np.sqrt(OM * (1 + x) ** 3 + 1 - OM)
    return (1 + z) * C / H0 * float(((y[1:] + y[:-1]) / 2).sum() * (x[1] - x[0]))


G = list(csv.DictReader(open(HERE / "galaxies.csv", encoding="utf8")))
spec = {}
for part in ("background_1", "background_2", "at_host"):
    path = HERE / f"spectra_{part}.csv"
    d = np.genfromtxt(path, delimiter=",", skip_header=1)
    heads = open(path, encoding="utf8").readline().strip().split(",")
    for i in range(1, len(heads), 2):
        spec[heads[i].removesuffix("_flux")] = (d[:, 0], d[:, i], d[:, i + 1])

count, chart, dist, mags = {}, [], [], []
for r in G:
    v = r["verdict"]
    count[v] = count.get(v, 0) + 1
    if r["name"] not in spec:
        continue
    z, lines = scan(*spec[r["name"]])
    cz, host = z * C, float(r["host_cz_km_s"])
    strong = [n for n, s in lines.items() if s >= 5]
    assert len(strong) >= 2 and abs(z - float(r["desi_z"])) * C < 300 and float(r["fibre_offset_arcsec"]) <= 1.5, r["name"]
    # stricter than the written rule: strong lines in two separate parts of the spectrum
    assert set(strong) & RED and set(strong) - RED, r["name"]
    assert (cz > 5000 and cz - host > 1000) if v == "background" else abs(cz - host) < 500, r["name"]
    dl = distance(z)
    mag = float(r["g_mag"]) - 5 * math.log10(dl * 1e5)
    old = float(r["g_mag"]) - 5 * math.log10(float(r["host_distance_mpc"]) * 1e5)
    print(f"{r['name']:12s} {v:10s} z {z:.4f} cz {cz:6.0f} host {r['assumed_host']} {host:5.0f} distance {dl:4.0f} Mpc "
          f"(listed {r['host_distance_mpc']}) M_g {mag:6.1f} (at host {old:6.1f}) lines: "
          + ", ".join(f"{n} {lines[n]:.0f}" for n in strong))
    chart.append([r["name"], round(host)] + ([round(cz), ""] if v == "background" else ["", round(cz)]))
    if v == "background":
        dist.append((dl, dl / float(r["host_distance_mpc"]))); mags.append((mag, old))
print("verdicts", count)
print("background: distance %.0f to %.0f Mpc, %.1f to %.1f times the listed one" % (min(d[0] for d in dist), max(d[0] for d in dist), min(d[1] for d in dist), max(d[1] for d in dist)))
print("background: M_g %.1f to %.1f, brighter than -18: %d; at the host's distance %.1f to %.1f" % (max(m[0] for m in mags), min(m[0] for m in mags), sum(m[0] < -18 for m in mags), max(m[1] for m in mags), min(m[1] for m in mags)))
print("background seen in an earlier look:", sum(r["line_list_seen_before"] == "1" for r in G if r["verdict"] == "background"))
near = [(float(r["desi_z"]) * C, float(r["host_cz_km_s"])) for r in G if r["verdict"] in ("at host", "elsewhere")]
gap = [abs(v - h) for v, h in near]
swapped = sum(abs(v - h) < 400 for v, _ in near for _, h in near) / len(near)
print("nearby galaxies: %d of %d within 400 km/s of their own host; %.1f expected with the hosts swapped at random" % (sum(g < 400 for g in gap), len(gap), swapped))
K = list(csv.DictReader(open(HERE / "controls.csv", encoding="utf8")))
ok = [abs(float(r["our_z"]) - float(r["published_z"])) * C < 300 for r in K]
print("control: %d of %d published redshifts agree within 300 km/s; not:" % (sum(ok), len(K)), [r["name"] for r, o in zip(K, ok) if not o])
with open(HERE / "chart.csv", "w", newline="") as f:
    o = csv.writer(f, lineterminator="\n")
    o.writerow(["name", "host_velocity", "background", "at_host", "equal"])
    for c in sorted(chart, key=lambda c: c[1]):
        o.writerow(c + [c[1]])
