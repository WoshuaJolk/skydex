"""Re-derives the numbers of the entry from the attached tables, in six parts of about a minute or less each:
uv run --with numpy,scipy python check_orbit.py places     (or: others, keck, gaia, orbit, star; without a word: all six; precess: a precessing 3.46-day orbit)

Model: the moon on a circle (km) around Huya, seen from the Earth (or Gaia) at the time the light left. Table geometry (east, north and scan
directions, mas per km, light time) is already worked out. Gaia: 6 numbers for Huya's own orbit round the Sun are always fitted with the rest."""
import csv, sys, numpy as np
from scipy.optimize import least_squares
R = list(csv.DictReader(open('moon_places.csv'))); f = lambda k: np.array([float(r[k]) for r in R])
day = [r['date'] for r in R]; t = f('t_tdb'); k = f('mas_per_km'); E, sE, N, sN = f('east_mas'), f('east_err'), f('north_mas'), f('north_err')
e = np.stack([f('ex'), f('ey'), f('ez')], 1); n = np.stack([f('nx'), f('ny'), f('nz')], 1)
G = np.genfromtxt('gaia_huya.csv', delimiter=',', names=True); al = np.stack([G['scan_x'], G['scan_y'], G['scan_z']], 1); J = np.stack([G[f'p{i}'] for i in range(1, 7)], 1); T0 = 2457400.
REQ4 = (206.5/218.05)**4                    # Rommel et al. 2025, equations C1 to C7: size of Huya's outline, long half-axis 218.05 km, moon 165 to 243 km across
ADD = 1.5                                   # mas of extra noise per Gaia pass, so that chi2 per degree of freedom is about 1 at the best period
def weigh(add):                             # Gaia errors with this much extra noise; Huya's own orbit taken out of the residuals
    global s, Q, yg
    s = np.hypot(G['al_error_mas'], add); Q = np.linalg.qr(J / s[:, None])[0]; yg = proj(G['al_residual_mas'] / s)
proj = lambda x: x - Q @ (Q.T @ x); weigh(ADD)

def axes(ra, de):
    a, d = np.radians(ra), np.radians(de); w = np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]); x = np.array([-np.sin(a), np.cos(a), 0]); return w, x, np.cross(w, x)
def moon(p, tt):                            # p = a (km), P (d), pole RA, pole Dec, angle at T0
    _, x, y = axes(p[2], p[3]); q = np.radians(p[4]) + 2*np.pi*(tt - T0)/p[1]; return p[0]*(np.cos(q)[:, None]*x + np.sin(q)[:, None]*y)
def oval(p, tt):                            # as moon, with e cos w and e sin w as sixth and seventh number
    _, x, y = axes(p[2], p[3]); ec = min(np.hypot(p[5], p[6]), .6); w = np.arctan2(p[6], p[5]); m = np.radians(p[4]) + 2*np.pi*(tt - T0)/p[1] - w; ea = m + ec*np.sin(m)
    for _ in range(15): ea = ea - (ea - ec*np.sin(ea) - m)/(1 - ec*np.cos(ea))
    nu = np.arctan2(np.sqrt(1 - ec**2)*np.sin(ea), np.cos(ea) - ec) + w; r = p[0]*(1 - ec*np.cos(ea)); return (r*np.cos(nu))[:, None]*x + (r*np.sin(nu))[:, None]*y
def sky(p, orbit=moon): v = orbit(p, t); return (v*e).sum(1)*k, (v*n).sum(1)*k
def res(p, use, orbit=moon): a, b = sky(p, orbit); return np.r_[(a - E)/sE, (b - N)/sN][np.r_[use, use + len(t)]]
def mass(p): return 4*np.pi**2*p[0]**3/(p[1]*86400)**2/6.6743e-20
i = np.arange(400) + .5; DE = np.degrees(np.arcsin(1 - 2*i/400)); RA = np.degrees(np.pi*(1 + 5**.5)*i) % 360; X = np.array([axes(a, d)[1:] for a, d in zip(RA, DE)])
def scan(use, keep=12):                     # every period from 2.6 to 5.5 d, 400 orbit planes, then a proper fit of the best ones
    F = np.arange(1/5.5, 1/2.6, 1.5e-5); W = np.r_[1/sE[use], 1/sN[use]]; y = np.r_[E[use], N[use]]*W; B = np.vstack([e[use]*k[use, None], n[use]*k[use, None]])*W[:, None]
    A1, A2 = X[:, 0] @ B.T, X[:, 1] @ B.T; tt = np.r_[t[use], t[use]] - T0; o = np.empty(len(F)); w = np.empty(len(F), int)
    for m, fr in enumerate(F):
        c, d = np.cos(2*np.pi*fr*tt), np.sin(2*np.pi*fr*tt); U, V = c*A1 + d*A2, -d*A1 + c*A2; uu, vv, uv, uy, vy = (U*U).sum(1), (V*V).sum(1), (U*V).sum(1), U @ y, V @ y
        z = y @ y - (vv*uy**2 - 2*uv*uy*vy + uu*vy**2)/(uu*vv - uv**2 + 1e-9*uu*vv); w[m] = z.argmin(); o[m] = z[w[m]]
    out = []
    for _ in range(keep):
        m = o.argmin(); o[np.abs(F - F[m]) < 4e-5] = 1e9; b = fit(use, 1/F[m], RA[w[m]], DE[w[m]])
        if all(abs(1/b[1][1] - 1/q[1][1]) > 2e-5 for q in out): out.append(b)
    return sorted(out, key=lambda q: q[0])
def fit(use, P, ra, de):
    q = min((least_squares(res, [1850, P, ra, de, L], args=(use,), x_scale=[50, 1e-4, 3, 3, 5], bounds=([300, P - .01, -400, -90, -4000], [9000, P + .01, 800, 90, 4000])) for L in range(0, 360, 60)), key=lambda q: q.cost); return 2*q.cost, q.x, q
def gaia(p, orbit=moon):                    # one free number: how far Huya's light centre moves towards the moon, as a share of the separation
    x = proj((orbit(p, G['t_tdb'])*al).sum(1)*G['mas_per_km']/s); b = (x @ yg)/(x @ x); return yg @ yg, ((yg - b*x)**2).sum(), b, (x @ x)**-.5
def bases(F):                               # Gaia alone: any ellipse in the plane of the sky (4 numbers) at each period
    o = []; east = np.array([.906, -.423, 0]); up = np.cross(np.array([-.420, -.901, -.113]), east); ae, an = al @ east, al @ up
    for fr in F:
        q = 2*np.pi*fr*(G['t_tdb'] - T0); M = np.stack([ae*np.cos(q), ae*np.sin(q), an*np.cos(q), an*np.sin(q)], 1)*(G['mas_per_km']/s)[:, None]; o.append(np.linalg.qr(M - Q @ (Q.T @ M))[0])
    return np.array(o)
def gain(U, y): return (np.einsum('fdk,d->fk', U, y)**2).sum(1)
def show(tag, L, m=3):
    print(tag); [print(f'   {p[1]:.5f} d  chi2 {c:6.1f}  a {p[0]:.0f} km  pole {p[2] % 360:.0f} {p[3]:+.0f}  mass {mass(p)/1e18:.1f}e18 kg') for c, p, _ in L[:m]]

if __name__ == '__main__':
    pub = np.arange(8); seven = np.delete(pub, 3); ten = np.r_[seven, 8, 9, 10]; do = lambda w: len(sys.argv) < 2 or w in sys.argv; rng = np.random.default_rng(1)
    new, old = fit(seven, 3.76639, 29, 29)[1], fit(pub, 3.46188, 21, 36)[1]          # the two orbits that the scan in 'places' finds
    if do('places'):
        show('8 published places, circular orbit (11 degrees of freedom)', scan(pub), 2); show('without 2021-03-28 (9 degrees of freedom)', scan(seven), 4)
        print('the same seven, oval orbit (7 degrees of freedom)')
        for P0, ra, de in ((3.76639, 29, 29), (4.12962, 35, 26), (3.46188, 22, 36)):
            q = min((least_squares(lambda p: res(p, seven, oval), [1850, P0, ra, de, L, h, k_], x_scale=[50, 1e-4, 3, 3, 5, .03, .03]) for L in range(0, 360, 60) for h, k_ in ((.03, 0), (0, .03), (-.03, 0), (0, -.03))), key=lambda q: q.cost); print(f'   {q.x[1]:.5f} d  chi2 {2*q.cost:5.1f}  ovalness e {np.hypot(*q.x[5:]):.2f}; Gaia with it held fixed: chi2 {gaia(q.x, oval)[1]:.0f}')
        a, b = sky(new); c, d = sky(old); print('place (mas east, north): seen | 3.7664 d (7 published places only) | 3.4619 d (all 8)')
        for j in range(len(t)): print(f'   {day[j]} {R[j]["source"]:12s} {E[j]:+4.0f} {N[j]:+4.0f} | {a[j]:+4.0f} {b[j]:+4.0f}  miss {np.hypot(a[j]-E[j], b[j]-N[j]):3.0f} | {c[j]:+4.0f} {d[j]:+4.0f}  miss {np.hypot(c[j]-E[j], d[j]-N[j]):3.0f}')
    if do('places'): q = fit(seven, 3.46188, 22, 36)[1]; a, b = sky(q); print(f'3.4619 d fitted to the seven places without 2021-03-28: puts the moon {np.hypot(a[3]-E[3], b[3]-N[3]):.0f} mas from that dip')
    if do('others'): print('leaving out one other place: two best periods, chi2 for 9 degrees of freedom'); [print('   without', day[j], ' '.join(f'{q[1][1]:.4f} d {q[0]:.1f};' for q in scan(np.delete(pub, j), 5)[:2])) for j in range(8) if j != 3]
    if do('keck'): show('7 published + 3 Keck nights (15 degrees of freedom)', scan(ten)); show('7 published + all 4 Keck nights (17 degrees of freedom)', scan(np.r_[ten, 11])); show('all 12 places, the dip of 2021-03-28 included (19 degrees of freedom)', scan(np.arange(12)))
    if do('gaia'):
        run = fit(seven, 4.12962, 35, 26)[1]
        for add in (ADD, 0):
          weigh(add); print(f'extra noise {add} mas per pass')
          for lab, p in (('3.7664 d', new), ('3.4619 d', old), ('4.1296 d', run)): g = gaia(p); print(f'   orbit held fixed at {lab}: chi2 {g[0]:.1f} -> {g[1]:.1f} (42 degrees of freedom); light centre moves {g[2]:+.3f} +- {g[3]:.3f} of the separation (+ = towards the moon)')
        weigh(ADD); F = np.arange(1/5.5, 1/2.6, 2e-5); U = bases(F); o = gain(U, yg); m = o.argmax(); far = np.abs(F - F[m]) > 1e-3; near = np.abs(F - 1/3.46188) < 1e-4; print(f'Gaia alone: best {1/F[m]:.4f} d, chi2 falls by {o[m]:.1f}; next {1/F[far][o[far].argmax()]:.4f} d {o[far].max():.1f}; at 3.4619 d {o[near].max():.1f}')
        v = G['visit'].astype(int); r = yg.copy(); H = []
        for _ in range(1000):                   # whole visits trade places and signs
            z = np.empty(len(r)); mv = np.array([r[v == j].mean() for j in range(v.max() + 1)]); q = rng.permutation(len(mv)); g = rng.choice([-1, 1], len(mv))
            for j in range(len(mv)): z[v == j] = g[j]*mv[q[j]] + r[v == j] - mv[j]
            H.append(gain(U, proj(z)).max())
        print(f'   1000 shuffled sets: 99 percent {np.percentile(H, 99):.1f}, highest {max(H):.1f}, as good as the real one {(np.array(H) >= o[m]).sum()}')
    if do('orbit'):
        def both(p): x = proj((moon(p, G['t_tdb'])*al).sum(1)*G['mas_per_km']/s); return np.r_[res(p, seven), yg - x*(x @ yg)/(x @ x)]
        q = least_squares(both, new, x_scale=[50, 1e-4, 3, 3, 5]); p = q.x; C = np.linalg.inv(q.jac.T @ q.jac); sd = np.sqrt(np.diag(C)); M = mass(p)
        print(f'7 published places + Gaia: P {p[1]:.5f} +- {sd[1]:.5f} d, a {p[0]:.0f} +- {sd[0]:.0f} km, pole {p[2] % 360:.1f} {p[3]:+.1f} (+- {sd[2]:.1f}, {sd[3]:.1f}), mass {M/1e18:.1f} +- {3*sd[0]/p[0]*M/1e18:.1f}e18 kg')
        los = {'June 2023': np.cross(e[7], n[7]), 'on 2019-03-18': np.array([-0.335154, -0.934855, -0.117126])}; u = np.genfromtxt('sun_to_huya.csv', delimiter=',', names=True)   # Rommel et al. used the tilt of June 2023, but the outline (206.5 and 218.05 km) was seen on 2019-03-18
        for lab, ra, de, m in (('published', 20.8, 34.9, 45.2e18), ('new', p[2], p[3], M)):
            w = axes(ra, de)[0]; b = np.stack([u['x'], u['y'], u['z']], 1) @ w; z = np.where(np.diff(np.sign(b)))[0]; print(f'   {lab} pole: orbit edge-on to the Sun {u["year"][z].round(1)}')
            for when, l in los.items(): ca = abs(w @ l)/np.linalg.norm(l); short = 218.05*np.sqrt((REQ4 - ca**2)/(1 - ca**2)); vol = 4/3*np.pi*(218.05**2*short + (82.5**3 + 121.5**3)/2)*1e9; print(f'      tilt to the line of sight {when} {np.degrees(np.arccos(ca)):.1f} deg: short half-axis {short:.0f} km, density {m/vol:.0f} kg/m3')
        rr = np.random.default_rng(4); l = los['on 2019-03-18']; dd = []          # spread of the density: orbit errors, moon anywhere from 165 to 243 km across
        for zz in rr.multivariate_normal(p, C, 4000): ca = abs(axes(zz[2], zz[3])[0] @ l)/np.linalg.norm(l); dd.append(mass(zz)/(4/3*np.pi*(218.05**3*np.sqrt(max(REQ4 - ca**2, 0)/(1 - ca**2)) + rr.uniform(82.5, 121.5)**3)*1e9))
        print('   density, new orbit, middle and 68 percent range:', np.percentile(dd, [50, 16, 84]).round(0), 'kg/m3')
        print('all kinds of data fitted together, chi2 of the places + Gaia:')
        for lab, use in (('7 published', seven), ('8 published', pub), ('8 published + 4 Keck nights', np.arange(12))):
            o = []
            for start in (new, old): q = least_squares(lambda p: (lambda x: np.r_[res(p, use), yg - x*(x @ yg)/(x @ x)])(proj((moon(p, G['t_tdb'])*al).sum(1)*G['mas_per_km']/s)), start, x_scale=[50, 1e-4, 3, 3, 5]); c = (res(q.x, use)**2).sum(); o.append(f'{q.x[1]:.4f} d {c:.0f} + {2*q.cost - c:.0f} = {2*q.cost:.0f}')
            print(f'   {lab}:', '; '.join(o))
    if do('star'):                              # the star that Huya covered on 2019-03-18: 16 stations saw nothing (Santos-Sanz et al. 2022). Did the moon pass over one of them?
        rng = np.random.default_rng(2); S = list(csv.DictReader(open('stations_2019.csv'))); g = lambda k: np.array([float(r[k]) for r in S]); TS = 2458560.3738585; EA = np.array([.94133382, -.33747686, 0]); NO = np.array([-.03952735, -.11025477, .99311705])   # TS: light left Huya for 00:53:00 UT
        ut = np.array([sum(float(x)*m for x, m in zip(r['ut_nearest_to_huya'].split(':'), (3600, 60, 1))) for r in S]); x0 = np.stack([g('east_km'), g('north_km')], 1); v = np.stack([g('east_km_s'), g('north_km_s')], 1); vv = (v*v).sum(1)
        def pas(p, off=0.):                     # seconds after ut and distance (km) at which the star passes the moon's centre, for every station
            dt = np.zeros(len(S))
            for _ in range(3): o = moon(p, TS + (ut + dt - 3180)/86400); d = np.stack([o @ EA, o @ NO], 1) + off - x0; dt = (d*v).sum(1)/vv
            return dt, np.hypot(*(d - v*dt[:, None]).T)
        w = np.array([-v[4, 1], v[4, 0]])/np.sqrt(vv[4]); at = lambda p: (lambda o: np.array([o @ EA, o @ NO]))(moon(p, np.array([TS]))[0])
        for lab, use, p0 in (('3.7664 d, 7 places', seven, new), ('3.4619 d, all 8 places', pub, old)):
            q = least_squares(res, p0, args=(use,), x_scale=[50, 1e-4, 3, 3, 5]); C = np.linalg.inv(q.jac.T @ q.jac)*max(1, 2*q.cost/(2*len(use) - 5)); dt, d = pas(q.x); D = np.array([pas(z)[1] for z in rng.multivariate_normal(q.x, C, 1000)]); A = np.array([(at(q.x + z) - at(q.x - z))/(2*z.max()) for z in np.diag([1, 1e-6, .01, .01, .01])]).T; V = A @ C @ A.T; sc = np.sqrt(w @ V @ w)
            print(f'2019-03-18, {lab}: moon {at(q.x)[0]:+.0f} km east, {at(q.x)[1]:+.0f} km north of Huya, +- {sc:.0f} km across the track'); [print(f'   {S[j]["station"]}: star passes {d[j]:.0f} km from the moon\'s centre at {int((ut[j]+dt[j])//3600):02d}:{int((ut[j]+dt[j])%3600//60):02d} UT') for j in np.argsort(d)[:5] if d[j] < 250]
            for size in (165, 213, 243):
                h = np.arange(-450, 451, 2.); ok = [abs(z)/sc for z in h if pas(q.x, V @ w*z/sc**2)[1].min() >= size/2]; print(f'   moon {size} km across: covers at least one silent station in {(D.min(1) < size/2).mean():.3f} of the orbits allowed by the places; smallest shift that misses all of them {min(ok):.1f} sigma')
        for size in (165, 213, 243):            # the new orbit fitted again under the condition that the moon misses every silent station
            q = least_squares(lambda p: np.r_[res(p, seven), 100*min(0, 2*pas(p)[1].min()/size - 1)], new, x_scale=[50, 1e-4, 3, 3, 5]); print(f'3.7664 d, made to miss all stations with a moon {size} km across: chi2 of the 7 places {(res(q.x, seven)**2).sum():.1f} (9 degrees of freedom), a {q.x[0]:.0f} km, mass {mass(q.x)/1e18:.1f}e18 kg, Gaia chi2 {gaia(q.x)[1]:.0f}')
    if 'precess' in sys.argv:
        def porb(p, tt):                    # a, P, reference pole RA Dec, longitude, e cos w, e sin w, tilt to that pole, node, node rate, apse rate (deg per year)
            w, x, y = axes(p[2], p[3]); dt = tt - T0; ec = min(np.hypot(p[5], p[6]), .6); om = np.arctan2(p[6], p[5]) + np.radians(p[10]*dt/365.25); O = np.radians(p[8] + p[9]*dt/365.25); m = np.radians(p[4]) + 2*np.pi*dt/p[1] - om; ea = m + ec*np.sin(m)
            for _ in range(15): ea = ea - (ea - ec*np.sin(ea) - m)/(1 - ec*np.cos(ea))
            nu = np.arctan2(np.sqrt(1 - ec**2)*np.sin(ea), np.cos(ea) - ec) + om - O; I = np.radians(p[7]); r = p[0]*(1 - ec*np.cos(ea)); a, b, c = np.cos(nu), np.sin(nu)*np.cos(I), np.sin(nu)*np.sin(I)
            return r[:, None]*((np.cos(O)*a - np.sin(O)*b)[:, None]*x + (np.sin(O)*a + np.cos(O)*b)[:, None]*y + c[:, None]*w)
        def pboth(p, use): x = proj((porb(p, G['t_tdb'])*al).sum(1)*G['mas_per_km']/s); return np.r_[res(p, use, porb), yg - x*(x @ yg)/(x @ x)]
        for lab, use, fun in (('8 published', pub, lambda p, u: res(p, u, porb)), ('7 published + 3 Keck', ten, lambda p, u: res(p, u, porb)), ('8 published + Gaia', pub, pboth), ('7 published + Gaia', seven, pboth)):
            for P0 in (3.46188, 3.76639):
                best = None
                for _ in range(int(sys.argv[-1]) if sys.argv[-1].isdigit() else 120):
                    p0 = [1870, P0 + rng.normal(0, 3e-4), rng.normal(25, 5), rng.normal(32, 5), rng.uniform(0, 360), *rng.normal(0, .05, 2), rng.uniform(1, 15), rng.uniform(0, 360), -rng.uniform(60, 360), rng.uniform(60, 500)]
                    q = least_squares(fun, p0, args=(use,), x_scale=[50, 1e-4, 3, 3, 5, .03, .03, 3, 20, 20, 20], bounds=([1500, P0 - .004, -90, -60, -4000, -.35, -.35, 0, -1e4, -720, -1080], [2300, P0 + .004, 120, 80, 4000, .35, .35, 30, 1e4, 720, 1080]), max_nfev=80); best = q if best is None or q.cost < best.cost else best
                x = proj((porb(best.x, G['t_tdb'])*al).sum(1)*G['mas_per_km']/s); print(f'precessing orbit near {P0} d fitted to {lab}: places chi2 {(res(best.x, use, porb)**2).sum():.1f} for {2*len(use)} numbers, 11 free; Gaia chi2 {yg @ yg:.1f} -> {yg @ yg - (x @ yg)**2/(x @ x):.1f}, light centre {(x @ yg)/(x @ x):+.3f}', flush=True)
