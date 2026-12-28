"""Recomputes the numbers quoted for the fourteen candidates (and the withdrawn star) from the tables next to this file.
Usage: uv run --with numpy,pandas,scipy,astropy python check_candidates.py"""
import os, numpy as np, pandas as pd
from scipy.optimize import least_squares
from astropy.time import Time
from lensfit import rise, lens, robust, level
np.seterr(all='ignore'); D = os.path.dirname(os.path.abspath(__file__)) + '/'

# three smooth shapes that are not lenses, each with a free rise and fall
def exponential(p, t): d = t - p[0]; return np.exp(-np.abs(d)/np.exp(np.where(d < 0, p[1], p[2])))
def bell(p, t): d = t - p[0]; return np.exp(-.5*(d/np.exp(np.where(d < 0, p[1], p[2])))**2)
def flat_top(p, t): d = t - p[0]; r, f, w = np.exp(p[1]), np.exp(p[2]), np.exp(p[3]); return np.clip(np.where(d < 0, 1 + d/r, np.where(d < w, 1, 1 - (d - w)/f)), 0, 1)
def best_shape(shape, starts, t, f, e):
    w = 1/e**2; S = np.stack([shape(p, t) for p in starts]); W = w.sum(); ms = (S @ w)/W; mf = (w*f).sum()/W; v = ((S - ms[:, None])**2) @ w
    h = np.maximum(((S - ms[:, None])*(f - mf)) @ w/np.maximum(v, 1e-12), 0); z = (f - (mf - h*ms)[:, None] - h[:, None]*S)/e; o = np.argsort((18*(np.sqrt(1 + (z/3)**2) - 1)).sum(1)); out = np.inf
    def res(p): s = shape(p, t); q = (w*(s - (w*s).sum()/W)**2).sum(); k = max((w*(s - (w*s).sum()/W)*(f - mf)).sum()/max(q, 1e-12), 0); return (f - mf - k*(s - (w*s).sum()/W))/e
    for i in o[:6]:
        try: k = least_squares(res, starts[i], loss='soft_l1', f_scale=3., x_scale=[10] + [.2]*(len(starts[i]) - 1), max_nfev=80)
        except Exception: continue
        s = shape(k.x, t); c, z, _ = level(np.c_[s, np.ones_like(t)], f, e); out = min(out, robust(z))
    return out
def plain_lens(r, t, f, e):
    """chi-square of the best lens without the Earth's motion (5 free numbers, as many as the exponential and the bell)"""
    one = np.ones_like(t); out = np.inf
    for t0, u, te in [(a, b, c) for a in {r.fit_t0_mjd, r.fit_ref_mjd} for b in (.05, .4, .9) for c in (40, 120, 350)]:
        try: k = least_squares(lambda p: level(np.c_[rise(p[1]**2 + ((t - p[0])/np.exp(p[2]))**2), one], f, e, 1.05)[1], [t0, u, np.log(te)], loss='soft_l1', f_scale=3., x_scale=[10, .2, .3], max_nfev=40)
        except Exception: continue
        out = min(out, robust(k.fun))
    return out
def grid(*a): return np.array(np.meshgrid(*a, indexing='ij')).reshape(len(a), -1).T

C = pd.read_csv(D + 'candidates.csv'); LC = pd.read_csv(D + 'lightcurves.csv'); S2 = pd.read_csv(D + 'second_survey.csv'); R = []; rows = []; U = {}
for r in C.itertuples():
    x = LC[LC.source_id == r.source_id]; k = x[x.band == 'G']; t, f = k.mjd.values, k.flux.values; e = np.hypot(k.flux_error.values, .004*f); s = lens(r, t); one = np.ones_like(t)
    c, z, _ = level(np.c_[s, one], f, e, 1.05); h, base = c; m = h*s/base; y = f/base - 1; visit = np.cumsum(np.r_[0, np.diff(t) > 1]); u = np.unique(visit); w = 1/e**2
    mean = lambda q: np.array([np.average(q[visit == i], weights=w[visit == i]) for i in u]); vt, vm, vy = mean(t), mean(m), mean(y); H = vm.max(); on = vm > .3*H; U[r.source_id] = h/base
    top = vy[on].max(); par = 5 + 2*(r.fit_piE_N != 0); mine = robust(z)
    L = np.log([8, 25, 70, 200, 600]); tg = np.unique(np.r_[vt[vm > .1*H], (vt[1:] + vt[:-1])[(vm[1:] > .1*H) | (vm[:-1] > .1*H)]/2]); other, name, npar = min((best_shape(exponential, grid(tg, L, L), t, f, e), 'exponential', 5), (best_shape(bell, grid(tg, L, L), t, f, e), 'bell', 5), (best_shape(flat_top, grid(tg, L, L, np.log([10, 60, 200])), t, f, e), 'flat top', 6)); plain = plain_lens(r, t, f, e) if par == 7 else mine; dof = mine/(len(t) - par)
    o = dict(source_id=r.source_id, status=r.status, visits=len(u), on_event=int(on.sum()), highest_visit_mag=2.5*np.log10(1 + top), highest_visit=Time(vt[on][np.argmax(vy[on])], format='mjd').iso[:7], constant=robust(level(one[:, None], f, e)[1]), points=len(t), lens=mine, lens_free=par, lens_without_earth_motion=plain, other_shape=other, other_name=name, other_free=npar, chi2_dof=dof, lens_better_by=other - mine, fair_lead=max((other - plain)/dof - (5 - npar)*np.log(len(t)), (other - mine)/dof - (par - npar)*np.log(len(t))))
    for b in ('BP', 'RP'):
        k = x[x.band == b]; e2 = np.hypot(k.flux_error, .01*k.flux.abs()).values; q, z2, V = level(np.c_[lens(r, k.mjd.values), np.ones(len(k))], k.flux.values, e2); n = q[0]/q[1]/(h/base); o[b] = n; o[b + '_err'] = abs(np.sqrt(V[0, 0])/q[1]/(h/base))*max(1, 1.4826*np.median(np.abs(z2)))
    # scan direction: on event visits, what do quiet passes along the same direction (12 deg, modulo 180) read?
    k = x[x.band == 'G']; a = k.scan_angle_deg.values; quiet = (m < .1*H) & np.isfinite(a); tested = normal = seen = 0
    for i in u[on]:
        q = np.isfinite(a) & (visit == i)
        if not q.any(): continue
        seen += 1; mid = np.degrees(np.angle(np.exp(2j*np.radians(a[q])).mean()))/2; same = quiet & (np.abs((a - mid + 90) % 180 - 90) < 12)
        if same.sum() >= 2: tested += 1; normal += np.median(y[same]) < .25*H
    ev = (m > .3*H) & np.isfinite(a); bl = k.blended.values.astype(float); o.update(angle_visits=seen, same_angle_seen_quiet=tested, and_normal=normal, blended_event=f'{int(np.nansum(bl[ev]))}/{ev.sum()}', blended_quiet=f'{int(np.nansum(bl[quiet]))}/{quiet.sum()}'); R.append(o)
R = pd.DataFrame(R); pd.set_option('display.width', 250, 'display.max_columns', 40); print(R.round(2).to_string(index=False)); R.round(3).to_csv(D + 'results.csv', index=False)
k = R[R.status != 'withdrawn']; print(f'\n{len(k)} candidates; highest visits {k.highest_visit_mag.min():.2f} to {k.highest_visit_mag.max():.2f} mag; quiet level fainter than G 19 in {(C.quiet_G[C.status != "withdrawn"] > 19).sum()}')
print('shape, fair lead of the lens over the best other shape (errors scaled to chi-square per point 1, ln(points) taken off for each extra free number, with or without the Earth\'s motion, whichever is better):', ', '.join(f'{a} {b:.1f}' for a, b in zip(k.source_id, k.fair_lead)))
print(f'colour: BP height error above 0.45 of the G height in {(k.BP_err > .45).sum()}; RP error 0.3 or less in {(k.RP_err <= .3).sum()}, of these at most {(abs(k.RP - 1)/k.RP_err)[k.RP_err <= .3].max():.1f} sigma from the G height; more than 2 sigma from it in BP or RP: {", ".join(str(a) for a in k.source_id[(abs(k.BP - 1) > 2*k.BP_err) | (abs(k.RP - 1) > 2*k.RP_err)])}')

P = pd.read_csv(D + 'published_events.csv'); F = P[P.expected_rise_mag.notna()]; few = F.visits_on_event < 3; low = F.expected_rise_mag < .3
print(f'published events among the stars: {len(P)}, {len(F)} with a published fit; fewer than three Gaia visits on the event {few.sum()}, three or more but below 0.3 mag {(low & ~few).sum()}, neither {(~low & ~few).sum()}; planted copies {P.copies_passed.sum()} of {P.copies_planted.sum()} pass')
print('\nSecond surveys: observed height divided by the height Gaia predicts (one quiet level per series)')
for s, x in S2[S2.use == 1].groupby('source_id'):
    r = C[C.source_id == s].iloc[0]; Y = []; X = []; E = []; n = x.groupby(['series', 'band']).ngroups; on = 0; kept = 0
    for i, (key, q) in enumerate(x.groupby(['series', 'band'])):
        m = lens(r, q.mjd.values)*U[s]; v = 10**(-.4*(q.mag.values - q.mag.median())); er = np.hypot(q.mag_error.values, .03 if x.survey.iloc[0] == 'DECam' else .01)*.921*v; low = np.median(v[m <= np.median(m)]); A = np.zeros((len(q), n + 1)); A[:, i] = 1; A[:, n] = m; Y.append(v/low); X.append(A); E.append(er/low); on += (m > .3*(10**(.4*R.highest_visit_mag[R.source_id == s].iloc[0]) - 1)).sum()
    Y, X, E = map(np.concatenate, (Y, X, E))
    if s == 2018521482509801600: q = x.sort_values('mjd'); m = 2.5*np.log10(1 + lens(r, q.mjd.values)*U[s]); print(f'{s} DECam VR: two points only, {q.mag.iloc[0] - q.mag.iloc[1]:.2f} mag brighter on MJD {q.mjd.iloc[1]:.0f} than on {q.mjd.iloc[0]:.0f}; Gaia fit predicts {m[1] - m[0]:.2f}'); continue
    c, z, V = level(X, Y, E); k = max(1, 1.4826*np.median(np.abs(z))); print(f'{s} {x.survey.iloc[0]} {"".join(sorted(x.band.unique()))}: {c[-1]:.2f} +- {k*np.sqrt(V[-1, -1]):.2f}, {len(x)} points, {on} of them where the Gaia curve is above 30 per cent of its highest visit')
