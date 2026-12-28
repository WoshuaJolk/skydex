#!/usr/bin/env python3
"""Mean iron of the 15 candidates that only DESI has observed, from iron lines alone.

Fetches 46 public DESI DR1 spectra (15 candidates, 31 stars with published iron), fits every iron line
between 3835 and 5395 A at once and prints the mean [Fe/H] of each group. Calcium, magnesium b, the CH
band and the cores of the hydrogen lines are left out.

Needs numpy, pandas, astropy, fsspec, aiohttp. Takes a few minutes, nearly all of it downloading.
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits

HERE = Path(__file__).resolve().parent
BASE = "https://desidata.s3.us-west-2.amazonaws.com/dr1/spectro/redux/iron/healpix"
C_KMS = 299792.458
NODES = [5300, 5700, 6100, 6500]
LEVELS = [-4.5, -4.0, -3.5, -3.0, -2.5]
HYDROGEN = [3836.5, 3890.2, 3971.2, 4102.9, 4341.7, 4862.7]
MASKED = [(3925, 3945), (4270, 4330), (5160, 5192)]
MASKED += [(h - 16, h + 16) if h > 3900 else (h - 9, h + 9) for h in HYDROGEN]
WRONG_SPEEDS = np.r_[0.0, np.arange(-2600, -250, 24.0), np.arange(251, 2600, 24.0)]
MODEL = pd.read_csv(HERE / "iron_model.csv")
WAVE = MODEL.wave_A.to_numpy(float)


def fetch(star):
    url = (f"{BASE}/{star.survey}/{star.program}/{star.healpix // 100}/{star.healpix}/"
           f"coadd-{star.survey}-{star.program}-{star.healpix}.fits")
    for attempt in range(4):
        try:
            with fits.open(url, use_fsspec=True, lazy_load_hdus=True) as hdul:
                row = int(np.where(hdul["FIBERMAP"].data["TARGETID"] == star.desi_targetid)[0][0])
                wave = hdul["B_WAVELENGTH"].data.astype(float)
                flux = hdul["B_FLUX"].section[row].astype(float)
                ivar = hdul["B_IVAR"].section[row].astype(float)
                ivar[hdul["B_MASK"].section[row] > 0] = 0
            return wave, flux, ivar
        except OSError:
            if attempt == 3:
                raise


def model(teff, level):
    """Hydrogen-only spectrum and relative depth of the iron lines at this temperature."""
    teff = np.clip(teff, NODES[0], NODES[-1])
    j = min(int(np.searchsorted(NODES, teff, side="right")) - 1, len(NODES) - 2)
    u = (teff - NODES[j]) / (NODES[j + 1] - NODES[j])
    mix = lambda name: (1 - u) * MODEL[name.format(NODES[j])] + u * MODEL[name.format(NODES[j + 1])]
    return mix("h_{}").to_numpy(float), -mix("fe_{}_" + f"{level:.1f}").to_numpy(float) / 1e5


def iron_strength(spectrum, teff, speed, level):
    """Numerator (true speed, then wrong speeds) and denominator of the line strength,
    where 1 means the strength of the model at this [Fe/H]."""
    wave, flux, ivar = spectrum
    rest = wave / (1 + speed / C_KMS)
    hydrogen, lines = model(teff, level)
    top, bottom = np.zeros(len(WRONG_SPEEDS)), 0.0
    for a in range(3835, 5395, 100):
        m = (rest > a) & (rest < a + 100) & (ivar > 0)
        for lo, hi in MASKED:
            m &= ~((rest > lo) & (rest < hi))
        if m.sum() < 55 or np.ptp(rest[m]) < 60:
            continue
        r, y = rest[m], flux[m]
        u = (r - a - 50) / 50
        smooth = np.vander(u, 4) * np.interp(r, WAVE, hydrogen)[:, None]
        w = w0 = np.sqrt(ivar[m])
        for _ in range(3):
            cont = smooth @ np.linalg.lstsq(smooth * w[:, None], y * w, rcond=None)[0]
            z = (y - cont) * w0
            w = np.where(np.abs(z) > 5 * max(1, z.std()), 0, w0)
        w = w / max(1, np.sqrt(((y - cont)**2 * w**2).sum() / max(1, (w > 0).sum() - 5)))
        q, _ = np.linalg.qr(smooth * w[:, None])
        for k, v in enumerate(WRONG_SPEEDS):
            t = np.interp(r / (1 + v / C_KMS), WAVE, lines) * cont * w
            t -= q @ (q.T @ t)
            top[k] += t @ ((y - cont) * w)
            if v == 0:
                bottom += t @ t
    return top, bottom


def abundance(strength):
    """[Fe/H] at which the strength is 1."""
    y = np.log10(np.maximum(strength, 1e-4))
    if y[0] < 0:
        return LEVELS[0] - y[0] / ((y[1] - y[0]) / (LEVELS[1] - LEVELS[0]))
    return float(np.interp(0, -y, LEVELS))


def group_mean(parts, dteff=0):
    top = [sum(p[dteff, x][0] for p in parts) for x in LEVELS]
    bottom = [sum(p[dteff, x][1] for p in parts) for x in LEVELS]
    s = np.array([t / b for t, b in zip(top, bottom)])
    err = np.array([max(b**-0.5, row[1:].std()) for b, row in zip(bottom, s)])
    return s[:, 0], err


def main():
    stars = pd.read_csv(HERE / "iron_stars.csv")
    with ThreadPoolExecutor(8) as pool:
        spectra = list(pool.map(fetch, stars.itertuples()))
    results = []
    for star, spectrum in zip(stars.itertuples(), spectra):
        results.append({(d, x): iron_strength(spectrum, star.teff_K + d, star.rv_kms, x)
                        for d in (0, -150, 150) for x in LEVELS})
    for name, index in stars.groupby("group").groups.items():
        parts = [results[i] for i in index]
        s, e = group_mean(parts)
        print(f"\n{name}: {len(parts)} stars, published mean {stars.published_feh[index].mean():.2f}")
        print(f"  [Fe/H] = {abundance(s):.2f}  (from {abundance(s - e):.2f} to {abundance(s + e):.2f}), "
              f"iron seen at {s[1] / e[1]:.1f} sigma")
        print("  strength against the model at -3.5: "
              f"{s[2]:.2f} +/- {e[2]:.2f}   temperature 150 K lower/higher: "
              f"{abundance(group_mean(parts, -150)[0]):.2f} / {abundance(group_mean(parts, 150)[0]):.2f}")
        left_out = [abundance(group_mean(parts[:i] + parts[i + 1:])[0]) for i in range(len(parts))]
        print(f"  leaving out any one star: {min(left_out):.2f} to {max(left_out):.2f}")


if __name__ == "__main__":
    main()
