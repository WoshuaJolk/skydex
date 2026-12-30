"""Draws the figure from the tables in this folder: uv run --with numpy,scipy,matplotlib,pillow python make_figure.py OUT.webp   (run dips.py first)"""
import csv, json, sys, datetime, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt; from PIL import Image
INK, GREY, LINE, BLUE, ORANGE, AQUA = '#191919', '#666666', '#9a9a9a', '#257de0', '#f47230', '#00b894'
plt.rcParams.update({'font.size': 13, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': GREY, 'xtick.color': GREY, 'ytick.color': GREY, 'axes.edgecolor': '#c8c8c8', 'axes.spines.top': False, 'axes.spines.right': False})
rows = lambda f: list(csv.DictReader(open(f))); col = lambda r, k: np.array([float(x[k]) for x in r])
R = json.load(open('results.json')); P = R['Gaia alone: period (days), 16 to 84 %'][0]; T0 = R['Gaia alone: minimum 2017 (MJD)'][0]; s = R['Gaia alone: width at half depth (days), share of the cycle'][0]/2.3548; D = R["Gaia alone: light lost by V (share of its bright light)"][0]
yr = lambda m: 2000+(np.asarray(m)-51544)/365.25
bell = lambda t: np.exp(-.5*(((np.asarray(t)-T0+P/2) % P-P/2)/s)**2)
def bins(t, y, w, least): k = np.floor(t/w); return np.array([(t[k == u].mean(), np.median(y[k == u]), 1.25*y[k == u].std()/(k == u).sum()**.5) for u in np.unique(k) if (k == u).sum() >= least]).T
fig = plt.figure(figsize=(12.4, 9.6)); gs = fig.add_gridspec(3, 2, width_ratios=[3.5, 1], hspace=.30, wspace=.08, left=.07, right=.985, top=.955, bottom=.06); ax = [fig.add_subplot(gs[i, 0]) for i in range(3)]; mp = fig.add_subplot(gs[:, 1])
last = 58819      # Gaia's last visit: the line is dashed after it
def curve(a, d, start=56800, end=61700):
    x = np.arange(start, end, 4.); i = x <= last; a.plot(yr(x[i]), 100*(1-d*bell(x[i])), color=LINE, lw=1.6, zorder=1); a.plot(yr(x[~i]), 100*(1-d*bell(x[~i])), color=LINE, lw=1.6, ls=(0, (4, 2)), zorder=1)
def key(a, items):      # legend in the title line, right side
    from matplotlib.lines import Line2D
    a.legend([Line2D([], [], ls='', marker='o', ms=7, mfc=(c if full else 'white'), mec=(c if not full else 'white'), mew=(1.4 if not full else .5)) for c, _, full in items], [l for _, l, _ in items], loc='lower right', bbox_to_anchor=(1.0, .985), ncol=len(items), frameon=False, fontsize=12.5, handletextpad=.1, columnspacing=1.2, borderaxespad=0.)
def pts(a, t, y, e, c, **k): a.errorbar(yr(t), y, e, fmt='o', ms=k.pop('ms', 5), color=c, mec='white', mew=.5, elinewidth=.8, zorder=3, **k)
# Gaia
g = [r for r in rows('gaia.csv') if r['clean'] == '1']
for sid, c, m0 in (('4302674327084656384', '#8a8a8a', None), ('4302673571170467584', BLUE, 15.86)):
    r = [q for q in g if q['gaia_dr4'] == sid]; m = col(r, 'g_mag'); b = bins(col(r, 'mjd_barycentric'), 100*10**(-.4*(m-(m0 or np.median(m)))), 1., 1); ax[0].plot(yr(b[0]), b[1]+(0 if m0 else 12), 'o', ms=6, color=c, mec='white', mew=.5, zorder=3)
curve(ax[0], D); ax[0].set_ylim(64, 118); ax[0].set_title('Gaia sees the two stars apart', loc='left', fontsize=14, color=INK)
key(ax[0], [(BLUE, 'the star that fades', 1), ('#8a8a8a', 'the neighbour, drawn 12 higher', 1)])
# ZTF
z = [r for r in rows('ztf.csv') if r['field'] == '541' and float(r['mag_err']) < .06]
def blend(a, t, f, c, w, least, **k):      # level and depth by least squares on the Gaia curve
    b = bins(t, f, w, least); A = np.c_[np.ones(len(b[0])), bell(b[0])]; q = np.linalg.lstsq(A, b[1], rcond=None)[0]; pts(a, b[0], 100*b[1]/q[0], 100*b[2]/q[0], c, **k); return -q[1]/q[0], q[0]
d = {}; lv = {}
for c_, c in (('g', AQUA), ('r', ORANGE)): r = [q for q in z if q['band'] == c_]; d[c_], lv[c_] = blend(ax[1], col(r, 'mjd_heliocentric'), 10**(-.4*(col(r, 'mag')-15)), c, 20., 3)
al = [r for r in rows('ztf_alerts.csv') if r['sign'] == '-1']
for c_, c, ref in (('g', AQUA, '541120130'), ('r', ORANGE, '541120230')):      # 2026: the pair's bright light minus the light missing in the alerts
    r = [q for q in al if q['reference_image'] == ref and float(q['mjd']) > 61000]; b = bins(col(r, 'mjd'), 100*(1-10**(-.4*(col(r, 'difference_mag')-15))/lv[c_]), 20., 2); ax[1].errorbar(yr(b[0]), b[1], b[2], fmt='o', ms=5.5, mfc='white', mec=c, mew=1.4, ecolor=c, elinewidth=.8, zorder=3)
curve(ax[1], d['g'], 58150); curve(ax[1], d['r'], 58150); ax[1].set_ylim(74.5, 109); ax[1].set_title('ZTF sees the pair as one point', loc='left', fontsize=14, color=INK)
key(ax[1], [(AQUA, 'green light', 1), (ORANGE, 'red light', 1), (GREY, '2026: from alerts', 0)])
# ASAS-SN: cameras brought to one level, each with its own
a_ = rows('asassn.csv'); res = {}
for bd, c in (('V', '#8a8a8a'), ('g', AQUA)):
    T, F = [], []; cams = sorted(set(q['camera'] for q in a_ if q['band'] == bd)); X = []
    for cam in cams: r = [q for q in a_ if q['band'] == bd and q['camera'] == cam]; b = bins(col(r, 'bjd')-2400000.5, col(r, 'flux_mjy'), 15., 4); X.append(b/np.array([[1], [np.median(b[1])], [np.median(b[1])]]))
    A = np.vstack([np.c_[np.eye(len(X))[[i]*len(b[0])], bell(b[0])] for i, b in enumerate(X)]); q = np.linalg.lstsq(A, np.concatenate([b[1] for b in X]), rcond=None)[0]
    t = np.concatenate([b[0] for b in X]); f = np.concatenate([b[1]/q[i] for i, b in enumerate(X)]); o = bins(t, f, 40., 2); pts(ax[2], o[0], 100*o[1], 100*o[2], c); d['A'+bd] = -q[-1]/q[:-1].mean()
curve(ax[2], d['AV'], 57100, 58330); curve(ax[2], d['Ag'], 58180); ax[2].set_ylim(82.5, 105); ax[2].set_title('ASAS-SN sees the pair as one point', loc='left', fontsize=14, color=INK)
key(ax[2], [('#8a8a8a', 'V light, to 2018', 1), (AQUA, 'green light', 1)])
print('depths used for the lines', {k: round(float(v), 3) for k, v in d.items()})
for a in ax: a.set_xlim(2014.4, 2027.35); a.set_xticks(range(2015, 2028)); a.grid(axis='y', color='#ececec', lw=.8); a.set_axisbelow(True); a.tick_params(length=0)
ax[1].set_ylabel('light, percent of the bright level')
# map
pr = {r['source_id']: r for r in rows('gaia_pair.csv')}; v, n = pr['4302673571170467584'], pr['4302674327084656384']; ra0, de0 = float(v['ra']), float(v['dec']); cd = np.cos(np.radians(de0)); t = col(al, 'mjd'); X, Y = (col(al, 'ra')-ra0)*cd*3600, (col(al, 'dec')-de0)*3600
mp.plot(X, Y, '.', ms=4, color='#b9b9b9', zorder=1, label='one alert'); N = ((float(n['ra'])-ra0)*cd*3600, (float(n['dec'])-de0)*3600)
for (u, w), mk, l in (((58600, 59400), 's', '2019-21'), ((59400, 60676), '^', '2022-24'), ((60676, 61500), 'D', '2026')): i = (t > u) & (t < w); mp.plot(np.median(X[i]), np.median(Y[i]), mk, ms=10, color=ORANGE, mec=INK, mew=.8, zorder=4, label=l+', median')
mp.plot(0, 0, '*', ms=24, color=BLUE, mec='white', zorder=3); mp.plot(*N, '*', ms=24, color='#8a8a8a', mec='white', zorder=3); mp.text(.13+0, -.62, 'the star\nthat fades', ha='center', va='top', color=INK); mp.text(N[0], N[1]+.25, 'the neighbour', ha='center', va='bottom', color=INK)
mp.set_xlim(1.15, -1.45); mp.set_ylim(-2.0, 3.1); mp.set_aspect('equal'); mp.set_title('Where ZTF loses light', loc='center', fontsize=14, color=INK); mp.set_xlabel('arcseconds, east to the left'); mp.set_ylabel(''); mp.tick_params(length=0); mp.legend(loc='upper center', bbox_to_anchor=(.5, -.13), frameon=False, fontsize=12, handletextpad=.2); mp.set_yticks([-2, -1, 0, 1, 2, 3])
fig.savefig('fig.png', dpi=110, facecolor='white'); Image.open('fig.png').convert('RGB').save(sys.argv[1], 'WEBP', quality=84, method=6); import os; os.remove('fig.png'); print(os.path.getsize(sys.argv[1]))
