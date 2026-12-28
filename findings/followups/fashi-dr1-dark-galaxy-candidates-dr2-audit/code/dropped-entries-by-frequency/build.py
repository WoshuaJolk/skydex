"""FASHI DR1 entries that DR2 no longer lists, by catalogue frequency. Rebuilds every table from the public catalogues.

python build.py DR1_Table2.csv DR2_Table2.csv monaci_dgc_ids.csv OUT [folder with galaxy redshifts: *.csv with ra,dec,z]
Sources of the inputs: README.md. Everything random uses a fixed seed."""
import sys, glob, json
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
from lines import C, F0, STEP, LO, NB, hist, find

def xyz(ra, dec):
    r, d = np.radians(np.asarray(ra, float)), np.radians(np.asarray(dec, float)); return np.c_[np.cos(d)*np.cos(r), np.cos(d)*np.sin(r), np.sin(d)]
chord = lambda arcmin: 2*np.sin(np.radians(arcmin/60)/2)
def match(tree, V, x, v, arcmin, kms):
    return np.array([bool(n) and np.abs(V[n]-w).min() <= kms for n, w in zip(tree.query_ball_point(x, chord(arcmin)), v)])

if __name__ == '__main__':
    f1, f2, fm, out = sys.argv[1:5]; zdir = sys.argv[5] if len(sys.argv) > 5 else None
    d = pd.read_csv(f1, skiprows=[1]); d.columns = d.columns.str.strip()
    e = pd.read_csv(f2, usecols=['ra', 'dec', 'v_opt', 'freq'])
    x, v = xyz(d.ra, d.dec), d.cz.values; T2 = cKDTree(xyz(e.ra, e.dec)); V2 = e.v_opt.values
    print('DR1', len(d), 'DR2', len(e), '| largest difference between listed frequency and 1420.40575/(1+cz/c), MHz: DR1 %.4f DR2 %.4f' % (np.abs(d.freq-F0/(1+d.cz/C)).max(), np.abs(e.freq-F0/(1+e.v_opt/C)).max()))
    d['kept'] = match(T2, V2, x, v, 3, 150.)                     # the parent entry's rule
    d['near'] = ~d.kept & match(T2, V2, x, v, 6, 300.)           # a DR2 source a little further away
    d['strip'] = (d.dec.between(30.4, 31.4) & d.ra.between(210, 236)) | (d.dec.between(-5.6, -4.8) & (d.ra < 26)) | (d.dec.between(34.7, 35.1) & d.ra.between(336, 349))   # hole in DR2, two clock-fault strips
    d['cand'] = d.ID_FASHI.isin(pd.read_csv(fm).ID_FASHI); f = d.freq.values
    R = dict(dr1=len(d), dr2=len(e), dropped=int((~d.kept).sum()), cand_missing=int((d.cand & ~d.kept).sum()), cand_returned=int((d.cand & d.kept).sum()))
    if zdir:
        G = pd.concat([pd.read_csv(q, usecols=['ra', 'dec', 'z'], dtype='float64') for q in sorted(glob.glob(zdir+'/*.csv'))]).drop_duplicates(['ra', 'dec']); tz = cKDTree(xyz(G.ra, G.dec)); gv = G.z.values*C
        d['zcov'] = tz.query_ball_point(x, chord(60), return_length=True) >= 60; d['gal'] = match(tz, gv, x, v, 3, 100.); R['redshifts'] = len(G)
        d['gal_moved'] = match(tz, gv, xyz(d.ra, d.dec+.5), v, 3, 100.)
    else: d['zcov'] = d['gal'] = d['gal_moved'] = False
    drop = (~d.kept & ~d.cand).values; kept = (d.kept & ~d.cand).values
    strict = drop & (~d.near & ~d.strip).values
    # smooth chance to be dropped: logistic regression on signal-to-noise ratio, width, flux and frequency (cubic over 114 MHz: far too smooth to follow a pile-up)
    u = np.c_[np.log10(d.SNR.clip(lower=1)), np.log10(d.W_50.clip(lower=5)), np.log10(d.S_sum.clip(lower=10)), (f-1362)/57]; u[:, :3] = (u[:, :3]-u[:, :3].mean(0))/u[:, :3].std(0); s, w, g, t = u.clip(-4, 4).T
    X = np.c_[np.ones(len(d)), s, s**2, s**3, w, w**2, g, g**2, s*w, s*g, w*g, t, t**2, t**3, s*t, w*t]
    def fit(y, m):
        b = np.zeros(X.shape[1]); b[0] = -3
        for _ in range(60): p = 1/(1+np.exp(-np.clip(X[m]@b, -30, 30))); D = np.linalg.solve(X[m].T@(X[m]*(p*(1-p))[:, None])+1e-3*np.eye(len(b)), X[m].T@(y[m]-p)-1e-3*b); b += np.clip(D, -1, 1)
        return 1/(1+np.exp(-np.clip(X@b, -30, 30)))
    P = {'all': fit(drop, drop | kept), 'strict': fit(strict, strict | kept)}
    H = pd.DataFrame(dict(mhz=np.round(LO+STEP*np.arange(NB), 2), kept=hist(f[kept]), kept_z_galaxy=hist(f[kept & d.zcov & d.gal]), kept_z_none=hist(f[kept & d.zcov & ~d.gal]), chance_all=np.round(hist(f[drop | kept], P['all'][drop | kept]), 4), chance_strict=np.round(hist(f[strict | kept], P['strict'][strict | kept]), 4)))
    if zdir:
        xe, ve = xyz(e.ra, e.dec), e.v_opt.values; T1 = cKDTree(x); new = ~match(T1, v, xe, ve, 3, 150.); cov = tz.query_ball_point(xe, chord(60), return_length=True) >= 60; ge = match(tz, gv, xe, ve, 3, 100.)
        for n, m in (('dr2_new_galaxy', new & cov & ge), ('dr2_new_none', new & cov & ~ge)): H[n] = hist(e.freq.values[m])
    H.to_csv(out+'/kept_by_frequency.csv', index=False)
    q = d[~d.kept]; pd.DataFrame(dict(id=q.ID_FASHI, name=q.Name, ra=q.ra, dec=q.dec, cz=q.cz, freq_mhz=q.freq, w50=q.W_50, snr=q.SNR, flux=q.S_sum, monaci=q.cand.astype(int), dr2_within_6arcmin_300kms=q.near.astype(int), strip=q.strip.astype(int), redshift_coverage=q.zcov.astype(int), galaxy_at_velocity=q.gal.astype(int))).to_csv(out+'/dropped.csv', index=False)
    pd.DataFrame(d[d.cand & d.kept][['ID_FASHI', 'Name', 'cz', 'freq']]).to_csv(out+'/returned_candidates.csv', index=False)
    # false alarms of the search: (a) labels drawn from the smooth chance, (b) sets of kept entries matched in signal, width, flux and rough frequency (none used twice)
    rng = np.random.default_rng(1); pool = np.where(kept)[0]; R['null'] = {}
    for tag, lab in (('all', drop), ('strict', strict)):
        m = lab | kept; ch = hist(f[m], P[tag][m]); L = find(hist(f[lab]), ch); print(tag, 'chance model: predicted %.0f dropped %d' % (P[tag][m].sum(), lab.sum())); print('\n'.join('  %.2f seen %d expected %.1f p %.1e' % w for w in L))
        A = [find(hist(f[m & (rng.random(len(d)) < P[tag])]), ch) for _ in range(2000)]
        z = np.c_[u[:, :3], f/15.]; src = np.where(lab)[0]; nn = pool[cKDTree(z[pool]).query(z[src], k=60)[1]]; BB = []; ck = hist(f[kept], P[tag][kept])
        for _ in range(500):
            used = set(); o = []
            for i in rng.permutation(len(src)):
                c = nn[i][rng.permutation(60)]; j = next((k for k in c if k not in used), c[0]); used.add(j); o.append(j)
            BB.append(find(hist(f[o]), ck))
        for n, Q in (('drawn_labels', A), ('matched_kept_entries', BB)):
            R['null'][tag+'_'+n] = dict(sets=len(Q), false_per_set=np.mean([len(k) for k in Q]), most=max(len(k) for k in Q), smallest_p=min([w[3] for k in Q for w in k], default=1.)); print(tag, n, R['null'][tag+'_'+n], [(w[0], w[1], round(w[2], 1)) for k in Q for w in k][:12])
    if zdir:
        R['chance_galaxy_at_moved_place'] = float(d.gal_moved[d.zcov].mean())
        # how often do kept entries like the dropped ones at the seven frequencies have a galaxy? 20 nearest in signal, width, flux and frequency each
        on = strict & d.zcov.values & (np.abs(f[:, None]-np.array([1323.6, 1328.65, 1346.55, 1375.0, 1398.0, 1402.1, 1415.2])).min(1) <= .2+1e-6); pz = np.where(kept & d.zcov.values)[0]
        z = np.c_[u[:, :3], f/15.]; al = pz[cKDTree(z[pz]).query(z[on], k=20)[1]]; R['with_galaxy'] = dict(dropped_at_the_seven=int(d.gal[on].sum()), of=int(on.sum()), share_of_similar_kept=float(d.gal.values[al].mean()))
    json.dump(R, open(out+'/build.json', 'w'), indent=1); print(json.dumps(R))
