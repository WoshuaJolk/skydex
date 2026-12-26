"""Refit the three targets that lie within 3.5 arcsec of a static Gaia star, using the total light (target_total_light rows of
binned_spectra.csv): known-dwarf template (with dust up to the Galactic total) plus the star, whose shape is a blackbody fitted
to its Pan-STARRS magnitudes and whose level may vary between 0.6 and 1.5 of that prediction."""
import numpy as np, pandas as pd
from pathlib import Path
from scipy.optimize import curve_fit

d = pd.read_csv(Path(__file__).with_name("binned_spectra.csv"))
A_LAMBDA = lambda um: 0.282 * (um / 1.25) ** -1.7
STAR = {"J0352": ([.617, .752, .866, .962], [18.58, 18.03, 17.72, 17.44], 2.37),   # band centres (um), PS1 stack mags, total A_V
        "J0258": ([.481, .617, .752], [21.65, 20.58, 19.87], 2.40),
        "J0453": ([.617, .752, .866, .962], [17.99, 17.62, 17.37, 17.40], 0.93)}

def blackbody(um, T, a):
    um = np.asarray(um, float)
    return a * um ** -3 / (np.exp(14387.77 / (um * T)) - 1)

templates = {n: g.sort_values("wavelength_um") for n, g in d[d.role == "template"].groupby("name", sort=False)}
for name, g in d[d.role == "target_total_light"].groupby("name", sort=False):
    um, mag, av_max = next(v for k, v in STAR.items() if k in name)
    g = g.sort_values("wavelength_um"); lam, f, e = (g[c].to_numpy() for c in ("wavelength_um", "flux_uJy", "flux_err_uJy"))
    p, _ = curve_fit(blackbody, um, 3631e6 * 10 ** (-0.4 * np.array(mag)), p0=(3500, 1e5), maxfev=20000)
    star, out = blackbody(lam, *p), []
    for tn, t in templates.items():
        for av in np.r_[np.arange(0, av_max, 0.25), av_max]:
            m = t.flux_uJy.to_numpy() * 10 ** (-0.4 * av * A_LAMBDA(lam)); me = np.hypot(t.flux_err_uJy / t.flux_uJy * m, 0.05 * abs(m)).to_numpy()
            ok = np.isfinite(f) & np.isfinite(m); s, c = np.nanmedian(f[ok] / m[ok]), 1.0
            for _ in range(8):
                v = e[ok] ** 2 + (s * me[ok]) ** 2 + (0.1 * c * star[ok]) ** 2
                c = np.clip(((f[ok] - s * m[ok]) * star[ok] / v).sum() / (star[ok] ** 2 / v).sum(), 0.6, 1.5)
                s = max(((f[ok] - c * star[ok]) * m[ok] / v).sum() / (m[ok] ** 2 / v).sum(), 1e-9)
            out.append((t.spt_num_M0is0_L0is10.iloc[0], tn, av, round((((f - s * m - c * star)[ok]) ** 2 / v).sum() / (ok.sum() - 2), 2), round(float(c), 2)))
    r = pd.DataFrame(out, columns=["type", "template", "A_V", "reduced_chi2", "star_level"]).sort_values("reduced_chi2").drop_duplicates("template")
    print("\n" + name); print(r.head(4).to_string(index=False)); print("best M:", r[r.type < 9.8].head(1).values.tolist())
