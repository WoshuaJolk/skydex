"""Figures. Usage: 90_figures.py RAW TABLES PLOTS"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
raw, tab, plots = sys.argv[1:4]; A, B, GR, INK, MUT = '#257de0', '#f47230', '#cfcfcf', '#191919', '#666666'
plt.rcParams.update({'font.size': 10, 'axes.edgecolor': GR, 'axes.labelcolor': MUT, 'xtick.color': MUT, 'ytick.color': MUT, 'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'figure.facecolor': '#ffffff', 'axes.facecolor': '#ffffff', 'axes.titlelocation': 'left', 'axes.titlesize': 11})
S = [('t432', 'Field of SAX J1753.5-2349, March 2010', 512.), ('t329', 'Field of SAX J1747.0-2853, October 2007', 512.)]
fig, ax = plt.subplots(2, 2, figsize=(12, 7.6), constrained_layout=True)
for r, (s, name, seg) in enumerate(S):
    z = np.load(f'{tab}/stepA_{s}.npz'); J = json.load(open(f'{tab}/stepA_{s}.json')); K = json.load(open(f'{tab}/checks_{s}.json')); F = K['fit']
    a = ax[r, 0]; a.plot(z['fw'], z['W'], color=A, lw=.7); a.axhline(J['passmark'], color=MUT, lw=1, ls=(0, (4, 3))); a.text(1995, J['passmark'], 'pass mark', ha='right', va='bottom', color=MUT, fontsize=9)
    a.annotate(f"{F['f0']:.1f} Hz", (J['f'], J['W']), xytext=(8, -4), textcoords='offset points'); 
    if s == 't432': a.annotate('twice that', (863.5, 35.9), xytext=(6, 2), textcoords='offset points', color=MUT, fontsize=9)
    a.set(xlim=(50, 2000), title=name+'\nBlind search of 50-2,000 Hz, no orbit assumed', xlabel='Frequency (Hz)', ylabel='Blind-search score')
    ev = rx.load(raw, s); c = rx.chunks(ev, F['f0']); c2 = rx.chunks(ev, 2*F['f0']); ta = (F['tasc_mjd']-rx.tdb_mjd(ev, 0.))*86400; g = np.arange(-.09, .09, 1/seg/8); X, Y, P = [], [], []
    for d in range(c['nd']):
        m = c['d'] == d; t, q, n = c['t'][m], c['c'][m], c['n'][m]; q2 = c2['c'][m]; k = ((t-t[0])//seg).astype(int)
        for j in np.unique(k):
            u = k == j
            if u.sum() < seg*.7: continue
            sl = F['f0']*F['ax']*(2*np.pi/F['P'])**2*np.sin(2*np.pi*(t[u].mean()-ta)/F['P']); x = t[u]-t[u].mean(); qa, qb = q[u]*np.exp(-1j*np.pi*sl*x*x), q2[u]*np.exp(-2j*np.pi*sl*x*x)   # drift inside the piece from the fit; its frequency stays free
            w = 2*abs(np.exp(-2j*np.pi*np.outer(g, t[u]-t[u][0]))@qa)**2/n[u].sum() + 2*abs(np.exp(-4j*np.pi*np.outer(g, t[u]-t[u][0]))@qb)**2/n[u].sum(); X.append(((t[u].mean()-ta)/F['P']) % 1); Y.append(1e3*g[w.argmax()]); P.append(w.max())
    X, Y, P = map(np.array, (X, Y, P)); a = ax[r, 1]; x = np.linspace(0, 1, 300); a.plot(x, -1e3*F['f0']*F['ax']*2*np.pi/F['P']*np.cos(2*np.pi*x), color=A, lw=2, label='fitted orbit')
    L = K['rxte_delay_amplitude_lts']; h = 1e3*F['f0']*L*2*np.pi/K['rxte_orbital_period_s']; a.axhspan(-h, h, color=GR, alpha=.45, lw=0, label="largest shift RXTE's own motion can cause")
    g1 = P > 26; a.plot(X[g1], Y[g1], 'o', ms=5.5, color=B, mec='#ffffff', mew=.8, label=f'{seg:.0f}-second pieces, pulse strong'); a.plot(X[~g1], Y[~g1], 'o', ms=4.5, mfc='none', mec=MUT, mew=.8, label='pieces, pulse weak')
    a.set(ylim=(-95, 135), xlim=(0, 1), title=f"Pulse frequency around the {F['P']:.0f}-second orbit\n", xlabel='Orbital phase (0 = ascending node)', ylabel=f"Shift from {F['f0']:.4f} Hz (mHz)"); a.legend(frameon=False, fontsize=8.5, loc='upper left', ncols=2); print(s, len(X), g1.sum(), h)
fig.savefig(f'{plots}/search_and_orbit.png', dpi=150)
fig, a = plt.subplots(figsize=(8.6, 4.8), constrained_layout=True)
Z = [json.loads(l) for l in open(f'{tab}/spacecraft_factor_t432.jsonl')]; Z.sort(key=lambda z: z['k']); a.plot([z['k'] for z in Z], [z['power'] for z in Z], 'o-', color=A, lw=2, ms=6, mec='#ffffff')
for k, t, dx, ha in ((-1, 'reversed', 0, 'center'), (0, 'left out', 0, 'center'), (1, 'as it should be', 8, 'left')):
    y = [z['power'] for z in Z if z['k'] == k][0]; a.annotate(t, (k, y), xytext=(dx, 9), textcoords='offset points', ha=ha, color=INK, fontsize=9.5)
a.set(xlabel="RXTE motion correction, as a multiple of the true one", ylabel='Summed pulse power, best orbit each time', title="432 Hz: the pulse is sharpest when RXTE's motion is removed correctly", ylim=(0, 600), xlim=(-1.2, 2.2)); fig.savefig(f'{plots}/rxte_motion_test.png', dpi=150)
