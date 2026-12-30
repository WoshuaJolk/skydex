"""Did the broad lines of the quasar AT 2022sfb brighten together with its light?

Compares the Liverpool Telescope spectrum taken near maximum (24 August 2022) with the Keck spectrum taken
in the quiet state (20 June 2025). Reads ../tables, writes ../tables/results.json.
Run: python line_test.py        needs numpy, pandas, scipy

m = strength of the broad lines relative to the light, 2022 divided by 2025.
m = 1: lines and light were magnified alike. m = 1 / 2.7 = 0.37: the light rose and the lines stayed as they were.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
T = HERE.parent / "tables" if (HERE.parent / "tables").is_dir() else HERE      # the tables: ../tables, or beside this program
AREA = getattr(np, "trapezoid", None) or np.trapz              # the name changed with numpy 2
Z = 2.356                                                      # redshift from the C IV line (our value; TNS gives 2.363)
RISE = 2.7                                                     # brightness on the Liverpool night against the Keck weeks (ZTF, see light_curve.json: g 2.62 +- 0.06 / 0.99, r 2.73 +- 0.05 / 1.00)
LINES = {"Si IV": (1375, 1425), "C IV": (1480, 1600), "He II": (1600, 1690), "C III]": (1820, 1980)}   # rest wavelength, angstrom
FREE = ((1275, 1290), (1318, 1328), (1350, 1370), (1445, 1475), (1690, 1705), (1770, 1800), (1980, 2010), (2020, 2085))
WINDOWS = (((1450, 1470), (1650, 1820)), ((1445, 1475), (1690, 1705), (1770, 1800)),
           ((1350, 1370), (1445, 1475), (1690, 1820)), ((1445, 1475), (1690, 1720)))                    # four choices of line-free light
GRID = np.arange(3900.0, 7900.0)


def width(w, f, windows, z=Z, lo=1500, hi=1600):
    """Equivalent width of C IV in the quasar's own frame, over a power law through the line-free windows."""
    r = w / (1 + z); s = np.zeros(len(r), bool)
    for a, b in windows:
        s |= (r >= a) & (r <= b)
    p = np.polyfit(np.log(r[s]), np.log(np.clip(f[s], 1e-30, None)), 1)
    c = np.exp(np.polyval(p, np.log(r))); k = (r >= lo) & (r <= hi)
    return float(AREA(f[k] / c[k] - 1, r[k]))


def continuum(w, f):
    r = w / (1 + Z); s = np.zeros(len(r), bool)
    for a, b in FREE:
        s |= (r >= a) & (r <= b)
    x = np.log(r / 1600); y = np.log(np.clip(f, 1e-3, None)); c = np.polyfit(x[s], y[s], 2)
    for _ in range(3):
        d = np.abs(y - np.polyval(c, x)); k = s & (d < 3 * 1.48 * np.median(d[s]) + 1e-6); c = np.polyfit(x[k], y[k], 2)
    return np.exp(np.polyval(c, x))


class Quiet:
    """The quiet Keck spectrum, blurred to the resolution of the Liverpool spectrum and split into light, tested lines and all other lines."""

    def __init__(self, w, f, lines):
        g = gaussian_filter1d(np.interp(GRID, w, gaussian_filter1d(f, 1.0)), np.sqrt(18.0 ** 2 - 5.0 ** 2) / 2.355)
        self.c = continuum(GRID, g); r = GRID / (1 + Z); extra = g / self.c - 1; self.t = np.zeros(len(GRID))
        for n in lines:
            k = (r >= LINES[n][0]) & (r < LINES[n][1]); self.t[k] = extra[k]
        self.o = extra - self.t

    def at(self, w, m, shift):
        return np.interp(w - shift, GRID, self.c) * (1 + m * np.interp(w - shift, GRID, self.t) + np.interp(w - shift, GRID, self.o))


def scaled(q, w, f, e, m, shift, npoly):
    """Best smooth function of wavelength x spectrum with line strength m."""
    x = (w - 5500) / 1500; A = np.array([q.at(w, m, shift) * x ** j for j in range(npoly)]).T / e[:, None]
    return (A @ np.linalg.lstsq(A, f / e, rcond=None)[0]) * e


def solve(q, w, f, e, npoly=3):
    """Bright spectrum = smooth function x (quiet continuum + m x quiet lines). The smooth function takes up the brightening, the light lost
    at the slit and any smooth error of either brightness scale. Free: m, the smooth function, a small wavelength shift."""
    r = least_squares(lambda p: (f - scaled(q, w, f, e, p[0], 10 * p[1], npoly)) / e, [1.0, 0.0]); return r.x[0], 10 * r.x[1], 2 * r.cost


def select(b, skip=None, lo=4160, hi=7000):
    w, f, e = b[:3]; k = np.isfinite(f) & (w > lo) & (w < hi)
    if len(b) > 3:
        k &= b[3] == 0                                         # samples hit by a cosmic ray
    if skip:
        k &= ~((w > skip[0]) & (w < skip[1]))
    return w[k], f[k], e[k]


def known_answers(q, w, f, e, truths, n=150, npoly=3, seed=7):
    """Artificial maximum spectra with a known m and the real leftover noise (moved along the spectrum), measured in the same way."""
    rng = np.random.default_rng(seed); m, sh, _ = solve(q, w, f, e, npoly); mod = scaled(q, w, f, e, m, sh, npoly); smooth = mod / q.at(w, m, sh); noise = (f - mod) / mod; out = {}
    for t in truths:
        true = q.at(w, t, sh) * smooth
        got = np.array([solve(q, w, true * (1 + np.roll(noise, rng.integers(15, len(w) - 15)) * rng.choice([-1, 1])), e * true / mod, npoly)[0] for _ in range(n)])
        out[str(t)] = {"mean": round(float(got.mean()), 2), "scatter": round(float(got.std()), 2), "smallest": round(float(got.min()), 2), "largest": round(float(got.max()), 2)}
    return out


def main():
    def rd(n, *c):
        t = pd.read_csv(T / n); return tuple(t[k].values.astype(float) for k in c)
    keck = {"our reduction": rd("keck_2025-06-20_our_reduction.csv", "wavelength_air_A", "flux_1e17"),
            "PypeIt": rd("keck_2025-06-20_pypeit.csv", "wavelength_vacuum_A", "flux_1e17")}
    lt = {"our extraction": rd("liverpool_2022-08-24_our_extraction.csv", "wavelength_A", "flux_1e17", "err_1e17", "cosmic_ray_or_bad"),
          "published": rd("liverpool_2022-08-24_published.csv", "wavelength_A", "flux_1e17", "err_1e17_our_estimate")}
    res = {"C IV width, angstrom, rest frame, four choices of line-free light": {**{f"2025 quiet, Keck, {k}": [round(width(w, f, c), 1) for c in WINDOWS] for k, (w, f) in keck.items()},
           "2022 maximum, Liverpool, published": [round(width(lt["published"][0], lt["published"][1], c), 1) for c in WINDOWS]}}
    best, every = {}, []
    for k, q in keck.items():
        for name, sel in (("all four lines", tuple(LINES)), ("C IV", ("C IV",)), ("C III]", ("C III]",))):
            Q = Quiet(*q, sel)
            for l, b in lt.items():
                best[f"{name} | Keck: {k} | Liverpool: {l}"] = round(float(solve(Q, *select(b))[0]), 2)
                every += [(name, solve(Q, *select(b, s), n)[0]) for n in (3, 4, 5) for s in (None, (5450, 5900))]
    v = pd.DataFrame(every, columns=["lines", "m"]).groupby("lines").m
    res["m, main fits"] = best
    res["m, 24 choices each: smallest, median, largest"] = {n: [round(float(q), 2) for q in (g.min(), g.median(), g.max())] for n, g in v}
    truths = tuple(round(x, 2) for x in (1 / RISE, RISE ** -0.55, 1.0))
    res["artificial spectra with known m, 150 each, all four lines"] = {l: known_answers(Quiet(*keck["our reduction"], tuple(LINES)), *select(b), truths) for l, b in lt.items()}
    res["artificial spectra with known m, 150 each, C IV"] = {l: known_answers(Quiet(*keck["our reduction"], ("C IV",)), *select(b), truths) for l, b in lt.items()}
    res["artificial spectra with known m, 150 each, C III]"] = {l: known_answers(Quiet(*keck["our reduction"], ("C III]",)), *select(b), truths) for l, b in lt.items()}
    p = pd.read_csv(T / "control_quasars_ren2024.csv"); s = p[(p.log10_light_ratio > np.log10(2.0)) & (p.log10_light_ratio < np.log10(3.6))]; r = 10 ** s.log10_CIV_width_ratio
    res["ordinary quasars that changed by a factor of 2.0 to 3.6 (Ren et al. 2024)"] = {"number": len(s), "median light ratio": round(float(10 ** s.log10_light_ratio.median()), 2),
        "C IV strength relative to the light, bright / faint: median": round(float(r.median()), 2), "middle 68 percent": [round(float(q), 2) for q in r.quantile([.16, .84])],
        "number at 1.00 or more (two decimals)": int((r.round(2) >= 1).sum()), "days between the two spectra in the quasar's own time, median": int(s.days_between_quasar_frame.median())}
    res["m expected"] = {"line light unchanged": round(1 / RISE, 2), "line light up by 15 percent": round(1.15 / RISE, 2), "slow adjustment over years (width ~ light^-0.55)": round(RISE ** -0.55, 2), "magnified alike": 1.0}
    (T / "results.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
