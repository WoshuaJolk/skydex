"""Stack LONEOS cutouts at the predicted moving place of the 2004 object. Fixed stars removed with each night's own median sky."""
import json, os, io, time, urllib.parse, urllib.request, csv, warnings, truststore; truststore.inject_into_ssl(); warnings.filterwarnings('ignore')
from nbody import *
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import median_filter, gaussian_filter, map_coordinates, maximum_filter
z = np.load('results/orbit2004.npz'); X, cov, t0 = z['X'], z['cov'], float(z['t0']); L = json.load(open('data/loneos/list.json')); HALFPIX = 130
def gaia(ra, de):
    """reference stars: Pan-STARRS DR2 mean positions (epoch ~2012, no proper motion), r magnitude"""
    p = 'data/loneos/ps1f_%.3f.csv' % ra
    if not os.path.exists(p):
        u = 'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?' + urllib.parse.urlencode({'ra': ra, 'dec': de, 'radius': .7, 'nDetections.gt': 5, 'rMeanPSFMag.lt': 18.5, 'rMeanPSFMag.gt': 5, 'pagesize': 50000, 'columns': '[raMean,decMean,rMeanPSFMag,rMeanKronMag]'}, safe='[],')
        t = urllib.request.urlopen(u, timeout=280).read(); assert t.count(b'\n') > 20, t[:300]; open(p, 'wb').write(t)
    return np.array([[float(r['raMean']), float(r['decMean']), 0, 0, float(r['rMeanPSFMag'])] for r in csv.DictReader(open(p)) if abs(float(r['rMeanPSFMag']) - float(r['rMeanKronMag'])) < .15])
out = {}
for night in (53092, 53111, 53140):
    E_ = [o for o in L if int(o['mjd_start']) == night]; ims = []; mid = np.mean([o['mjd_start'] for o in E_]); ra0, de0, S0, r0, _ = where(X, cov, t0, mid, b'699'); G = gaia(ra0, de0); print('\nnight', night, 'reference stars', len(G))
    for o in E_:
        p = 'data/loneos/c_' + o['product_id'].split(':')[-1] + '.fits'
        if not os.path.exists(p):
            for _ in range(5):
                try: t = urllib.request.urlopen(o['cutout_url'].replace('size=12.60arcmin', 'size=48arcmin'), timeout=280).read(); break
                except Exception as e: print('  retry', o['product_id'].split(':')[-1], e); time.sleep(12)
            else: continue
            open(p, 'wb').write(t)
        h = fits.open(p); q = next(x for x in h if x.data is not None); a = q.data.astype(float); w = WCS(q.header); bg = median_filter(a, 25); a = a - bg; sd = 1.4826 * np.median(np.abs(a - np.median(a))); x, y = w.all_world2pix(G[:, 0], G[:, 1], 0); s2 = gaussian_filter(a, 1.); s0 = 1.4826 * np.median(np.abs(s2 - np.median(s2))); pk = np.argwhere((s2 == maximum_filter(s2, 7)) & (s2 > 8 * s0))[:, ::-1]; pk = pk[np.argsort([-s2[v, u] for u, v in pk])][:1500]
        br = G[:, 4] < 16.5; H, xe, ye = np.histogram2d((pk[:, None, 0] - x[br][None]).ravel(), (pk[:, None, 1] - y[br][None]).ravel(), bins=np.arange(-500, 501, 2)); H = H + np.roll(H, 1, 0) + np.roll(H, 1, 1) + np.roll(np.roll(H, 1, 0), 1, 1); kx, ky = np.unravel_index(H.argmax(), H.shape); off = np.array([xe[kx], ye[ky]]); sig = (H.max() - H.mean()) / H.std()
        m0 = o['mjd_start'] + 22.5 / 86400; r_ = where(X, cov, t0, m0, b'699'); u0, v0 = w.all_world2pix(r_[0], r_[1], 0); u0, v0 = int(u0 + off[0]) - 300, int(v0 + off[1]) - 300; full = a.shape; u0, v0 = max(u0, 0), max(v0, 0); a = a[v0:v0 + 600, u0:u0 + 600]
        if min(a.shape) < 200 or sig < 15: print('  ', o['product_id'].split(':')[-1], full, 'not solved or object off the frame: offset', off, '%.0f sigma' % sig, a.shape); continue
        off = off - [u0, v0]; x, y = x + off[0], y + off[1]; ok = (x > 12) & (y > 12) & (x < a.shape[1] - 13) & (y < a.shape[0] - 13); st = []
        for i in np.flatnonzero(ok & (G[:, 4] > 13.5) & (G[:, 4] < 17.5)):
            cx, cy = x[i], y[i]
            if np.sum((np.hypot(x - cx, y - cy) < 8)) > 1: continue
            for _ in range(4):
                xi, yi = int(round(cx)), int(round(cy)); s = a[yi - 4:yi + 5, xi - 4:xi + 5]; gy, gx = np.mgrid[yi - 4:yi + 5, xi - 4:xi + 5]; k = np.exp(-((gx - cx) ** 2 + (gy - cy) ** 2) / 8.); t = (np.clip(s, 0, None) * k).sum()
                if t <= 0 or s.shape != (9, 9): break
                cx, cy = 2 * (np.clip(s, 0, None) * k * gx).sum() / t - cx, 2 * (np.clip(s, 0, None) * k * gy).sum() / t - cy
                if not (12 < cx < a.shape[1] - 13 and 12 < cy < a.shape[0] - 13): break
            st.append((x[i], y[i], cx - x[i], cy - y[i], a[max(0, yi - 4):yi + 5, max(0, xi - 4):xi + 5].sum(), G[i, 4], s))
        st = [s for s in st if np.hypot(s[2], s[3]) < 6 and s[4] > 20 * sd]; Q = np.array([s[:6] for s in st]); px = 3600 * np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))
        B = np.c_[np.ones(len(Q)), Q[:, 0] - 300, Q[:, 1] - 300]; g = np.ones(len(Q), bool)
        for _ in range(4): cxf, cyf = np.linalg.lstsq(B[g], Q[g, 2], rcond=None)[0], np.linalg.lstsq(B[g], Q[g, 3], rcond=None)[0]; rs = np.hypot(Q[:, 2] - B @ cxf, Q[:, 3] - B @ cyf); g = rs < 2.5 * np.median(rs) + .05
        zp = np.median(Q[g, 5] + 2.5 * np.log10(Q[g, 4])); psf = np.median([s[6] / s[4] for s, k in zip(st, g) if k], 0); fw = 2 * np.sqrt((psf > psf.max() / 2).sum() / np.pi) * px
        m = o['mjd_start'] + 22.5 / 86400; ra, de, S, r, _ = where(X, cov, t0, m, b'699')
        def pos(R, D, w=w, cxf=cxf, cyf=cyf, off=off): x, y = w.all_world2pix(R, D, 0); x, y = x + off[0], y + off[1]; b = np.array([np.ones_like(x), x - 300, y - 300]); return x + np.tensordot(cxf, b, 1), y + np.tensordot(cyf, b, 1)
        ims.append(dict(a=a, sd=sd, pos=pos, zp=zp, m=m, ra=ra, de=de, px=px, fw=fw)); print('  offset %.0f %.0f px (%.0f sigma), object at pixel %.0f %.0f |' % (*off, sig, *pos(np.array(ra), np.array(de))), '%s %s scale %.2f"/px stars %d wcs shift %.1f %.1f px, scatter %.2f" fwhm %.1f" zero %.2f sky noise -> 5 sigma mag %.1f' % (o['product_id'].split(':')[-1], a.shape, px, g.sum(), np.median(Q[g, 2]), np.median(Q[g, 3]), np.median(rs[g]) * px, fw, zp, zp - 2.5 * np.log10(5 * sd * np.sqrt(4 * np.pi * (fw / px / 2.355) ** 2))))
    if len(ims) < 2: print('  fewer than 2 usable frames'); continue
    px = 2.; n = 121; oy, ox = np.mgrid[-n:n + 1, -n:n + 1] * px; c = np.cos(np.radians(de0)); zr = 25.
    samp = lambda i, R, D: map_coordinates(i['a'], i['pos'](R, D)[::-1], order=1, mode='constant', cval=np.nan) * 10 ** (.4 * (zr - i['zp'])) * (px / i['px']) ** 2
    fixed = np.array([samp(i, ra0 - ox / 3600 / c, de0 + oy / 3600) for i in ims]); sky = np.nanmedian(fixed, 0); noise = 1.4826 * np.nanmedian(np.abs(fixed - sky), 0); mask = sky > 6 * np.nanmedian(noise)
    skyat = lambda i, R, D, a_: map_coordinates(np.where(np.isfinite(a_), a_, 0), [((D - de0) * 3600 / px + n), (-(R - ra0) * 3600 * c / px + n)], order=1, mode='constant', cval=np.nan)
    mov = []
    for i in ims: R, D = i['ra'] - ox / 3600 / c, i['de'] + oy / 3600; v = samp(i, R, D) - skyat(i, R, D, sky); v[skyat(i, R, D, mask.astype(float)) > .3] = np.nan; mov.append(v)
    mov = np.array(mov); W = np.isfinite(mov); s1 = np.median([1.4826 * np.nanmedian(np.abs(v)) for v in mov]); mov = np.where(np.abs(mov) > 60 * s1, np.nan, mov); fwp = np.median([i['fw'] for i in ims]) / px / 2.355; f0 = lambda v: np.where(np.isfinite(v), v, 0)
    kk = lambda im, w: gaussian_filter(im, fwp) / np.maximum(gaussian_filter(w, fwp), .3); per = [kk(f0(v), np.isfinite(v).astype(float)) for v in mov]
    fs = np.array([1.4826 * np.nanmedian(np.abs(v - np.nanmedian(v))) for v in mov]); wt = (1 / fs ** 2)[:, None, None]; W = np.isfinite(mov)
    print('  relative weights', (wt.ravel() / wt.max()).round(2)); st_ = np.nansum(mov * wt, 0) / np.maximum((W * wt).sum(0), 1e-30); st_[W.sum(0) < 2] = np.nan; F = kk(f0(st_), np.isfinite(st_).astype(float)); F[~np.isfinite(st_)] = np.nan; inner = np.hypot(ox, oy) < 200; good = F[inner & (np.hypot(ox, oy) > 15)]; good = good[np.isfinite(good)]; sg = 1.4826 * np.median(np.abs(good - np.median(good))); SN = (F - np.median(good)) / sg
    lim = 4. if night < 53140 else 3 * np.sqrt(np.linalg.eigvalsh(S0)[1]); near = np.where(np.hypot(ox, oy) <= lim, SN, -99); j = np.unravel_index(np.nanargmax(near), near.shape); fl = F[j] * 4 * np.pi * fwp ** 2
    rng = np.random.default_rng(1); T = []
    for _ in range(4000):
        a, b = rng.uniform(-180, 180, 2)
        if np.hypot(a, b) < 25 or np.hypot(a, b) > 190: continue
        v = SN[np.hypot(ox - a, oy - b) <= lim]
        if np.isfinite(v).mean() > .7: T.append(np.nanmax(v))
    T = np.array(T); print('  STACK of %d: at the prediction S/N %.1f, peak at %+.0f %+.0f" (E,N), about mag %.1f; exposures used there %d; per exposure S/N %s' % (len(ims), SN[j], -(-ox[j]), oy[j], zr - 2.5 * np.log10(max(fl, 1e-9)), W[:, j[0], j[1]].sum(), [round(float((p[j] - np.median(p[inner])) / (1.4826 * np.median(np.abs(p[inner] - np.median(p[inner]))))), 1) for p in per]))
    print('  random places: 50/99%% best S/N %.1f %.1f; share as strong %.4f of %d | fixed-sky source there: %.1f sigma' % (*np.percentile(T, [50, 99]), (T >= SN[j]).mean(), len(T), sky[j] / np.nanmedian(noise)))
    # what a mag 19.5 object would show: planted at random places in the moving frames before stacking
    g_ = np.exp(-(ox ** 2 + oy ** 2) / (2 * (fwp * px) ** 2)); g_ *= 10 ** (.4 * (zr - 19.5)) / g_.sum(); rec = []
    for _ in range(300):
        a, b = rng.integers(-80, 81, 2)
        if np.hypot(a, b) < 12 or not np.isfinite(st_[n + b, n + a]): continue
        q = np.roll(np.roll(g_, b, 0), a, 1); H = st_ + q; v = kk(f0(H), np.isfinite(H).astype(float)); rec.append((v[max(0, n + b - 1):n + b + 2, max(0, n + a - 1):n + a + 2].max() - np.median(good)) / sg)
    print('  a mag 19.5 object would show S/N %.1f (16-84%%: %.1f to %.1f); above 5 in %.0f%%' % (np.median(rec), *np.percentile(rec, [16, 84]), 100 * np.mean(np.array(rec) > 5)))
    rr = np.hypot(ox, oy) <= 12; jj = np.argwhere(rr & (SN >= np.nanmax(np.where(rr, SN, -99)))); print('  brightest within 12": S/N %.1f at %+.0f %+.0f"' % (SN[tuple(jj[0])], ox[tuple(jj[0])], oy[tuple(jj[0])]))
    out[str(night)] = dict(SN=SN, mov=mov, sky=sky, st=st_, sn=float(SN[j]), p=float((T >= SN[j]).mean()))
np.savez('results/lstack2.npz', **{f'{k}_{q}': v[q] for k, v in out.items() for q in ('SN', 'mov', 'sky', 'st')})
