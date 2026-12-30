"""The numbers of the page, except the random placements (copies.py) and the catalogue check. uv run --with numpy,scipy python check_j1002.py   (about two minutes)"""
from check_common import *
D = tracks(); K = ('J100200.6-1024', 'J100200.6-1112', 'J100300.0+020042'); T = [D[k] for k in K]
print('1. The three Roman dates'); oR = Orbit(*T).fit(); QR = oR.cloud(4., 61); report(oR, QR, 'Roman, 24 October + 12 November + 15 December', T)
print('2. Leave one date out'); leave_out(D, K[:2], K[2], '24 October + 12 November -> 15 December', np.arange(30, 46, .25)); leave_out(D, (K[0], K[2]), K[1], '24 October + 15 December -> 12 November', np.arange(39.2, 40.05, .02)); leave_out(D, K[1:], K[0], '12 November + 15 December -> 24 October', np.arange(39.1, 40, .02))
print('3. Every earlier candidate with every slow 15 December track (CT1-1215 is the known third date of CT1)'); pairs(D)
print('4. Rubin alert object 313871013375377529 of 19 December 2025'); a = alerts()['313871013375377529']; q = oR.sky(oR.cloud(4., inside=6000), a['t'], a['O']); X = np.stack(oR.plane(unit(a['ra'], a['de'])), 1); b = oR.sky(oR.p, a['t'], a['O'])[0]; Uv = np.linalg.svd(q[:, 0]-q[:, 0].mean(0), full_matrices=False)[2]; w = (q[:, 0]-q[:, 0].mean(0))@Uv.T; print('   allowed place from Roman %.0f" long and %.1f" wide; the four detections miss the best Roman orbit by' % (np.ptp(w[:, 0]), np.ptp(w[:, 1])), np.hypot(*(X-b).T).round(2), 'arcsec')
h = (a['t']-a['t'].mean())*24; W = 1/a['se']**2, 1/a['sn']**2; c = lambda mv: sum(np.sum(W[i]*(z-np.sum(W[i]*z)/W[i].sum())**2) for i, z in enumerate((X-mv).T)); print('   chi-square of the four places (6 degrees of freedom): moving as predicted %.1f, standing still %.1f' % (c(b), c(0*b)))
brightness(('313871013375377529',), ((424.58, 55.38), (344.74, 46.39)))
E9 = np.array([119, 112, 110, 122, 132, 121, 119, 129, 136.])   # flux errors (nJy) of Rubin's nine r visits of that night at this place, from the alerts of variable galaxies within 5 arcmin
print('   alerts expected in those nine visits: %.1f at Roman\'s brightness (378 nJy), %.1f with the reference image\'s flux taken into account (459 nJy); seen: 4' % tuple(norm.sf(5-f/E9).sum() for f in (378, 459)))
o = Orbit(*T, a, t0=oR.t0).fit((39.6,)); report(o, o.cloud(), 'Roman + the four alerts', None)
Q = oR.cloud(9., inside=8000); day, t, ra, de, O, oid = near(one_night=True, n_det=4); P = oR.sky(Q, t, O); Y = np.stack(oR.plane(unit(ra, de)), 1); lo, hi = P.min(0), P.max(0); tol = .5
hit = lambda s: [i for i in np.where(np.all((Y+s > lo-tol) & (Y+s < hi+tol), 1))[0] if np.any(np.sum((P[:, i]-Y[i]-s)**2, -1) < tol**2)]
c = [day[hit(s)] for s in shifts(20000)]; print('   one-night alert objects with 4 or more detections within 300" of the path, December 2025 to November 2026: %d on %d nights; real path meets %s; of 20,000 moved paths %.2f %% meet one on any night, %.3f %% on 19 December 2025' % (len(t), len(set(day)), [(int(day[i]), oid[i]) for i in hit(0.)], 100*np.mean([len(x) > 0 for x in c]), 100*np.mean([61028 in x for x in c])))
print('5. Where to look next (Roman alone)'); where_next(oR, QR)
t = tdb([61381.626788]); O = np.array([[.25393326, .87559913, .38085042]]); q = oR.sky(QR, t, O)[:, 0]   # Roman's place at an exposure of programme 1095, as given in Skydex pull request 4962
print('   seen from Roman on 7 December 2026, 15:03 UTC: RA %.4f, Dec %+.4f deg, allowed place %.2f" by %.2f"' % (*radec(oR, (q.min(0)+q.max(0))/2), *np.ptp(q, axis=0)))
