"""check.py: recomputes the main numbers of the page from the small tables in this folder (numpy only, a few seconds)."""
import numpy as np
rng = np.random.default_rng(1)
AU, C_KMS = 1.495978707e8, 299792.458

def kepler(M, e):
    M = np.mod(M, 2*np.pi); E = M + e*np.sin(M)
    for _ in range(60): E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return E

def star_offset(t, P, e, w, T, inc, node):
    """Place of the bright star about the centre of mass (north, east), in units of its semi-major axis."""
    E = kepler(2*np.pi*(t - T)/P, e); w, inc, node = map(np.radians, (w, inc, node))
    r = 1 - e*np.cos(E); a = 2*np.arctan2(np.sqrt(1 + e)*np.sin(E/2), np.sqrt(1 - e)*np.cos(E/2)) + w
    return r*(np.cos(a)*np.cos(node) - np.sin(a)*np.sin(node)*np.cos(inc)), r*(np.cos(a)*np.sin(node) + np.sin(a)*np.cos(node)*np.cos(inc))

print('1. Speckle maps at 832 nm: strongest point beyond 7 pixels (the map is symmetric; the side comes from another test)')
g = np.arange(-20, 20.01, .5); X, Y = np.meshgrid(g, g); R = np.hypot(X, Y)
# pixels to sky (north, east) in mas: Zorro from three Gaia pairs, 'Alopeke from four
SKY = {'hr8077': np.array([[-9.815, .252], [-.252, -9.815]]), 'hr9107': -np.array([[-10.445, .28], [-.28, -10.445]])}
SIDE = {'hr8077': 287., 'hr9107': 128.}
for s in SKY:
    A = np.genfromtxt(f'map_{s}.csv', delimiter=',', skip_header=1)[:, 1:]
    best = np.where((R > 7) & (R < 19), A, -1); j = np.unravel_index(best.argmax(), A.shape); n, e = SKY[s] @ np.array([X[j], Y[j]]); pa = np.degrees(np.arctan2(e, n)) % 360
    if abs((pa - SIDE[s] + 180) % 360 - 180) > 90: pa = (pa + 180) % 360
    away = np.where((R > 7) & (R < 19) & (np.hypot(X - X[j], Y - Y[j]) > 2.5) & (np.hypot(X + X[j], Y + Y[j]) > 2.5), A, -1)
    print(f'   {s}: ratio {A[j]:.4f} ({-2.5*np.log10(A[j]):.2f} mag) at about {np.hypot(n, e):.0f} mas, position angle {pa:.0f} (half-pixel grid, about 5 mas); next strongest point {away.max():.4f}')

print('2. HR 8077: masses from the ground velocity orbit (Griffin 2011), the tilt and parallax of Gaia DR4 and the measured separation')
N = 20000; d = lambda m, s: rng.normal(m, s, N)
P, e, w, T, K, inc, node, plx = d(1976.6, .8), d(.389, .003), d(14.2, .6), d(2452976.8, 2.7), d(10.54, .05), d(64.55, .51), d(299.06, .14), d(25.757, .055)
n_, e_ = star_offset(2459478.531, P, e, w, T, inc, node); a1 = K*P*86400*np.sqrt(1 - e*e)/(2*np.pi*np.sin(np.radians(inc)))/AU
for sep in (121.4, 121.5):
    ar = d(sep, 1.0)/np.hypot(n_, e_)/plx; Mt = ar**3/(P/365.25)**2; M2 = Mt*a1/ar
    print(f'   separation {sep}: companion {np.median(M2):.2f} +- {M2.std():.2f}, bright star {np.median(Mt - M2):.2f} +- {(Mt - M2).std():.2f} Suns; expected position angle {np.median(np.degrees(np.arctan2(-e_, -n_)) % 360):.1f}')
for M1 in (1.20, 1.28, 1.38):
    M2 = np.ones(N)
    for _ in range(200): ar = ((M1 + M2)*(P/365.25)**2)**(1/3); M2 = a1/ar*(M1 + M2)
    s = ar*np.hypot(n_, e_)*plx; print(f'   bright star {M1:.2f} Suns -> companion {np.median(M2):.2f}, expected separation {np.median(s):.1f} +- {s.std():.1f} mas')

print('2b. HR 9107: masses from the ground velocity orbit, the size of the orbit on the sky in Gaia DR4 (our fit of the visits: 29.42 +- 0.25 mas, node 141 deg) and the measured separation')
# Gaia sees the middle of the light, so its orbit is a little smaller than the star's: the companion gives 2.25 +- 0.5 % of the G light (from its brightness at 832 nm)
a0, plx9, beta = d(29.42, .25), d(29.04, .07), d(.0225, .005); T9 = 2461021.767; lo, hi = [], []
def tilt(P, e, K, a1): return np.degrees(np.arcsin(K*P*86400*np.sqrt(1 - e*e)/(2*np.pi)/AU/a1))
for lab, (P_, e_0, w_, T_, K_) in {'Kiefer 2019': ((701.49, .55), (.7561, .0014), (-34.07, .15), (2456996.16, .20), (3.5329, .0064)), 'Fekel 2018': ((700.60, .12), (.7582, .0020), (-34.07, .3), (2457696.63, .3), (3.529, .017))}.items():
    P, e, w, T, K = d(*P_), d(*e_0), d(*w_), d(*T_), d(*K_)
    for sep, es in ((86.4, 1.3), (87.3, 1.5)):
        S = d(sep, es); inc = np.full(N, 8.2)
        for _ in range(40): n_, e_ = star_offset(T9, P, e, w, T, inc, 141.); ar = S/np.hypot(n_, e_)/plx9; a1 = a0/plx9 + beta*ar; inc = tilt(P, e, K, a1)
        Mt = ar**3/(P/365.25)**2; M2 = Mt*a1/ar; q_ = np.percentile(M2, [16, 50, 84]); lo.append(q_[0]); hi.append(q_[2])
        print(f'   {lab} orbit, separation {sep} +- {es}: companion {q_[1]:.2f} ({q_[0]:.2f} to {q_[2]:.2f}), bright star {np.median(Mt - M2):.2f} +- {(Mt - M2).std():.2f} Suns')
    for M1, eM in ((.99, .03), (1.03, .06)):
        m1 = d(M1, eM); M2 = np.ones(N)
        for _ in range(200): ar = ((m1 + M2)*(P/365.25)**2)**(1/3); a1 = a0/plx9 + beta*ar; M2 = a1/ar*(m1 + M2)
        n_, e_ = star_offset(T9, P, e, w, T, tilt(P, e, K, a1), 141.); s = ar*np.hypot(n_, e_)*plx9; lo.append(np.median(M2) - M2.std())
        print(f'   {lab} orbit, bright star held at {M1} +- {eM} Suns (from its spectrum): companion {np.median(M2):.2f} +- {M2.std():.2f}, expected separation {np.median(s):.1f} +- {s.std():.1f} mas')
print(f'   all together: {min(lo):.2f} to {max(hi):.2f} Suns')
print('   chance of an unrelated star this bright within 0.13 arcsec, with 20 stars brighter than G 10.5 per square degree: 1 in %.0f million' % (1e-6/(20*np.pi*(.13/3600)**2)))

print('2c. A lone white dwarf of 1.15 Suns: how much fainter than the bright star at 832 nm (black bodies, zero-temperature radius of Nauenberg 1972)')
x = (1.15/1.44)**(2/3); Rw = .0114*np.sqrt(1/x - x); B = lambda T: 1/np.expm1(14387.8/.832/T)
for s, Rs, Ts in (('HR 8077', 1.65, 6150), ('HR 9107', 1.95, 5650)): print(f'   {s}: ' + ', '.join(f'{-2.5*np.log10((Rw/Rs)**2*B(Tw)/B(Ts)):.1f} mag at {Tw} K' for Tw in (10000, 20000, 30000, 60000, 100000)))

print('3. HR 8077: eclipses in the TESS 2-minute data')
q = np.genfromtxt('eclipses.csv', delimiter=',', skip_header=1)
for sec in (55, 82):
    for k in (0, 1):
        m = (q[:, 0] == sec) & (q[:, 1] == k); cyc = np.unique(q[m, 2]); dep = [100*(1 - np.median(q[m & (q[:, 2] == c) & (np.abs(q[:, 3]) < .35), 4])) for c in cyc]
        print(f'   sector {sec}, dip {"AB"[k]}: {len(cyc)} dips, depth {np.mean(dep):.3f}% (single dips {min(dep):.3f} to {max(dep):.3f})')

print('4. HR 8077: do the eclipse times follow the 5.4-year orbit of the companion? (s = 1: yes; 0: unrelated pair; -0.86: around the bright star)')
t = np.genfromtxt('eclipse_times.csv', delimiter=',', skip_header=1); kind, cyc, tt, err = t[:, 1], t[:, 2], t[:, 3], t[:, 4]
def light_time(q_):
    P, e, w, T, K = 1976.6, .389, np.radians(14.2), 2452976.8, 10.54; E = kepler(2*np.pi*(tt + 2457000 - T)/P, e)
    nu = 2*np.arctan2(np.sqrt(1 + e)*np.sin(E/2), np.sqrt(1 - e)*np.cos(E/2)); a = K*P*86400*np.sqrt(1 - e*e)/(2*np.pi)
    return -q_*a*(1 - e*np.cos(E))*np.sin(nu + w)/C_KMS/86400
for q_ in (1.05, 1.16, 1.25):
    A = np.c_[np.ones(len(tt)), cyc, kind, light_time(q_)]; W = 1/err; c = np.linalg.lstsq(A*W[:, None], tt*W, rcond=None)[0]; cov = np.linalg.inv((A*W[:, None]).T @ (A*W[:, None])); r = tt - A @ c
    print(f'   star/companion mass ratio {q_:.2f}: s = {c[3]:.2f} +- {cov[3, 3]**.5:.2f}, inner period {c[1]:.5f} d, chi-square {((r*W)**2).sum():.1f} for {len(tt) - 4}, scatter {86400*r.std():.0f} s')
for s in (0, 1, -1.19/1.38):
    A = np.c_[np.ones(len(tt)), cyc, kind]; y = tt - s*light_time(1.16); c = np.linalg.lstsq(A*W[:, None], y*W, rcond=None)[0]; print(f'   s held at {s:+.2f}: chi-square {(((y - A @ c)*W)**2).sum():.1f}')

print('5. HR 8077: length of the full 2.092-day eclipse cycle inside each sector, from both sets of eclipse times (the second set was measured with separate code, check2_eclipses.py)')
v_ = lambda jd: np.gradient(light_time_at(1.16, jd), jd)
def light_time_at(q_, jd):
    P, e, w, T, K = 1976.6, .389, np.radians(14.2), 2452976.8, 10.54; E = kepler(2*np.pi*(jd - T)/P, e)
    nu = 2*np.arctan2(np.sqrt(1 + e)*np.sin(E/2), np.sqrt(1 - e)*np.cos(E/2)); a = K*P*86400*np.sqrt(1 - e*e)/(2*np.pi); return -q_*a*(1 - e*np.cos(E))*np.sin(nu + w)/C_KMS/86400
for name in ('eclipse_times.csv', 'eclipse_times_2.csv'):
    t2 = np.genfromtxt(name, delimiter=',', skip_header=1); R_ = []
    for sec in (55, 82):
        m = t2[:, 0] == sec; A = np.c_[np.ones(m.sum()), t2[m, 2] - t2[m, 2].mean(), t2[m, 1]]; y = t2[m, 3] - t2[m, 3].mean(); c = np.linalg.lstsq(A, y, rcond=None)[0]; r = y - A @ c
        jd = np.linspace(t2[m, 3].min(), t2[m, 3].max(), 200) + 2457000; R_.append((c[1], np.sqrt(np.linalg.inv(A.T @ A)[1, 1]*(r @ r)/(m.sum() - 3)), v_(jd).mean(), m.sum()))
    dP, eP = 86400*(R_[0][0] - R_[1][0]), 86400*np.hypot(R_[0][1], R_[1][1]); ex = 86400*2.0922*(R_[0][2] - R_[1][2])
    print(f'   {name}: {R_[0][0]:.6f} +- {R_[0][1]:.6f} d in 2022 ({R_[0][3]} dips), {R_[1][0]:.6f} +- {R_[1][1]:.6f} d in 2024 ({R_[1][3]} dips): longer in 2022 by {dP:.1f} +- {eP:.1f} s; expected if the pair is the companion {ex:.1f} s, if something circles the bright star {-.862*ex:.1f} s, unrelated 0')
    kind2, cyc2, tt2 = t2[:, 1], t2[:, 2], t2[:, 3]; A = np.c_[np.ones(len(tt2)), cyc2, kind2, light_time_at(1.16, tt2 + 2457000)]; c = np.linalg.lstsq(A, tt2, rcond=None)[0]; r = tt2 - A @ c; e_s = np.sqrt(np.linalg.inv(A.T @ A)[3, 3]*(r @ r)/(len(tt2) - 4)); print(f'      all dips together, equal weights: s = {c[3]:.2f} +- {e_s:.2f}')

print('6. HR 8077: would two stars of 0.58 Suns (0.57 solar radii each) give eclipses like these? Uniform discs, circular orbit, pair 2.75% of the light')
P_, M_, Rs = 2.0922, 1.16, .57; a_ = 215.03*(M_*(P_/365.25)**2)**(1/3); over = lambda x: np.where(x < 1, 2/np.pi*(np.arccos(np.clip(x, 0, 1)) - x*np.sqrt(np.clip(1 - x*x, 0, 1))), 0)
for dep in (.64, .82):
    f_ = dep/(100*.0275/2); xs = np.linspace(0, 1, 5001); x0 = xs[np.argmin(np.abs(over(xs) - f_))]; h_ = np.linspace(0, 2, 4001); d_ = np.hypot(x0*2*Rs, a_*np.sin(2*np.pi*h_/24/P_))/(2*Rs); lc = over(d_); fw = 2*h_[np.argmin(np.abs(lc - lc[0]/2))]; tot = 2*h_[np.argmax(d_ > 1)]
    print(f'   a dip {dep}% deep: tilt of the pair {np.degrees(np.arccos(x0*2*Rs/a_)):.1f} deg, half-depth width {fw:.2f} h (seen: 1.25 to 1.3 h), whole length {tot:.2f} h (seen: about 2.3 h)')
