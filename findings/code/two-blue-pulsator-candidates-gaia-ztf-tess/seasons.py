"""Reproduce the ZTF season tests. Writes seasons.csv and trends.webp in the working directory."""
import csv
import io
import numpy as np
from astropy.time import Time
from scipy.optimize import minimize, minimize_scalar
from check import data, freq

P = 55.18165  # minutes
F = 1440 / P
H = np.arange(1, 6)


def design(phase):
    angle = 2 * np.pi * phase
    return np.column_stack((np.ones(len(phase)), np.cos(angle), np.sin(angle)))


def solve(x, y, e):
    w = x / e[:, None]
    c = np.linalg.lstsq(w, y / e, rcond=None)[0]
    resid = (y - x @ c) / e
    return resid @ resid, c


def drift(t, y, e, order=5):
    """Fit local frequency and quadratic phase jointly. The second parameter is in ppm/yr."""
    u = t - 2550.0
    harmonics = np.arange(1, order + 1)

    def objective(z):
        phase = (F + z[0] / 3000) * u - 0.5 * F * z[1] * 1e-6 * u**2 / 365.25
        return solve(design(phase[:, None] * harmonics), y, e)[0]

    # Local search around the measured 55-minute signal, starting on both sides of zero.
    opts = [minimize(objective, [0., start], method="Nelder-Mead",
                     options={"xatol": 1e-8, "maxiter": 600}) for start in (-1., 0., 1.)]
    best = min((s for s in opts if s.success), key=lambda s: s.fun)
    return best.x[1]


def delay(t, y, e, template):
    def loss(seconds):
        phase = (t * F - seconds / (P * 60))[:, None] * H
        model = design(phase) @ template
        x = np.column_stack((np.ones(len(t)), model))
        return solve(x, y, e)[0]

    opt = minimize_scalar(loss, bounds=(-550, 550), method="bounded")
    v = opt.x
    curvature = loss(v - 1) + loss(v + 1) - 2 * opt.fun
    return v, np.sqrt(2 * opt.fun / (len(t) - 3) / curvature)


def amplitudes(t, y, e):
    x = design(t[:, None] * freq)
    q, c = solve(x, y, e)
    w = x / e[:, None]
    cov = np.linalg.inv(w.T @ w) * q / (len(t) - len(c))
    pairs = c[1:].reshape(2, 3)
    amp = np.linalg.norm(pairs, axis=0)
    jac = np.vstack((np.zeros(3), np.diag(pairs[0] / amp), np.diag(pairs[1] / amp)))
    acov = jac.T @ cov @ jac
    diff = np.array([1., -1., 0.])
    return 1000 * np.r_[np.column_stack((amp, np.sqrt(acov.diagonal()))).ravel(),
                        diff @ amp, np.sqrt(diff @ acov @ diff)]


def seasons():
    rows = []
    for star in "AB":
        for band in ("zg", "zr"):
            t, y, e = data(star, band)
            years = Time(t + 2457000, format="jd", scale="utc").decimalyear.astype(int)
            if star == "A":
                template = solve(design(t[:, None] * F * H), y, e)[1]
                rates = [drift(t, y, e, n) for n in (1, 3, 5, 7)]
                print(band, "ppm/yr at orders 1,3,5,7", np.round(rates, 5),
                      "equal weights", round(drift(t, y, np.ones_like(e)), 5),
                      "ms/year at order 5", round(rates[2] * P * .06, 4))
            for year in np.unique(years):
                m = years == year
                row = [star, band, year, m.sum(), round(t[m].mean(), 5)]
                if star == "A":
                    v, err = delay(t[m], y[m], e[m], template)
                    rate = drift(t[~m], y[~m], e[~m])
                    row += [round(v, 3), round(err, 3), round(rate, 6)] + [""] * 8
                else:
                    row += [""] * 3 + list(amplitudes(t[m], y[m], e[m]).round(4))
                rows.append(row)
    return rows


def plot(rows):
    import matplotlib.pyplot as plt
    from PIL import Image
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.85), dpi=150)
    fig.subplots_adjust(left=.083, right=.978, bottom=.20, top=.79, wspace=.27)
    for j, ax in enumerate(axes):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#e1e7ed")
        ax.axhline(0, lw=1, color="#627585", ls="--")
        title = ["A    Pulses arrive earlier by 2025", "B    The stronger cycle changes"][j]
        ax.set_title(title, loc="left", size=15, weight="bold", pad=28, color="#172c40")
        ax.text(0, 1.037, ["Gaia DR4 4291239234350458624", "Gaia DR4 1617269522992413696"][j],
                transform=ax.transAxes, color="#415569", fontsize=11)
        for b, col, mark in [("zg", "#007872", "o"), ("zr", "#b04622", "s")]:
            subset = [r for r in rows if r[0] == "AB"[j] and r[1] == b]
            x = np.array([r[2] for r in subset]) + (-.065 if b == "zg" else .065)
            y = [r[5 if j == 0 else 14] for r in subset]
            dy = [r[6 if j == 0 else 15] for r in subset]
            ax.errorbar(x, y, dy, fmt=mark+"-", ms=5, capsize=2, lw=1.3, color=col, label="ZTF "+b[1])
        ax.set_xticks(range(2018, 2026))
        ax.set_ylabel(["Arrival time offset (seconds)", "36.77 minus 38.44 min semi-amplitude (mmag)"][j])
        ax.legend(loc="lower left" if j == 0 else "upper right", frameon=False)
    fig.text(.083, .06, "Relative to a fixed 55.18165-minute period.", color="#415569", fontsize=11)
    fig.text(.585, .06, "Below zero, the 38.44-minute cycle is stronger.", color="#415569", fontsize=11)
    buf = io.BytesIO()
    fig.savefig(buf, format="png")
    Image.open(buf).convert("RGB").save("trends.webp", quality=90)
    plt.close(fig)


if __name__ == "__main__":
    rows = seasons()
    with open("seasons.csv", "w", newline="", encoding="utf-8") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(["star", "filter", "year", "n", "mean_hjd_minus_2457000", "oc_s", "oc_err_s",
                    "rate_excluding_year_ppm_per_yr", "amp36_mmag", "err36", "amp38_mmag", "err38",
                    "amp40_mmag", "err40", "amp36_minus_amp38_mmag", "difference_err_mmag"])
        w.writerows(rows)
    plot(rows)

