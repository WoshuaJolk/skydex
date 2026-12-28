"""A pilot asteroid in one night of raw VST/OmegaCAM exposures, by stacking: python vst_stack.py OBJECT FILE1 FILE2 ...
Each exposure: CCD at the predicted position, overscan removed, Gaia DR3 plate solution. The same sky patch is cut from every exposure; their median is the
fixed sky (stars, galaxies) and is subtracted; the remainders are shifted by the predicted motion and median-combined, which also rejects cosmic rays.
A peak in that stack is a source moving at the predicted rate. It is then measured in each single exposure (trail-matched centroid, Gaia solution)."""
import sys, json, numpy as np, warnings; sys.path[:0] = ['tess3i', '.']; warnings.filterwarnings('ignore')
from vst_measure import *; import decam_link
HP, PAD = 330, 170; STN = 'X11'; OUT = 'data/tess3i/vst/'
def prep(f, X, t0, var):
    h = fits.open(f); P0 = h[0].header; exp = float(P0['EXPTIME']); mjd = float(P0['MJD-OBS']) + exp / 2 / 86400; ra0, de0, mot = predict_at(X, t0, mjd); fw = max(float(P0.get('HIERARCH ESO TEL AMBI FWHM START', 1.) or 1.), .7) * 1.15 / PS; yr = Time(mjd, format='mjd').jyear; filt = P0['HIERARCH ESO INS FILT1 NAME'][0]; hit = None
    for i in range(1, len(h)):
        w = nominal(h[i].header, *var); px, py = w.all_world2pix(ra0, de0, 0); e = min(px, 2048 - px, py, 4100 - py)
        if e > -150 and (hit is None or e > hit[1]): hit = (i, float(e))
    if hit is None: return None
    i = hit[0]; d = ccd(h, i); dd, sig = background(d); S = stars(dd, sig, fw); w = nominal(h[i].header, *var); rc, dc = w.all_pix2world(1024, 2050, 0); G = gaia(round(float(rc), 3), round(float(dc), 3), 12, yr); G = G[G[:, 2] < 20.7]; sol = solve(S, G, lambda a, b: w.all_world2pix(a, b, 0), float(rc), float(dc), d.shape, search=450)
    if sol is None: return None
    gs, gg = S[sol['si']], sol['G'][sol['gj']]; c = gg[:, 3]; col = dict(r=-0.09837 + 0.08592 * c + 0.1907 * c ** 2 - 0.1701 * c ** 3 + 0.02263 * c ** 4, i=-0.293 + 0.6404 * c - 0.09609 * c ** 2 - 0.002104 * c ** 3, g=0.2199 - 0.6365 * c - 0.1548 * c ** 2 + 0.0064 * c ** 3).get(filt); k = np.isfinite(c) & (c > .5) & (c < 2.) & (gg[:, 2] > 16.5) & (gg[:, 2] < 20) & (gs[:, 2] > 0)
    zp = float(np.median(gg[k, 2] - col[k] + 2.5 * np.log10(gs[k, 2]))) if col is not None and k.sum() >= 5 else np.nan; fwm = float(np.median([np.sqrt(max((dd[int(s_[1]) - 6:int(s_[1]) + 7, int(s_[0]) - 6:int(s_[0]) + 7] > dd[int(s_[1]), int(s_[0])] / 2).sum(), 1) * 4 / np.pi) for s_ in gs[(gs[:, 3] > 40) & (gs[:, 0] > 10) & (gs[:, 0] < 2038) & (gs[:, 1] > 10) & (gs[:, 1] < 4090)][:60]] or [fw]))
    return dict(file=f.split('/')[-1], mjd=mjd, exp=exp, filt=filt, ccd=h[i].name, dd=dd, sig=sig, sol=sol, fw=fwm, zp=zp, ra0=ra0, de0=de0, mot=mot)
def cut(dd, x, y, hw):
    """(2hw+1)^2 cut centred on fractional pixel x, y; NaN outside the CCD"""
    ix, iy = int(np.floor(x)), int(np.floor(y)); out = np.full((2 * hw + 3, 2 * hw + 3), np.nan); y0, x0 = iy - hw - 1, ix - hw - 1; a, b, c, d = max(y0, 0), min(y0 + 2 * hw + 3, dd.shape[0]), max(x0, 0), min(x0 + 2 * hw + 3, dd.shape[1])
    if b > a and d > c: out[a - y0:b - y0, c - x0:d - x0] = dd[a:b, c:d]
    fx, fy = x - ix, y - iy; o = (1 - fx) * (1 - fy) * out[1:-1, 1:-1] + fx * (1 - fy) * out[1:-1, 2:] + (1 - fx) * fy * out[2:, 1:-1] + fx * fy * out[2:, 2:]; return o
if __name__ == '__main__':
    if sys.argv[1] == '--cfht': import cfht; PS = cfht.PS; prep = cfht.prep; STN = '568'; OUT = 'data/tess3i/cfht/'; del sys.argv[1]
    n = sys.argv[1]; P_ = 'results/tess_pilot_chain_%s.json' % n; ST = json.load(open(P_)); X, t0 = np.array(ST['X']), ST['t0']; files = sys.argv[2:]; _, _, s1 = decam_link.predict(X, np.array(ST['cov']), t0, float(fits.getheader(files[0])['MJD-OBS']))
    var = (1, 1); E = [e for e in (prep(f, X, t0, var) for f in files) if e]; print('object %s: %d of %d exposures solved; orbit prediction +-%.1f" (1 sigma)' % (n, len(E), len(files), s1))
    for e in E: print('   %s %s %3.0fs %s: %d Gaia stars, fit rms %.3f" %.3f", seeing %.2f", zero point %.2f' % (e['file'][6:25], e['filt'], e['exp'], e['ccd'], e['sol']['n'], *e['sol']['rms'], e['fw'] * PS, e['zp']))
    if len(E) < 3: sys.exit()
    mid = E[len(E) // 2]; ref = (mid['ra0'], mid['de0']); W = HP + PAD; A = []; off = []
    for e in E:
        x, y = [float(v[0]) for v in e['sol']['to_pix'](*ref)]; A.append(cut(e['dd'], x, y, W) / e['sig']); xa, ya = [float(v[0]) for v in e['sol']['to_pix'](e['ra0'], e['de0'])]; off.append((xa - x, ya - y)); e['refpix'] = (x, y)
    A = np.array(A); static = np.nanmedian(A, axis=0); Rm = A - static; Rm[:, static > 6] = np.nan; St = []
    for r, (ox, oy) in zip(Rm, off): St.append(cut(r, W + ox, W + oy, HP))
    St = np.array(St); nn = np.isfinite(St).sum(0); stack = np.where(nn >= max(3, len(E) - 1), np.nanmedian(St, axis=0), np.nan); tr = np.mean([np.array(e['sol']['to_pix'](e['ra0'] + e['mot'][0] * e['exp'] / 3600 / 3600 / np.cos(np.radians(e['de0'])), e['de0'] + e['mot'][1] * e['exp'] / 3600 / 3600))[:, 0] - np.array(e['sol']['to_pix'](e['ra0'], e['de0']))[:, 0] for e in E], axis=0)
    fw = np.median([e['fw'] for e in E]); s = fw / 2.355; L = np.hypot(*tr); hw = int(3 * s + L / 2) + 2; Y, Xg = np.mgrid[-hw:hw + 1, -hw:hw + 1]; tk = np.linspace(-.5, .5, max(int(L / (s / 2)) + 1, 1)); K = sum(np.exp(-((Xg - t * tr[0]) ** 2 + (Y - t * tr[1]) ** 2) / (2 * s * s)) for t in tk); K /= K.sum()
    z = np.nan_to_num(stack); mf = ndi.correlate(z, K, mode='constant'); good = ndi.correlate(np.isfinite(stack).astype(float), K, mode='constant') > .95; ns = 1.4826 * np.median(np.abs(mf[good] - np.median(mf[good]))); mf = np.where(good, mf / ns, 0); pk = (mf == ndi.maximum_filter(mf, int(3 * fw) | 1)) & (mf > 4.)
    P = sorted([(float(mf[y, x]), (x - HP) * PS, (y - HP) * PS, x, y) for y, x in zip(*np.nonzero(pk))], reverse=True); print('stack of %d exposures on the predicted motion (trail %.1f", patch +-%.0f"): %d peaks above 4 sigma; noise check: most negative %.1f sigma' % (len(E), L * PS, HP * PS, len(P), mf.min()))
    for p in P[:6]: print('      S/N %.1f at %+.1f" %+.1f" (x, y) from the prediction' % p[:3])
    np.save(OUT + 'stack_%s_%s.npy' % (n, E[0]['file'][6:16]), stack.astype('f4'))
    if P:   # measure the strongest peak in the stack itself: one position for the night, at the middle exposure's time
        top = P[0]; sgs = 1.4826 * np.nanmedian(np.abs(stack - np.nanmedian(stack))); c = centroid(z, sgs, top[3], top[4], fw, tuple(tr)); e = mid; k = E.index(mid)
        if c is not None:
            x0, y0 = e['refpix'][0] + off[k][0] + c[0] - HP, e['refpix'][1] + off[k][1] + c[1] - HP; ra, de = e['sol']['to_sky'](x0, y0); r2, d2 = e['sol']['to_sky'](x0 + 1, y0); r3, d3 = e['sol']['to_sky'](x0, y0 + 1); cd = np.cos(np.radians(de[0])); J = np.array([[(r2[0] - ra[0]) * cd, (r3[0] - ra[0]) * cd], [d2[0] - de[0], d3[0] - de[0]]]) * 3600
            eE, eN = np.hypot(np.hypot(J[0, 0] * c[4], J[0, 1] * c[5]), .05), np.hypot(np.hypot(J[1, 0] * c[4], J[1, 1] * c[5]), .05); mag = np.median([q['zp'] for q in E]) - 2.5 * np.log10(max(c[2] * np.median([q['sig'] for q in E]), 1e-9)); dE, dN = (ra[0] - e['ra0']) * cd * 3600, (de[0] - e['de0']) * 3600
            near = np.hypot(dE, dN) < 3.5 * s1 + 2; clear = top[0] >= 5 and near and (len(P) < 2 or P[1][0] < top[0] - .7)
            print('strongest peak measured in the stack: MJD %.5f %s  RA %.6f Dec %.6f  +-%.2f" %.2f"  mag %.2f  S/N %.1f (aperture)  offset from prediction E %+.2f" N %+.2f"  -> %s' % (e['mjd'], e['filt'], ra[0], de[0], eE, eN, mag, c[3], dE, dN, 'PROBABLE: strongest peak, at the predicted place' if clear else 'not convincing'))
            if clear and (top[0] < 6 or True):
                ST['vst'] = [o for o in ST.get('vst', []) if o['file'] != 'stack ' + e['file']] + [dict(mjd=e['mjd'], filt=e['filt'], file='stack ' + e['file'], ccd=e['ccd'], stn=STN, exptime=e['exp'], nstack=len(E), ra=float(ra[0]), dec=float(de[0]), mag=float(mag), snr=float(top[0]), stack=True, second_peak=P[1][0] if len(P) > 1 else 0., off=[float(dE), float(dN)], gaia=dict(ra=float(ra[0]), dec=float(de[0]), rmsRA=float(eE), rmsDec=float(eN), nstars=e['sol']['n'], fit_rms=e['sol']['rms'], snr=float(top[0]), fwhm=e['fw'] * PS, trail_arcsec=float(L * PS)))]; json.dump(ST, open(P_, 'w'), indent=1)
    if not P or P[0][0] < 6 or (len(P) > 1 and P[1][0] > .75 * P[0][0]): print('not bright enough to measure in single exposures'); sys.exit()
    top = P[0]; dxp, dyp = top[3] - HP, top[4] - HP; new = []; print('MOVING SOURCE: S/N %.1f in the stack, %.1f" from the prediction; next peak %.1f. Single exposures:' % (top[0], np.hypot(top[1], top[2]), P[1][0] if len(P) > 1 else 0))
    for e, (ox, oy) in zip(E, off):
        x0, y0 = e['refpix'][0] + ox + dxp, e['refpix'][1] + oy + dyp; c = centroid(e['dd'], e['sig'], x0, y0, e['fw'], tuple(tr))
        if c is None or c[3] < 3 or np.hypot(c[0] - x0, c[1] - y0) > 1.5 * e['fw']: print('   %s: not measurable alone (%s)' % (e['file'][6:25], 'S/N %.1f, moved %.1f px' % (c[3], np.hypot(c[0] - x0, c[1] - y0)) if c else 'edge')); continue
        ra, de = e['sol']['to_sky'](c[0], c[1]); r2, d2 = e['sol']['to_sky'](c[0] + 1, c[1]); r3, d3 = e['sol']['to_sky'](c[0], c[1] + 1); cd = np.cos(np.radians(de[0])); J = np.array([[(r2[0] - ra[0]) * cd, (r3[0] - ra[0]) * cd], [d2[0] - de[0], d3[0] - de[0]]]) * 3600; eE, eN = np.hypot(np.hypot(J[0, 0] * c[4], J[0, 1] * c[5]), .04), np.hypot(np.hypot(J[1, 0] * c[4], J[1, 1] * c[5]), .04); mag = e['zp'] - 2.5 * np.log10(max(c[2], 1e-9))
        print('   MJD %.5f %s  RA %.6f Dec %.6f  +-%.2f" %.2f"  mag %.2f  S/N %.1f  offset from prediction E %+.2f" N %+.2f"' % (e['mjd'], e['filt'], ra[0], de[0], eE, eN, mag, c[3], (ra[0] - e['ra0']) * cd * 3600, (de[0] - e['de0']) * 3600))
        new.append(dict(mjd=e['mjd'], filt=e['filt'], file=e['file'], ccd=e['ccd'], stn=STN, exptime=e['exp'], ra=float(ra[0]), dec=float(de[0]), x=float(c[0]), y=float(c[1]), mag=float(mag), snr=float(c[3]), stack_snr=top[0], gaia=dict(ra=float(ra[0]), dec=float(de[0]), rmsRA=float(eE), rmsDec=float(eN), nstars=e['sol']['n'], fit_rms=e['sol']['rms'], snr=float(c[3]), fwhm=e['fw'] * PS, trail_arcsec=float(L * PS))))
    ST = json.load(open(P_)); ST['vst'] = [o for o in ST.get('vst', []) if o['file'] not in {x['file'] for x in new}] + new; json.dump(ST, open(P_, 'w'), indent=1)
