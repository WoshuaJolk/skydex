"""Offline check of the HD 95872 b result from the attached files (numpy only; matplotlib + pillow for --figure).
Uses the best joint-fit orbit; the full MCMC is epfit.joint(). Run: python3 verify.py [--figure out.webp]"""
import csv, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import epfit as E
r = list(csv.DictReader(open(H + '/transits_hd95872.csv')))
D = {k: np.array([float(x[c]) for x in r]) for k, c in dict(jd='bjd', w='w_mas', s='err_mas', th='scan_angle_rad', pf='parallax_factor_al', fov='fov').items()}
R = E.rvload(H + '/rv_hd95872_endl2016.csv')
q = np.loadtxt(H + '/best_params.txt'); lp = E.joint_lnpost(D, R, (.95, .05)); P, e, w, Tp, K = lp.unpack(q); px = lp.plx
a1 = E.a1sini(K, P, e); y, s, B = D['w'], D['s'], E.base(D); jit = float(np.exp(q[8]))
def orb(ci, O): return E.orbcols(D, P, e, Tp) @ E.ti(a1 / np.sqrt(1 - ci * ci) * px, w, O, ci)
o = orb(q[6], q[7]); inc = np.degrees(np.arccos(q[6])); n = len(y)
print(f'{n} transits, {len(R["t"])} velocities, parallax {px:.2f} mas')
print(f'best joint orbit: P {P:.0f} d, e {e:.2f}, K {K:.1f} m/s, i {inc:.0f} deg, a0 {a1/np.sqrt(1-q[6]**2)*px:.3f} mas, M {E.mass(a1/np.sqrt(1-q[6]**2),P,q[5])/E.MJ:.2f} MJ, m sin i {E.mass(a1,P,q[5])/E.MJ:.2f} MJ')
Lo = E.bestjit(B, y - o, s)[1]
for m, nc in (('single star (5p)', 0), ('acceleration (7p)', 1), ('jerk (9p)', 2)):
    L = E.bestjit(E.base(D, nc), y, s)[1]; print(f'  orbit (2 free) vs {m}: dlnL {Lo-L:.1f}, dBIC {2*(Lo-L)-(2-2*nc)*np.log(n):.1f}')
M = np.column_stack([B, o]); sg = np.hypot(s, max(jit, .01)); idx = np.arange(n)
for nm, k in (('field of view 1', D['fov'] == D['fov'].min()), ('field of view 2', D['fov'] == D['fov'].max()), ('even transits', idx % 2 == 0), ('odd transits', idx % 2 == 1)):
    A = M[k] / sg[k][:, None]; V = np.linalg.inv(A.T @ A); print(f'  signal strength / predicted, {nm}: {(V @ A.T @ (y[k]/sg[k]))[-1]:.2f} +- {V[-1,-1]**.5:.2f}')
print(f'ESA rv_constrained row (a0 0.406 mas, plx 13.69 mas, P 4373.4 d, M* 0.964): M {E.mass(.405997/13.69,4373.37,.96359)/E.MJ:.2f} MJ, i 138 deg')
if '--figure' in sys.argv:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
    plt.rcParams.update({'font.size': 11, 'axes.edgecolor': '#bbbbbb', 'text.color': '#191919', 'axes.labelcolor': '#666666', 'xtick.color': '#666666', 'ytick.color': '#666666', 'axes.spines.top': False, 'axes.spines.right': False})
    yr = lambda t: 2000 + (np.asarray(t) - 2451545) / 365.25; c1, c2 = '#257de0', '#191919'
    f = plt.figure(figsize=(11, 5), dpi=130); g = f.add_gridspec(2, 2, wspace=.22, hspace=.16); a = f.add_subplot(g[:, 0])
    def rvm(t):
        X, Y = E.kepler(np.asarray(t, float), P, e, Tp); h = np.hypot(X, Y); return K * ((np.cos(w) * X - np.sin(w) * Y) / h + e * np.cos(w))
    t = np.linspace(R['t'].min() - 200, D['jd'].max() + 150, 600); a.plot(yr(t), rvm(t), color=c2, lw=2, label='joint orbit')
    for k, (nm, mk) in enumerate((('Keck/HIRES', 's'), ('McDonald/Tull', 'o'))):
        m = R['i'] == k; v = R['s'][m]**2 + np.exp(2 * q[9 + k]); d = R['v'][m] - rvm(R['t'][m]); off = (d / v).sum() / (1 / v).sum()
        a.errorbar(yr(R['t'][m]), R['v'][m] - off, np.sqrt(v), fmt=mk, ms=6, color=c1 if k else 'white', mec=c1, ecolor=c1, elinewidth=1, label=nm)
    a.axvspan(*yr([D['jd'].min(), D['jd'].max()]), color='#f0f0f0', zorder=0); a.text(yr(D['jd'].mean()), 82, 'Gaia DR4', ha='center', color='#666666'); a.set_ylim(-92, 92)
    a.set_ylabel('radial velocity (m/s)'); a.set_xlabel('year'); a.set_xticks([2005, 2010, 2015, 2020]); a.legend(frameon=False, loc='lower left', fontsize=10); a.set_title('Velocities (Endl et al. 2016)', loc='left', fontsize=12)
    p5 = E.lnl(B, y - o, s, jit)[1]; res = y - B @ p5; O5 = E.ti(a1 / np.sqrt(1 - q[6]**2) * px, w, q[7], q[6]); X, Y = E.kepler(t, P, e, Tp)
    tr = (O5[1] * X + O5[3] * Y, O5[0] * X + O5[2] * Y); b = np.array_split(idx, 9); T = np.linspace(D['jd'].min(), D['jd'].max(), 200); X, Y = E.kepler(T, P, e, Tp); tr = (O5[1] * X + O5[3] * Y, O5[0] * X + O5[2] * Y)
    pts = []
    for k in b:
        A = np.column_stack([np.sin(D['th'][k]), np.cos(D['th'][k])]) / sg[k][:, None]; V = np.linalg.inv(A.T @ A); pts.append((yr(D['jd'][k].mean()), *(V @ A.T @ (res[k] / sg[k])), *np.sqrt(np.diag(V))))
    pts = np.array(pts)
    for j, nm in enumerate(('east (mas)', 'north (mas)')):
        x = f.add_subplot(g[j, 1]); x.plot(yr(T), tr[j], color=c2, lw=2, label='joint orbit'); x.errorbar(pts[:, 0], pts[:, 1 + j], pts[:, 3 + j], fmt='o', ms=6, color=c1, elinewidth=1, label='Gaia, about 7 transits each'); x.set_ylabel(nm)
        if j == 0: x.set_title("Star's wobble on the sky (Gaia DR4)", loc='left', fontsize=12); x.tick_params(labelbottom=False); x.legend(frameon=False, fontsize=10)
        else: x.set_xlabel('year')
    out = sys.argv[sys.argv.index('--figure') + 1]; f.savefig(out + '.png', bbox_inches='tight', facecolor='white'); Image.open(out + '.png').convert('RGB').save(out, 'WEBP', quality=86, method=6); os.remove(out + '.png')
