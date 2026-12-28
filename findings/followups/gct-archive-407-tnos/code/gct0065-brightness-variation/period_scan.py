"""Reads lightcurve.csv, prints the statistics quoted in the text and saves the lower envelope of chi-squared. Needs numpy only.
The cut 'best + 9' is exploratory. It is not a confidence interval for such a sparse, multimodal search."""
import csv, os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__))
R = [r for r in csv.DictReader(open(os.path.join(H, 'lightcurve.csv'))) if r['used'] == '1']
get = lambda k: np.array([float(r[k]) for r in R])
t, m, e, r, d, a = (get(k) for k in ('mjd_light_time_corrected', 'mag', 'mag_err_formal', 'r_au', 'delta_au', 'phase_deg'))
FLOOR = 0.05  # mag, added in quadrature to every exposure
w = 1 / (e**2 + FLOOR**2)
F = np.arange(24 / 48, 24 / 2.5, 2e-5)
for slope in ([0.05, 0.15, 0.25] if len(sys.argv) < 2 else [float(sys.argv[1])]):
    y = m - 5 * np.log10(r * d) - slope * a
    chi0 = (w * (y - (w * y).sum() / w.sum())**2).sum(); chi = []; amp = []
    for f in np.array_split(F, 200):
        ph = 2 * np.pi * f[:, None] * (t - t.mean())
        A = np.stack([np.ones_like(ph), np.cos(ph), np.sin(ph)], -1)
        N = np.einsum('fti,ftj,t->fij', A, A, w); b = np.einsum('fti,t,t->fi', A, y, w)
        s = np.linalg.solve(N, b[..., None])[..., 0]
        chi.append((w * (y - np.einsum('fti,fi->ft', A, s))**2).sum(1)); amp.append(2 * np.hypot(s[:, 1], s[:, 2]))
    chi, amp = np.concatenate(chi), np.concatenate(amp); ok = chi < chi.min() + 9; g = np.flatnonzero(ok); good = e < 0.06
    print(f'slope {slope}: n {len(y)}, constant chi2 {chi0:.1f}/{len(y)-1}, range of points with small errors {np.ptp(y[good]):.2f} mag, '
          f'best chi2 {chi.min():.1f}/{len(y)-4} at {24/F[chi.argmin()]:.3f} h, groups below best+9: {1+(np.diff(g)>1).sum()}, '
          f'periods {24/F[g].max():.2f} to {24/F[g].min():.2f} h (searched 2.5 to 48), fitted amplitude {amp[ok].min():.2f} to {amp[ok].max():.2f}', flush=True)
    if slope == 0.15:
        P = 24 / F; edge = np.geomspace(2.5, 48, 1601); q = np.digitize(P, edge); c = np.full(1600, np.nan)
        for j in range(1, 1601):
            k = q == j
            if k.any(): c[j-1] = chi[k].min()
        np.savetxt(os.path.join(H, 'chi2_envelope.csv'), np.c_[np.sqrt(edge[1:] * edge[:-1]), c], delimiter=',', fmt='%.4f', header='period_h,lowest_chi2', comments='')
