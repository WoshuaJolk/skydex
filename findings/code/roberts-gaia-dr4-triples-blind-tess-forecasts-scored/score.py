"""Score Roberts' blind TESS Sector 110-111 eclipse-timing forecasts (doi:10.5281/zenodo.25456074, v3).
For each system: time every sector with a template shift (as in his etv.py; template from the past sectors only,
with a free depth scale so FFI cutouts and pipeline light curves can share it), fit c0 + c1*E to the PAST sectors
with his light-travel-time term A*shape(t) held fixed (his fixed_A_s, Gaia DR4 elements), and compare the new
sectors' measured offset from that line with his predicted_offset_s.  Null model: c0 + c1*E fitted with A = 0.
usage: python score.py <rv2 dir> <data dir> <out dir>"""
import os, sys, glob, zipfile, io, json, numpy as np, pandas as pd
from astropy.io import fits
R, D, O = sys.argv[1:4]; os.makedirs(O, exist_ok=True)
J2017_5 = 2457936.875
def kepler_nu(t, P, e, Tp):
    M = 2*np.pi*((t-Tp)/P % 1.0); E = M.copy()
    for _ in range(50): E = E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
def lt_shape(t, P, e, w, Tp):
    nu = kepler_nu(t, P, e, Tp); return (1-e**2)/(1+e*np.cos(nu))*np.sin(nu+w)
b = pd.read_csv(f'{R}/blind_110_111.csv', dtype={'source_id': str})
m = pd.read_csv(f'{R}/past_lcs.csv', dtype={'source_id': str})
c = pd.read_csv(f'{R}/candidate_catalogue_520_v3.csv', dtype={'source_id': str}, low_memory=False).set_index('source_id')
V = pd.read_csv(f'{R}/cht_vetted.csv.gz', dtype={'source_id': str}).drop_duplicates('source_id').set_index('source_id')
def read_lc(p, col):
    with fits.open(p) as h:
        d = h[1].data; t = np.asarray(d['TIME'], float); f = np.asarray(d[col], float)
        q = np.asarray(d['QUALITY']) if 'QUALITY' in d.names else np.zeros(len(t), int)
    k = np.isfinite(t) & np.isfinite(f) & (q == 0) & (f > 0)
    return t[k] + 2457000, f[k] / np.nanmedian(f[k])
def read_cut(p):
    z = zipfile.ZipFile(p); n = [x for x in z.namelist() if x.endswith('.fits')][0]
    with fits.open(io.BytesIO(z.read(n))) as h:
        d = h[1].data; t = d['TIME']; fl = d['FLUX']; q = d['QUALITY']
        ny, nx = fl.shape[1:]; yy, xx = np.mgrid[:ny, :nx]; r = np.hypot(yy-ny//2, xx-nx//2)
        bg = np.nanmedian(fl[:, r > 4], axis=1); ap = np.nansum(fl[:, r <= 1.5]-bg[:, None], axis=1)
    k = np.isfinite(t) & np.isfinite(ap) & (q == 0) & (ap > 0)
    return t[k] + 2457000, ap[k] / np.nanmedian(ap[k])
def template(ph, f, nb=200):
    bb = np.floor(ph*nb).astype(int) % nb
    med = np.array([np.nanmedian(f[bb == i]) if np.any(bb == i) else np.nan for i in range(nb)])
    x = (np.arange(nb)+0.5)/nb; ok = np.isfinite(med)
    return lambda p: np.interp(p % 1, np.r_[x[ok]-1, x[ok], x[ok]+1], np.r_[med[ok], med[ok], med[ok]])
def shift(t, f, tpl, P, T0, maxshift=0.02):
    p0 = ((t-T0)/P) % 1; S = np.linspace(-maxshift, maxshift, 401); chi = []
    for s in S:
        g = tpl(p0-s); X = np.c_[np.ones_like(g), g-1]; cf, *_ = np.linalg.lstsq(X, f, rcond=None); chi.append(np.sum((f-X@cf)**2))
    chi = np.array(chi); k = np.argmin(chi)
    if not 0 < k < len(S)-1: return np.nan, np.nan
    a, bq, cc = chi[k-1], chi[k], chi[k+1]; ds = S[1]-S[0]; s = S[k]+0.5*(a-cc)/(a-2*bq+cc)*ds
    curv = (a-2*bq+cc)/ds**2; sig2 = bq/len(f)
    return s*P, (np.sqrt(2*sig2/curv)*P if curv > 0 else np.nan)
rows, fits_ = [], []
for sid, g in b.groupby('source_id'):
    cr = c.loc[sid]; vr = V.loc[sid]; P = cr.P_eclipse_d; A = cr.fixed_A_s/86400
    Pout, e, w, Tp = vr.period, vr.eccentricity, np.radians(vr.arg_periastron), J2017_5+vr.t_periastron
    secs = []
    for _, r in m[m.source_id == sid].iterrows():
        p = os.path.join(D, 'lc', sid, r.mast_uri.split('/')[-1])
        if not os.path.exists(p): continue
        try: t, f = read_lc(p, r.flux_column)
        except Exception: continue
        if len(t) > 200: secs.append(('past', int(r.sector), r['product'], t, f))
    for s in sorted(g.sector.unique()):
        p = os.path.join(D, 'cut', f'{sid}_s{s}.zip')
        if os.path.exists(p):
            try: t, f = read_cut(p); secs.append(('new', int(s), 'tesscut', t, f))
            except Exception: pass
    past = [x for x in secs if x[0] == 'past']; new = [x for x in secs if x[0] == 'new']
    if len(past) < 3 or not new: fits_.append(dict(source_id=sid, TIC=int(cr.TIC), note=f'{len(past)} past, {len(new)} new sectors')); continue
    T0 = past[0][3][0]
    tpl = template(np.concatenate([((x[3]-T0)/P) % 1 for x in past]), np.concatenate([x[4] for x in past]))
    tm = []
    for kind, s, prod, t, f in secs:
        oc, er = shift(t, f, tpl, P, T0); tm.append(dict(kind=kind, sector=s, product=prod, tmid=t.mean(), oc_s=oc*86400, err_s=er*86400, n=len(t)))
    T = pd.DataFrame(tm).dropna(); T = T.sort_values('tmid').drop_duplicates(['kind', 'sector'])
    pa = T[T.kind == 'past']; nw = T[T.kind == 'new']
    if len(pa) < 3 or nw.empty: continue
    E = lambda x: (x-T0)/P
    W = 1/pa.err_s.values**2
    def lin(y):
        X = np.c_[np.ones(len(pa)), E(pa.tmid.values)]; cv = np.linalg.inv(X.T@(X*W[:, None])); cf = cv@X.T@(y*W)
        chi = np.sum(W*(y-X@cf)**2); return cf, cv, chi
    yl = A*86400*lt_shape(pa.tmid.values, Pout, e, w, Tp)
    cf, cv, chi = lin(pa.oc_s.values-yl)              # his model, A fixed
    cf0, cv0, chi0 = lin(pa.oc_s.values)              # null, A = 0
    dof = len(pa)-2; sc = np.sqrt(max(1, chi/dof)) if dof > 0 else 1.0
    # free-A refit (checks that our timings reproduce his amplitude)
    X3 = np.c_[np.ones(len(pa)), E(pa.tmid.values), lt_shape(pa.tmid.values, Pout, e, w, Tp)]
    try: c3 = np.linalg.solve(X3.T@(X3*W[:, None]), X3.T@(pa.oc_s.values*W)); A_free = c3[2]
    except Exception: A_free = np.nan
    fits_.append(dict(source_id=sid, TIC=int(cr.TIC), n_past=len(pa), chi2_fixedA=chi, chi2_null=chi0, dof=dof, err_scale=sc, A_fixed_s=cr.fixed_A_s, A_free_s=A_free))
    for _, r in nw.iterrows():
        x = np.r_[1, E(r.tmid)]
        line = x@cf; line_err = np.sqrt(x@cv@x)*sc; line0 = x@cf0; line0_err = np.sqrt(x@cv0@x)*np.sqrt(max(1, chi0/dof))
        f = g[g.sector == r.sector].iloc[0]
        meas = r.oc_s-line                               # measured light-time offset
        pred_here = A*86400*lt_shape(np.array([r.tmid]), Pout, e, w, Tp)[0]
        err = np.sqrt((r.err_s*sc)**2+line_err**2)
        rows.append(dict(source_id=sid, TIC=int(cr.TIC), sector=int(r.sector), tmid=r.tmid, n=int(r.n), meas_offset_s=meas, meas_err_s=err,
                         roberts_pred_s=f.predicted_offset_s, roberts_pred_err_s=f.predicted_offset_err_s, pred_at_tmid_s=pred_here,
                         z_roberts=(meas-f.predicted_offset_s)/np.hypot(err, f.predicted_offset_err_s),
                         null_resid_s=r.oc_s-line0, null_err_s=np.sqrt((r.err_s*np.sqrt(max(1, chi0/dof)))**2+line0_err**2),
                         detect_sigma=f.detect_sigma, A_s=cr.fixed_A_s, G=f.G, P_eclipse_d=P))
    print(sid, cr.TIC, len(pa), 'past;', [(int(r.sector), round(r.oc_s - (np.r_[1, E(r.tmid)]@cf), 1)) for _, r in nw.iterrows()], flush=True)
S = pd.DataFrame(rows); F = pd.DataFrame(fits_)
S.to_csv(f'{O}/scores.csv', index=False); F.to_csv(f'{O}/fits.csv', index=False)
print(len(S), 'sector forecasts scored for', S.source_id.nunique(), 'systems')
