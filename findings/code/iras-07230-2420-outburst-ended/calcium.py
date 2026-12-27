"""calcium.py EPOCHS.csv SPECTRA_FOLDER OUT.csv : excess light in the three calcium lines (849.8, 854.2, 866.2 nm in air) in Gaia DR4 per-visit spectra, stacked by year.
Excess = mean light within 0.4 nm of the line / mean light 1.2 to 3 nm away, minus 1. The same measure at places without a line shows the noise. Needs the spectra from the Gaia archive (not attached)."""
import glob, sys, numpy as np, pandas as pd
P = pd.read_csv(sys.argv[1]).set_index('transit_id'); C = np.array([850.035, 854.444, 866.452]); S = []
for f in glob.glob(sys.argv[2] + '/*.csv'):
    d = pd.read_csv(f); t = int(d.transit_id[0]); S.append((2010 + P.g_obs_time[t] / 365.25, P.g_mag[t], d.wavelength.values.astype(float), d.flux.astype(float).values, d.flux_error.astype(float).values))
w = S[0][2]
def stack(L):
    F = np.array([s[3] for s in L]); W = 1 / np.array([s[4] for s in L])**2; b = ~np.isfinite(F) | ~np.isfinite(W); F[b] = 0; W[b] = 0; return (F * W).sum(0) / np.where(W.sum(0) > 0, W.sum(0), np.nan)
def excess(y, c, h=.4):
    k = abs(w - c) < h; s = (abs(w - c) > 1.2) & (abs(w - c) < 3) & (np.min([abs(w - q) for q in C], axis=0) > 1.2); return np.nanmean(y[k]) / np.nanmean(y[s]) - 1 if np.isfinite(y[k]).any() else np.nan
R = []
for a in range(2014, 2021):
    L = [s for s in S if a <= s[0] < a + 1]; y = stack(L); b = np.array([excess(y, c) for c in np.arange(847.6, 868, .4) if min(abs(c - C)) > 1.7]); b = b[np.isfinite(b)]
    R.append([a, len(L), round(float(np.median([s[1] for s in L])), 2)] + [round(float(excess(y, c + .05)), 1) for c in C] + [round(float(b.std()), 2), round(float(b.max()), 2)])
pd.DataFrame(R, columns=['year', 'spectra', 'median_G', 'excess_849.8', 'excess_854.2', 'excess_866.2', 'noise_scatter', 'noise_max']).to_csv(sys.argv[3], index=False)
