"""check2_scale.py RAW_DIR: second measurement of the image scale and north from wide Gaia pairs: mean autocorrelation of the raw frames (no window), companion peak by a paraboloid; Gaia DR4 places carried to the night with their motions."""
import csv, sys, numpy as np
from astropy.io import fits
from scipy.fft import rfft2, irfft2
from scipy.ndimage import gaussian_filter
T = sys.argv[1]+'/'; P = {'S': [], 'N': []}; G = {}      # folder with the raw files
for r in csv.DictReader(open('gaia_pairs.csv')): G.setdefault(r['gemini_file'], {})[r['star']] = {'ra': float(r['ra_deg_2017.5']), 'dec': float(r['dec_deg_2017.5']), 'pmra': float(r['pmra_mas_yr']), 'pmdec': float(r['pmdec_mas_yr'])}
for f in G: P[f[0]].append(f)
TG = {'S': [(-3.29, 11.90), (-3.33, 11.94)], 'N': [(4.92, -6.68), (4.91, -6.52)]}
for cam in 'SN':
    Z, S = [], []
    for f in P[cam]:
        h = fits.open(T+f+'.fits', do_not_scale_image_data=True); H = h[0].header; raw = h[0].data; mjd = H['MJD-OBS'] if 'MJD-OBS' in H else None
        mjd = mjd or H.get('JD')-2400000.5; dt = (mjd-57936.875)/365.25; A, B = G[f]['bright'], G[f]['faint']; cd = np.cos(np.radians(A['dec'])); E = (B['ra']-A['ra'])*cd*3.6e6+(B['pmra']-A['pmra'])*dt; N = (B['dec']-A['dec'])*3.6e6+(B['pmdec']-A['pmdec'])*dt
        ac = 0
        for k in range(0, 1000, 100):
            x = raw[k:k+100].astype(np.float32)+32768; x -= np.median(x, axis=(1, 2))[:, None, None]; F = rfft2(x, s=(512, 512), workers=1); ac = ac+(F.real**2+F.imag**2).sum(0)
        ac = np.fft.fftshift(irfft2(ac, s=(512, 512))); hp = ac-gaussian_filter(ac, 6); M0 = {'S': 9.82, 'N': 10.47}[cam]; c = N/M0*-1, E/M0*-1; best = None     # both cameras: north = -x, east = -y roughly
        yy, xx = np.mgrid[-256:256, -256:256]; m = np.hypot(xx-c[0], yy-c[1]) < 9; j = np.where(m, hp, -np.inf).argmax(); y0, x0 = np.unravel_index(j, hp.shape); w = hp[y0-1:y0+2, x0-1:x0+2]; dx = .5*(w[1, 0]-w[1, 2])/(w[1, 0]-2*w[1, 1]+w[1, 2]); dy = .5*(w[0, 1]-w[2, 1])/(w[0, 1]-2*w[1, 1]+w[2, 1]); X, Y = x0-256+dx, y0-256+dy
        Z.append(X+1j*Y); S.append(N+1j*E); print(f'{f}: Gaia N {N:.1f} E {E:.1f} mas ({abs(S[-1]):.1f}); peak at ({X:+.2f},{Y:+.2f}) px -> {abs(S[-1]/Z[-1]):.3f} mas/px, turn {np.degrees(np.angle(S[-1]/Z[-1])):.2f}', flush=True)
    Z, S = np.array(Z), np.array(S); c = (np.conj(Z)*S).sum()/(abs(Z)**2).sum(); print(f'  camera {cam}: {abs(c):.3f} mas/px, position angle = {np.degrees(np.angle(c)):.2f} + detector angle; misfits', np.round(abs(S-c*Z), 1), 'mas')
    for t in TG[cam]: s = c*(t[0]+1j*t[1]); print(f'    companion {t}: {abs(s):.1f} mas at {np.degrees(np.angle(s))%360:.1f}')
