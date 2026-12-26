"""Compare the binned SPHEREx spectra of the seven targets with known dwarfs measured the same way.
Input: binned_spectra.csv (same folder). Type numbers: M9 = 9, L0 = 10, L5 = 15, T0 = 20.
Prints, for each target, the five best templates, the best template of type M9.5 or earlier (no dust),
and the best match, and best M dwarf, with dust up to the total Galactic A_V on that sightline
(Schlafly and Finkbeiner 2011, IRSA dust service)."""
from pathlib import Path
import numpy as np, pandas as pd

d = pd.read_csv(Path(__file__).with_name("binned_spectra.csv"))
A_LAMBDA = lambda um: 0.282 * (um / 1.25) ** -1.7      # A_lambda / A_V, near-infrared power law
AV_TOTAL = {'WISEA J025857.34+595931.5': 2.4,
            'WISEA J014848.22-840339.6': 0.31,
            'WISEA J045534.38-172517.7': 0.24,
            'WISEA J045337.58+140538.4': 0.93,
            'WISEA J035209.33+563858.5': 2.37,
            'WISEA J133251.23-495347.2': 0.42,
            'WISEA J061645.26+332742.4': 1.2}
FLOOR = 0.05                                           # template flux uncertainty floor

def spectra(role):
    return {n: g.sort_values("wavelength_um") for n, g in d[d.role == role].groupby("name", sort=False)}

def compare(target, templates, av=(0,)):
    out = []
    lam, f, e = (target[c].to_numpy() for c in ("wavelength_um", "flux_uJy", "flux_err_uJy"))
    for name, t in templates.items():
        t0, te0 = t.flux_uJy.to_numpy(), t.flux_err_uJy.to_numpy()
        for a in av:
            m = t0 * 10 ** (-0.4 * a * A_LAMBDA(lam))
            me = np.hypot(te0 * m / t0, FLOOR * abs(m))
            ok = np.isfinite(f) & np.isfinite(m)
            s = np.nanmedian(f[ok] / m[ok])
            for _ in range(5):
                v = e[ok] ** 2 + (s * me[ok]) ** 2
                s = (f[ok] * m[ok] / v).sum() / (m[ok] ** 2 / v).sum()
            chi2 = ((f[ok] - s * m[ok]) ** 2 / v).sum() / (ok.sum() - 1)
            out.append((t.spt_num_M0is0_L0is10.iloc[0], name, a, round(chi2, 2), int(ok.sum())))
    return pd.DataFrame(out, columns=["type", "template", "A_V", "reduced_chi2", "bins"]).sort_values("reduced_chi2")

T = spectra("template")
print(len(T), "templates, types", sorted({float(t.spt_num_M0is0_L0is10.iloc[0]) for t in T.values()}))
for name, t in spectra("target").items():
    r = compare(t, T)
    print("\n" + name)
    print(r.head(5).to_string(index=False))
    print("best M9.5 or earlier:", r[r.type < 9.8].head(1).values.tolist())
    a = np.r_[np.arange(0, AV_TOTAL[name], 0.25), AV_TOTAL[name]]
    rd = compare(t, T, a)
    print(f"dust up to A_V {AV_TOTAL[name]:.2f}: best", rd.head(1).values.tolist(), "| best M", rd[rd.type < 9.8].head(1).values.tolist())
