"""Works out the numbers quoted on the page from the tables in this folder.   uv run --with numpy,pandas python check_numbers.py"""
import csv, os
import numpy as np, pandas as pd
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def earth(year):
    "place of the Earth (au, equatorial axes) from the mean elements of its orbit; good to 0.02 au, far more than needed here"
    n = (year - 2000) * 365.25; g = np.radians(357.529 + .98560028 * n); q = 280.459 + .98564736 * n
    lam = np.radians(q + 1.915 * np.sin(g) + .020 * np.sin(2 * g)); R = 1.00014 - .01671 * np.cos(g); eps = np.radians(23.439)
    return -R * np.array([np.cos(lam), np.sin(lam) * np.cos(eps), np.sin(lam) * np.sin(eps)])

CA = (850.035, 854.444, 866.452)   # wavelengths of the three calcium lines, nm (vacuum)
def smooth_level(w, f):
    k = np.ones(len(w), bool)
    for _ in range(6): p = np.polyfit(w[k] - 858, f[k], 2); r = f / np.polyval(p, w - 858); s = 1.4826 * np.median(abs(r[k] - np.median(r[k]))); k = (r > 1 - 1.5 * s) & (r < 1 + 3 * s)
    return np.polyval(p, w - 858)
def calcium(w, f, e):
    l = smooth_level(w, f); r, e = f / l, e / l
    d = [np.mean([1 - np.average(r[k], weights=1 / e[k]**2) for k in (abs(w - x * (1 + v / 299792.458)) < .15 for x in CA)]) for v in range(-600, 601, 5)]
    return max(d)

if __name__ == '__main__':
    print('1. THE STAR (Gaia)')
    G = pd.read_csv('gaia_rows.csv', dtype={'source_id': str}).set_index('release')
    for r in ('DR4', 'DR3'):
        g = G.loc[r]; pm = np.hypot(g.pmra, g.pmdec); s = np.hypot(g.pmra / g.pmra_error, g.pmdec / g.pmdec_error)
        print(f'   {r}: parallax {g.parallax:.3f} +- {g.parallax_error:.3f} mas ({g.parallax / g.parallax_error:.1f} sigma), 1/parallax {1 / g.parallax:.2f} kpc, motion {pm:.2f} mas/yr ({s:.0f} sigma), RUWE {g.ruwe:.2f}, G {g.phot_g_mean_mag:.2f}, BP-RP {g.bp_rp:.2f}')
    g = G.loc['DR4']; print(f'   with the bias Gaia suggests removed: parallax {g.parallax - g.tentative_parallax_bias:.3f} mas, {1 / (g.parallax - g.tentative_parallax_bias):.2f} kpc')

    print('2. THE RADIO POSITION (VLBA, RFC 2026d)')
    f = [l for l in open('rfc_line.txt') if l.startswith('RFC')][0][24:].split()
    ra, de = 15 * (int(f[0]) + int(f[1]) / 60 + float(f[2]) / 3600), int(f[3]) + int(f[4]) / 60 + float(f[5]) / 3600
    c = np.cos(np.radians(de)); ex, ey, cor, ep = float(f[6]) * c, float(f[7]), float(f[8]), float(f[-1])
    print(f'   epoch {ep}, {f[9]} observations, {f[10]} scan, {f[11]} session; error {ex:.1f} mas east, {ey:.1f} mas north, together {np.hypot(ex, ey):.1f} mas')
    for r in ('DR4', 'DR3'):
        g = G.loc[r]; E = earth(ep); a, d = np.radians(g.ra), np.radians(g.dec)
        pe = E[0] * np.sin(a) - E[1] * np.cos(a); pn = (E[0] * np.cos(a) + E[1] * np.sin(a)) * np.sin(d) - E[2] * np.cos(d)
        x = (g.ra - ra) * 3.6e6 * c + g.pmra * (ep - g.ref_epoch) + g.parallax * pe; y = (g.dec - de) * 3.6e6 + g.pmdec * (ep - g.ref_epoch) + g.parallax * pn
        v = np.array([x, y]); chi = v @ np.linalg.solve(np.array([[ex**2, cor * ex * ey], [cor * ex * ey, ey**2]]), v)
        print(f'   star ({r}) minus radio source: {x:+.1f} mas east, {y:+.1f} north = {np.hypot(x, y):.1f} mas; chi2 {chi:.1f} for 2, chance to be this far or farther if they are the same {np.exp(-chi / 2):.2f}')
    S = pd.read_csv('shifted_positions.csv'); t = S.iloc[-1]; n = t.shifted_positions_tested
    print(f'   control: {n:.0f} shifted radio positions have {S.gaia_sources_within_radius[0]} Gaia sources within 20 mas; from the {t.gaia_sources_within_radius:.0f} within 3 arcsec, the whole catalogue of {n / 4:.0f} should have {t.gaia_sources_within_radius / 9 * .01**2 / 4:.3f} chance matches within 10 mas')

    print('3. RADIO BRIGHTNESS at 3 GHz (VLASS)')
    V = pd.read_csv('vlass_fluxes.csv').pivot(index='source', columns='epoch', values='flux_mJy'); s = V.loc['star']
    print('   star', *(f'{x:.1f}' for x in s), f'mJy; second / first {s[2.1] / s[1.1]:.2f}, third / second {s[3.1] / s[2.1]:.2f}, third / first {s[3.1] / s[1.1]:.2f}')
    C = V.drop('star'); B = C[C.min(axis=1) > 4]
    for t, q in (('all', C), ('above 4 mJy', B)):
        r = q.max(axis=1) / q.min(axis=1); print(f'   {len(q)} comparison sources, {t}: largest / smallest of the three values is at most {r.max():.2f}')
    print(f'   the same for the star: {s.max() / s.min():.2f}')

    print('4. X-RAY SOURCE (Swift, LSXPS)')
    X = pd.read_csv('xray_sources.csv'); dx = (X.ra_deg - g.ra) * c; dy = X.dec_deg - g.dec; r = np.hypot(dx, dy) * 3600; i = r.idxmin(); x = X.loc[i]
    print(f'   {x["name"]}: {r[i]:.1f} arcsec from the star, 90% error {x.error90_arcsec}; share of counts above 2 keV {x["counts_per_s_2_10keV"] / x["counts_per_s_0.3_10keV"]:.2f}')
    rng = np.random.default_rng(1); N = 1000000; q = .2 * np.sqrt(rng.random(N)); p = rng.random(N) * 2 * np.pi; near = np.full(N, 9.)
    for a, b in zip(dx, dy): near = np.minimum(near, np.hypot(q * np.cos(p) - a, q * np.sin(p) - b))
    print(f'   random spots within 12 arcmin of the star that have an X-ray source within {r[i]:.1f} arcsec: {(near * 3600 < r[i]).sum()} of {N}')

    print('5. GAMMA-RAY SOURCE (Fermi)')
    for r in csv.DictReader(open('fermi_rows.csv')):
        A, D, a, b, q = (float(r[k]) for k in ('RAJ2000', 'DEJ2000', 'Conf_95_SemiMajor', 'Conf_95_SemiMinor', 'Conf_95_PosAng'))
        dx, dy = (g.ra - A) * np.cos(np.radians(D)), g.dec - D; th = np.arctan2(dx, dy) - np.radians(q); edge = 1 / np.hypot(np.cos(th) / a, np.sin(th) / b); k = np.hypot(dx, dy) / edge
        print(f'   {r["list"]}, {r["Source_Name"]}: star {np.hypot(dx, dy) * 60:.1f} arcmin from the centre, {k:.2f} times the 95% ellipse; a true counterpart lies that far out in {100 * .05**(k * k):.1f}% of cases; counterpart named: {r["ASSOC1"] or "none"}')
    print('6. SPECTRUM (Gaia, 846 to 870 nm): mean depth of the three calcium lines, best value for any speed up to 600 km/s')
    Q = pd.read_csv('gaia_spectra.csv')
    for o, d in Q.groupby('object', sort=False): print(f'   {o}: {calcium(d.wavelength_nm.values, d.relative_flux.values, d.relative_flux_error.values):.2f}')

    print('7. PATH ON THE SKY (Gaia visits)')
    T = pd.read_csv('gaia_visits.csv'); t = T.year_tcb.values - 2017.5; s, c = np.sin(np.radians(T.scan_angle_deg.values)), np.cos(np.radians(T.scan_angle_deg.values)); y, e = T.position_mas.values, T.error_mas.values
    M = np.c_[s, c, T.parallax_factor.values, s * t, c * t]; A = np.c_[M, s * t * t / 2, c * t * t / 2]; J = np.c_[A, s * t**3 / 6, c * t**3 / 6]
    def fit(M, k, sg): p = np.linalg.lstsq(M[k] / sg[k, None], y[k] / sg[k], rcond=None)[0]; return p, (((y - M @ p)[k] / sg[k])**2).sum()
    k = np.ones(len(t), bool)
    for _ in range(4):                                       # extra noise so that the most flexible path fits
        lo, hi = 0, 8
        for _ in range(45): q = (lo + hi) / 2; x = fit(J, k, np.hypot(e, q))[1]; lo, hi = (q, hi) if x > k.sum() - 9 else (lo, q)
        sg = np.hypot(e, q); k = abs(y - J @ fit(J, k, sg)[0]) < 4.5 * sg
    p0, c0 = fit(M, k, sg); p1, c1 = fit(A, k, sg); n = k.sum(); cov = np.linalg.inv((A[k] / sg[k, None]).T @ (A[k] / sg[k, None]))[5:, 5:] * c1 / (n - 7); a = p1[5:]
    P = pd.read_csv('path_comparison.csv'); w = P.sort_values('F_acceleration', ascending=False)
    print(f'   {n} visits; steady acceleration {np.hypot(*a):.2f} mas/yr2 ({np.sqrt(a @ np.linalg.solve(cov, a)):.1f} sigma), F = {(c0 - c1) / 2 / (c1 / (n - 7)):.1f}; parallax {p0[2]:.2f} mas with a straight path, {p1[2]:.2f} with the acceleration')
    print(f'   {len(P)} comparison stars: largest F {", ".join(f"{x:.1f}" for x in w.F_acceleration[:4])}, median {P.F_acceleration.median():.1f}')
    print('8. BRIGHTNESS')
    J_, H_, K_ = 9.340, 7.726, 6.876; print(f'   2MASS K {K_}: absolute K {K_ - 5 * np.log10(100 / .706):.1f} at 1.42 kpc before any correction for dust; J-K {J_ - K_:.2f}; reddening-free colours (J-H) - x (H-K) = ' + ', '.join(f'{J_ - H_ - x * (H_ - K_):.2f} (x = {x})' for x in (1.7, 1.93, 2.0)))
