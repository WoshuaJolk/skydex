"""Is anything left at the place in 2024? Aperture photometry on two g+r+i frames of the Canada-France-Hawaii Telescope. Writes cfht_frames.csv.
Needs (not attached): cut-outs of frames 3037614p and 3062924p from the Canadian Astronomy Data Centre (ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/cadc:CFHT/<frame>.fits.fz?CIRCLE=283.24152 7.29329 0.03) and raw/igaps.csv as in plate_peaks.py.
Usage: cfht_frames.py <folder with the cut-outs> [folder with igaps.csv]. Needs numpy, pandas, scipy, astropy."""
import sys, glob, warnings, numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
warnings.simplefilter('ignore'); raw = sys.argv[2] if len(sys.argv) > 2 else 'raw'; c = pd.read_csv(f'{raw}/igaps.csv'); RA, DE = 283.241496, 7.293282; cd = np.cos(np.radians(DE)); X = np.c_[(c.ra-RA)*cd, c.dec-DE]*3600; T = cKDTree(X)
mad = lambda v: 1.4826*np.median(abs(v-np.median(v))); ri = c.r-c.i; m = np.where((ri > .8) & (ri < 1.8), c.r, np.nan); out = []; R = .64              # aperture radius, arcsec
for f in sorted(glob.glob(sys.argv[1]+'/*.fits')):
    for h in fits.open(f):
        if h.data is None or h.data.ndim != 2: continue
        w = WCS(h.header); x0, y0 = map(float, w.all_world2pix(RA, DE, 0)); I = h.data.astype(float); s = abs(np.linalg.det(w.pixel_scale_matrix))**.5*3600; k = int(9/s)+1; yy, xx = np.mgrid[-k:k+1, -k:k+1]
        if not (100 < x0 < I.shape[1]-100 and 100 < y0 < I.shape[0]-100): continue
        def ap(x, y):
            a, b = int(round(float(x))), int(round(float(y)))
            if a-k < 0 or b-k < 0 or a+k >= I.shape[1] or b+k >= I.shape[0]: return np.nan
            S = I[b-k:b+k+1, a-k:a+k+1]; q = np.hypot(xx+a-x, yy+b-y)*s; r = S[(q > 4) & (q < 8.5)]
            for _ in range(4): r = r[abs(r-np.median(r)) < 2.5*mad(r)+1e-9]
            return ((S-np.median(r))*np.clip((R-q)/s+.5, 0, 1)).sum()
        x, y = w.all_world2pix(c.ra, c.dec, 0); lone = [j for j in range(len(c)) if 17.5 < m[j] < 20.8 and not any(i != j and not c.r[i] > m[j]+3 for i in T.query_ball_point(X[j], 4.5))]; d = []; z = int(1.8/s); qy, qx = np.mgrid[-z:z+1, -z:z+1]
        for j in lone:                                                                              # small shift between the frame and the catalogue
            a, b = int(round(x[j])), int(round(y[j])); S = I[b-z:b+z+1, a-z:a+z+1] if min(a, b) > z else np.zeros(0)
            if S.shape == qx.shape: S = S-np.percentile(S, 30); S = np.clip(S-.3*S.max(), 0, None); d.append(((S*qx).sum()/S.sum()+a-x[j], (S*qy).sum()/S.sum()+b-y[j]))
        ux, uy = np.median(d, 0); F = np.array([ap(x[j]+ux, y[j]+uy) for j in lone]); ok = F > 0; zp = m[lone][ok]+2.5*np.log10(F[ok]); rng = np.random.default_rng(5); E = []
        while len(E) < 500:                                                                         # empty places: more than 3.2 arcsec from every catalogued star
            v = rng.uniform(-140, 140, 2)
            if T.query(v)[0] > 3.2: p = w.all_world2pix(RA+v[0]/3600/cd, DE+v[1]/3600, 0); E.append(ap(p[0]+ux, p[1]+uy))
        E = np.array(E); E = E[np.isfinite(E)]; sd = mad(E); out.append((h.header['DATE-OBS'][:10], h.header['FILTER'], int(ok.sum()), round(mad(zp), 2), round((ap(x0+ux, y0+uy)-np.median(E))/sd, 1), round(np.median(zp)-2.5*np.log10(5*sd), 1))); print(out[-1])
pd.DataFrame(out, columns='date,filter,comparison_stars,scatter_mag,target_sigma,limit_5sigma_mag'.split(',')).to_csv('cfht_frames.csv', index=False)
