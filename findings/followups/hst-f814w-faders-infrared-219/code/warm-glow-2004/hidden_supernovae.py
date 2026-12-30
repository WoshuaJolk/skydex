"""python3 hidden_supernovae.py FOLDER   (numpy; about a minute)
Which supernovae, hidden behind dust in Messier 74, look like Hubble's four values of November and December 2003?
And were they brighter or fainter in August 2003? Writes hidden_supernovae.csv.
FOLDER holds the supernova models of Vincenzi and others 2019 (MNRAS 489, 5802), files V19_*.SED: day, wavelength, light."""
import csv, glob, os, sys
import numpy as np

HUBBLE = np.array([1.32, 4.58, 14.77, 2.25])            # microjansky: B, V, I on 20 November, V on 29 December 2003
ERROR = np.array([.04, .14, .44, .07])                  # of the measurement. 10 in 100 of the model's light are added
BANDS = {"B": (3900, 4750), "V": (4900, 6050), "I": (7050, 9550)}      # angstrom
DUST = {"B": 1.33, "V": 1.02, "I": .60}                 # magnitudes lost for one magnitude A_V
MILKY_WAY, MODULUS = .19, 29.96                         # A_V of our own galaxy's dust; 9.8 megaparsecs
STRIPPED = set("SN1994I SN1998bw SN1999dn SN2002ap SN2004aw SN2004gq SN2004gt SN2004gv SN2004fe SN2005bf SN2005hg SN2006T SN2006aj SN2006ep SN2007Y SN2007gr SN2007ru SN2007uy SN2008D SN2009bb SN2009jf SN2009iz SN2011bm SN2012ap SN2012au SN2013ge iPTF13bvn".split())
rows, used = [], 0
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*.SED"))):
    name = os.path.basename(f).replace("V19_", "").split("_")[0].replace(".SED", "")
    a = np.loadtxt(f); day, wave = np.unique(a[:, 0]), np.unique(a[:, 1])
    if len(a) != len(day) * len(wave): print("left out, odd table:", name); continue
    F = np.clip(a[:, 2].reshape(len(day), len(wave)), 0, None); L = {}; used += 1
    for b, (l0, l1) in BANDS.items():
        g = (wave >= l0) & (wave <= l1)
        L[b] = np.trapezoid(F[:, g] * wave[g], wave[g], axis=1) / np.trapezoid(wave[g], wave[g]) * ((l0 + l1) / 2) ** 2

    def light(b, t):                                    # nothing before the model begins, the slow fall of cobalt after it ends
        if t < day[0]: return 0.
        return np.interp(t, day, L[b]) if t <= day[-1] else L[b][-1] * 10 ** (-.4 * .0098 * (t - day[-1]))

    best = day[L["V"].argmax()]; brightest, faintest = (-19., -15.) if name in STRIPPED else (-18.8, -13.5)
    for t in np.arange(day[0] + 3, day[-1] - 39, 2):
        for av in np.arange(0, 15.01, .25):
            dim = {b: 10 ** (-.4 * DUST[b] * (av + MILKY_WAY)) for b in DUST}
            y = np.array([light("B", t) * dim["B"], light("V", t) * dim["V"], light("I", t) * dim["I"], light("V", t + 39) * dim["V"]])
            if y.min() <= 0: continue
            e = np.hypot(ERROR, .1 * HUBBLE); s = (HUBBLE * y / e ** 2).sum() / (y * y / e ** 2).sum(); chi = (((HUBBLE - s * y) / e) ** 2).sum()
            if chi > 13.3: continue                     # 99 in 100 of good models stay
            peak = -2.5 * np.log10(s * L["V"].max() / 3636e6) - MODULUS
            if not brightest <= peak <= faintest: continue
            august = np.mean([light("I", t - 103), light("I", t - 97)]) * dim["I"] * s
            rows.append((name, "stripped" if name in STRIPPED else "with hydrogen", "%.0f" % (t - best), "%.2f" % av, "%.1f" % peak, "%.1f" % chi, "%.2f" % august))
with open("hidden_supernovae.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow(["supernova", "kind", "days_after_its_best_on_20_november_2003", "dust_A_V", "absolute_V_at_its_best", "chi_square", "light_0.8_micrometers_august_2003"]); w.writerows(rows)
print(used, "supernova models read;", len(rows), "ways to fit Hubble's values, with", len({r[0] for r in rows}), "supernovae; brighter in August than 14.77 microjansky:", sum(float(r[6]) > 14.77 for r in rows))
