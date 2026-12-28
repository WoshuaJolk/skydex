"""Every number in the follow-up, from the three tables in this folder. Needs numpy, a few seconds. Writes nights.csv (used by the figure).
Fluxes are microjansky (AB). ATLAS gives the galaxy minus a comparison image, so the level without the flare must be measured, not assumed to be 0."""
import os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; rng = np.random.default_rng(1)
read = lambda n: np.genfromtxt(H + n, delimiter=',', names=True, dtype=None, encoding='utf8')
day = lambda m: str(np.datetime64('1858-11-17') + np.timedelta64(int(m), 'D'))
mean = lambda y, s: ((y / s**2).sum() / (s**-2.).sum(), (s**-2.).sum()**-.5)
A, G, P = read('atlas_exposures.csv'), read('gaia_g.csv'), read('passbands.csv')

# 1. exposures to nights
good = (A['err_uJy'] <= 100) & (A['chi_n'] < 3)
print('exposures %d, %s to %s; dropped %d: %d with an error above 100 uJy (moon, cloud), %d with a bad fit (chi/N %s)' % (len(A), day(A['mjd'].min()), day(A['mjd'].max()), (~good).sum(), (A['err_uJy'] > 100).sum(), ((A['chi_n'] >= 3) & (A['err_uJy'] <= 100)).sum(), ' and '.join('%.0f' % x for x in A['chi_n'][(A['chi_n'] >= 3) & (A['err_uJy'] <= 100)])))
A = A[good]; night = np.floor(A['mjd'] + .3); N = []
for d in np.unique(night):
    for b in 'co':
        k = (night == d) & (A['filter'] == b)
        if k.any(): f, e = A['flux_uJy'][k].astype(float), A['err_uJy'][k].astype(float); m, s = mean(f, e); chi = (((f - m) / e)**2).sum() / max(k.sum() - 1, 1); N.append((A['mjd'][k].mean(), b, m, s * max(1, chi**.5), k.sum()))
T, B, Y, S, n = (np.array(x) for x in zip(*N)); S = np.hypot(S, 3)      # 3 uJy: floor for errors shared by a night
C = {b: B == b for b in 'co'}; name = {'c': 'cyan', 'o': 'orange'}
before, flare, after = T < 57500, (T > 57500) & (T < 57850), T > 58417   # after: the winter of 2018/19, from ATLAS's own change of comparison image
print('nights %d: %d before the flare (%s to %s), %d in the flare (%s to %s), %d from %s to %s' % (len(T), before.sum(), day(T[before][0]), day(T[before][-1]), flare.sum(), day(T[flare][0]), day(T[flare][-1]), (T > 57850).sum(), day(T[T > 57850][0]), day(T[-1])))

# 2. what Gaia predicts: added light in G on Gaia's dates, joined by straight lines in the logarithm, times the ratio of the filters for a black body
t, g = G['mjd'], G['g_flux']; v = np.concatenate([[0], np.cumsum(np.diff(t) > 3)]); q = np.median(g[t < 57500])
VT = np.array([t[v == i].mean() for i in range(v[-1] + 1)]); VG = (np.array([np.median(g[v == i]) for i in range(v[-1] + 1)]) - q) * 3631e6 * 10**(-.4 * 25.7189); late = VT > 57530
lam = P['nm'].astype(float); x = 1000 / lam; y = x - 1.82
dust = 3.1 * .039 * (np.where(x < 1.1, .574*x**1.61, 1 + .17699*y - .50447*y**2 - .02427*y**3 + .72085*y**4 + .01979*y**5 - .77530*y**6 + .32999*y**7) + np.where(x < 1.1, -.527*x**1.61, 1.41338*y + 2.28305*y**2 + 1.07233*y**3 - 5.38434*y**4 - .62251*y**5 + 5.30260*y**6 - 2.09002*y**7) / 3.1)
def band(temp, b): w = P[b] / lam; return (lam**-3. / np.expm1(1.43878e7 / lam / temp) * 10**(-.4 * dust) * w).sum() / w.sum()
R = lambda temp: {'c': band(temp, 'atlas_cyan') / band(temp, 'gaia_G'), 'o': band(temp, 'atlas_orange') / band(temp, 'gaia_G')}
for temp in (6000, 10000, 18000, 25000, 36000): r = R(temp); print('black body of %6d K as seen from Earth: cyan %.2f and orange %.2f times G, cyan/orange %.2f' % (temp, r['c'], r['o'], r['c'] / r['o']))
r = R(25000); gaia = lambda m: np.where(m < 57500, 0, np.exp(np.interp(m, VT[late], np.log(np.maximum(VG[late], 1))))); pred = gaia(T) * np.where(C['c'], r['c'], r['o'])

# 3. zero level, share of the predicted light, time to fall by a factor e, colour
again = lambda f, k, m=400: np.std([f(rng.choice(k, len(k))) for _ in range(m)])     # nights drawn again
def share(k, z): s = np.hypot(S[k], .03 * pred[k]); return (pred[k] * (Y[k] - z) / s**2).sum() / (pred[k]**2 / s**2).sum()
def efold(k, y):
    s, tau = np.hypot(S[k], .03 * pred[k]), np.arange(40, 300.); h = np.exp(-(T[k] - 57700)[None] / tau[:, None]); a = (h * y[k] / s**2).sum(1) / (h**2 / s**2).sum(1); return tau[(((y[k] - a[:, None] * h) / s)**2).sum(1).argmin()]
Z, K, E = {}, {}, {}
for b in 'co':
    f = np.flatnonzero(flare & C[b])
    for w, k in (('before', before), ('after', after)):
        k = np.flatnonzero(k & C[b]); z = mean(Y[k], S[k])[0]; e = again(lambda i: mean(Y[i], S[i])[0], k); Z[b, w] = z, e
        s = share(f, z); K[b, w] = s, np.hypot(again(lambda i: share(i, z), f), s - share(f, z + e)); E[b, w] = efold(f, Y - z), again(lambda i: efold(i, Y - z), f, 200)
        pull = (Y[f] - z - s * pred[f]) / np.hypot(S[f], .03 * pred[f]); half = T[f] < 57725
        print('%-6s zero from %-6s: %5.1f +- %.1f (%d nights); flare / prediction %.2f +- %.2f (%d nights, chi2/dof %.2f; first half %.2f, second %.2f); falls by e in %d +- %d d, Gaia on the same nights %d d' % (name[b], w, z, e, len(k), *K[b, w], len(f), (pull**2).sum() / (len(f) - 1), share(f[half], z), share(f[~half], z), *E[b, w], efold(f, pred)))
    k = after & C[b]; print('       light Gaia still sees in the winter of 2018/19, in this filter: %.0f uJy' % mean(pred[k], S[k])[0])
for w in ('before', 'after'):
    a, b = K['c', w], K['o', w]; c = a[0] / b[0] * r['c'] / r['o']; e = c * np.hypot(a[1] / a[0], b[1] / b[0]); low = [u for u in range(4000, 60000, 100) if R(u)['c'] / R(u)['o'] > c - 2 * e][0]
    print('cyan/orange, zero from %s: %.2f +- %.2f; two errors below that is a black body of %d K' % (w, c, e, low))
f = flare & (n > 1)
print('share without nights of one exposure: ' + ', '.join('%s %.2f' % (name[b], share(np.flatnonzero(f & C[b]), Z[b, 'before'][0])) for b in 'co'))
fl = Y - np.where(C['c'], Z['c', 'before'][0], Z['o', 'before'][0]); ez = np.where(C['c'], Z['c', 'before'][1], Z['o', 'before'][1]); fa = Y - np.where(C['c'], Z['c', 'after'][0], Z['o', 'after'][0])
print('flare nights over 3 errors: %d of %d; brightest night of 2 or more exposures: %s %s %.0f +- %.0f uJy' % ((fl > 3 * np.hypot(S, ez))[flare].sum(), flare.sum(), *(lambda i: (day(T[i]), name[B[i]], fl[i], np.hypot(S[i], ez[i])))(np.flatnonzero(f)[fl[f].argmax()])))
gv = VT[(VT > 57600) & (VT < 57850)]; print('ATLAS nights between Gaia dates: ' + '; '.join('%s to %s: %d' % (day(a), day(b), (flare & (T > a + .5) & (T < b - .5)).sum()) for a, b in zip(gv[:-1], gv[1:])))

# 4. another flare? what is left after the 2016 flare is taken out, in running 30-day means of both filters
ks = np.where(C['c'], K['c', 'before'][0], K['o', 'before'][0])
quiet = before | (T > 57850); q25 = quiet & (S < 25); off = Y - ks * pred - np.where(T < 57850, np.where(C['c'], *[mean(Y[before & C[b]], S[before & C[b]])[0] for b in 'co']), np.where(C['c'], *[mean((Y - ks * pred)[(T > 57850) & C[b]], S[(T > 57850) & C[b]])[0] for b in 'co']))
print('scatter of quiet nights (listed error below 25 uJy, median %.0f): cyan %.0f, orange %.0f uJy; highest night %.0f' % (np.median(S[q25]), off[q25 & C['c']].std(), off[q25 & C['o']].std(), off[q25].max()))
def windows(y, where):
    o = []
    for a in np.arange(57295, 58570, 5):
        k = where & (T >= a) & (T < a + 30)
        if k.sum() > 2: o.append((mean(y[k], np.hypot(S[k], 8))[0], a))
    return np.array(o)
w = windows(off, quiet); print('30-day means outside the flare, each side with its own level: scatter %.0f, highest %.0f uJy (from %s)' % (w[:, 0].std(), w[:, 0].max(), day(w[w[:, 0].argmax(), 1])))
w = windows(fl - ks * pred, quiet); hi = w[w[:, 0].argmax()]; print('the same with the level from before the flare throughout: highest %.0f uJy (from %s)' % (hi[0], day(hi[1])))
print('added light, averaged over 30 days, that would lift 95%% of these %d windows above the highest one seen: %.0f uJy, %.0f%% of the brightest Gaia visit (%.0f uJy)' % (len(w), hi[0] - np.percentile(w[:, 0], 5), 100 * (hi[0] - np.percentile(w[:, 0], 5)) / VG.max(), VG.max()))
w = windows(fl - ks * pred, flare); print('during the fall: 30-day means between %.0f and %.0f uJy off the scaled Gaia curve' % (w[:, 0].min(), w[:, 0].max()))
m = np.arange(int(T[0]), int(T[-1])); has = np.array([(abs(T[quiet | flare] - d) <= 15).any() for d in m]); e = np.flatnonzero(np.diff(np.r_[1, has, 1])); print('no usable night for more than 15 days either side: ' + '; '.join('%s to %s' % (day(m[a]), day(m[min(b, len(m) - 1)])) for a, b in zip(e[::2], e[1::2])))
with open(H + 'nights.csv', 'w') as o:
    o.write('mjd,date,filter,exposures,diff_uJy,err_uJy,flare_zero_before_uJy,flare_zero_after_uJy,predicted_from_gaia_uJy\n')
    for i in range(len(T)): o.write('%.3f,%s,%s,%d,%.1f,%.1f,%.1f,%.1f,%.1f\n' % (T[i], day(T[i]), name[B[i]], n[i], Y[i], S[i], fl[i], fa[i], pred[i]))
