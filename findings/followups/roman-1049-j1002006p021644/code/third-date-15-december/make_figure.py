"""uv run --with numpy,scipy,matplotlib,pillow python make_figure.py : path on the sky and view from above"""
from check_common import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'axes.edgecolor': '#b5b5b5', 'text.color': '#191919', 'axes.labelcolor': '#666666', 'xtick.color': '#666666', 'ytick.color': '#666666'}); BL, OR, GR = '#257de0', '#f47230', '#8c8c8c'
D = tracks(); K = ('J100200.6-1024', 'J100200.6-1112', 'J100300.0+020042'); o = Orbit(*[D[k] for k in K]).fit((40,)); Q = o.cloud()
def rade(o, xy): v = o.n+xy[..., :1]/AS*o.e+xy[..., 1:]/AS*o.k; return np.degrees(np.arctan2(v[..., 1], v[..., 0]))%360, np.degrees(np.arcsin(v[..., 2]/np.linalg.norm(v, axis=-1)))
X = np.concatenate([D[k]['t'] for k in D]); P = np.concatenate([D[k]['O'] for k in D]); u = np.argsort(X); X, i = np.unique(X[u].round(6), return_index=True); P = P[u][i]; em = SP(X)[:, 1]
# Roman between the dates: Earth-Moon centre + offset interpolated between the measured places (good to about 0.002 au, only for drawing the line)
c = [mean(D[k]) for k in K]; ts = np.concatenate([m['t'] for m in c]); off = np.concatenate([m['O'] for m in c])-SP(ts)[:, 1]; t = np.linspace(ts[0]-4, ts[-1]+4, 200); O = SP(t)[:, 1]+np.stack([np.polyval(np.polyfit(ts-ts[0], off[:, j], 2), t-ts[0]) for j in range(3)], 1)
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5.3), gridspec_kw=dict(width_ratios=(1.12, 1))); fig.patch.set_facecolor('white')
r, d = rade(o, o.sky(o.p, t, O)[0]); a.plot(r, d, color=BL, lw=2, zorder=2)
o2 = Orbit(*[D[k] for k in K[:2]]).fit((30, 40)); q = o2.sky(o2.grid(np.arange(30, 46, .1), nf=5), c[2]['t'], c[2]['O'])[:, 0]; r, d = rade(o2, q); a.plot(r, d, '.', ms=5, color='#d9d9d9', zorder=1); k = np.argmin(r); a.text(r[k]-.008, d[k]+.004, 'where the first two dates\nallow it on 15 December', fontsize=11, color='#666666', ha='left', va='center')
for m, lab, dx, dy, ha, col in ((c[0], '24 October', .012, .010, 'right', BL), (c[1], '12 November', -.016, -.004, 'left', BL), (c[2], '15 December', .008, -.017, 'center', OR)): a.plot(m['ra'], m['de'], 'o', ms=9, color=col, mec='white', mew=1.5, zorder=4); a.text(m['ra'][0]+dx, m['de'][0]+dy, lab, ha=ha, va='center', fontsize=12)
a.set_xlim(150.88, 150.40); a.set_ylim(1.97, 2.345); a.set_aspect(1/np.cos(np.radians(2.2)), adjustable='box'); a.set_xlabel('Right ascension (deg)'); a.set_ylabel('Declination (deg)'); a.set_title('Path on the sky, seen from Roman', loc='left', fontsize=13, pad=10)
R, V = o.state(Q); R, V = R-SP(o.t0)[0], V-SV(o.t0)[0]; w = np.radians(84381.448/3600); M = np.array([[1, 0, 0], [0, np.cos(w), np.sin(w)], [0, -np.sin(w), np.cos(w)]]); R, V = R@M.T, V@M.T
E_ = np.linspace(0, 2*np.pi, 400)
def ell(R, V): h = np.cross(R, V); e = np.cross(V, h)/MU-R/np.linalg.norm(R); ec = np.linalg.norm(e); A = 1/(2/np.linalg.norm(R)-V@V/MU); p = e/ec; s = np.cross(h, p)/np.linalg.norm(h); return A*(np.cos(E_)-ec)[:, None]*p+A*np.sqrt(1-ec**2)*np.sin(E_)[:, None]*s
for j in range(0, len(R), 3): z = ell(R[j], V[j]); b.plot(z[:, 0], z[:, 1], color='#bcd6f5', lw=1.2, zorder=1)
R0, V0 = o.state(o.p); z = ell((R0[0]-SP(o.t0)[0])@M.T, (V0[0]-SV(o.t0)[0])@M.T); b.plot(z[:, 0], z[:, 1], color=BL, lw=2, zorder=2)
for A, lab in ((30.07, 'Neptune'), (19.19, 'Uranus')): b.plot(A*np.cos(E_), A*np.sin(E_), color=GR, lw=1.2, zorder=1); b.text(A*np.cos(2.2), A*np.sin(2.2), lab, fontsize=11, color='#666666', ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1.5), zorder=3)
b.plot(0, 0, 'o', ms=9, color='#f2a600', zorder=3); b.text(0, -6, 'Sun', ha='center', va='center', fontsize=11); x = (R0[0]-SP(o.t0)[0])@M.T; b.plot(x[0], x[1], 'o', ms=9, color=OR, mec='white', mew=1.5, zorder=4); b.text(x[0]-5, x[1], 'the body,\nDecember 2026', ha='right', va='center', fontsize=11); b.set_xlim(-100, 118); b.set_ylim(-55, 95)
b.set_aspect('equal'); b.set_xlabel('au'); b.set_ylabel('au'); b.set_title('Its orbit from above (Roman data only)', loc='left', fontsize=13, pad=10)
for x in (a, b): x.spines[['top', 'right']].set_visible(False); x.tick_params(length=0); x.grid(color='#eeeeee', lw=.8); x.set_axisbelow(True)
fig.tight_layout(w_pad=2.5); fig.savefig('figure.png', dpi=130); from PIL import Image; Image.open('figure.png').convert('RGB').save('figure.webp', quality=88)
