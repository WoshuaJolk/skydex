"""Did ATLAS see an outburst of this source while ZTF was not looking? Reads atlas_nights.csv, prints the numbers in the Limits of the page.
atlas_nights.csv: ATLAS forced photometry on the difference images at RA 50.527596, Dec -15.410719 (fallingstar-data.com, asked 26 December 2026),
exposures with err = 0, error below 100 microjansky and chi/N below 5, joined to one weighted mean per filter and night. Error widened where the exposures of a night disagree.
Run: uv run --with numpy,pandas python atlas_check.py"""
import numpy as np, pandas as pd
D = pd.read_csv('atlas_nights.csv')
mag = lambda f: 23.9 - 2.5*np.log10(f)                      # microjansky to AB magnitude
GAP = (59540, 59805)                                        # 22 November 2021 to 14 August 2022, ZTF has almost no data
for f, q in D.groupby('filter'):
    x = q.flux - q.flux.median(); z = x/q.error
    print(f"{f}: {len(q)} nights, MJD {q.mjd.min()} to {q.mjd.max()}; median error {q.error.median():.1f}, night-to-night scatter {1.4826*x.abs().median():.1f} microjansky; above +4 sigma: {(z > 4).sum()}, highest {z.max():.1f}")
    g = q[q.mjd.between(*GAP)]; lim = mag(5*g.error)
    print(f"   in the ZTF gap: {len(g)} nights, highest {z[g.index].max():.1f} sigma; 5 sigma limit of a night: median {lim.median():.1f}, nine in ten nights deeper than {lim.quantile(.1):.1f}; absolute (32 Mpc, distance modulus 32.5) {lim.median()-32.5:.1f}")
n = np.sort(D[D.mjd.between(*GAP)].mjd.unique()); n = np.r_[GAP[0], n, GAP[1]]
print('   nights with either filter:', len(n)-2, '; pauses longer than 20 days (MJD):', [(int(a), int(b)) for a, b in zip(n[:-1], n[1:]) if b-a > 20])
