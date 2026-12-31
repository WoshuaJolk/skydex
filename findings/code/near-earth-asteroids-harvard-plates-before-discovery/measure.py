"""Measure near-Earth asteroid trails on Harvard (DASCH) plates at the place JPL Horizons predicts.
Usage: python3 measure.py targets.csv plates.csv cache_folder      (needs numpy scipy astropy requests)
For each plate: predicted track for the recorded observatory, public cutout, a filter with the length and direction of the
predicted trail (at most its middle 600 arcsec), best match within 25 arcsec. The same is done with the prediction moved 110 arcsec to four sides (control)."""
import sys, os, csv, io, gzip, base64, json, time, warnings, requests, numpy as np
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, median_filter
from scipy.signal import fftconvolve
warnings.simplefilter('ignore')
src, out, cache = sys.argv[1:4]
os.makedirs(cache, exist_ok=True)
SCALE = dict(a=59.6, b=179.4, i=163.3, ac=606.4, am=610, mf=167.3, rb=390, rh=391, mc=97.9, ir=164, ay=694, dsb=574, dnb=577)  # arcsec per mm

def keep(path, make):
    if not os.path.exists(path):
        for t in range(5):
            try: b = make(); break
            except Exception as e: err = e; time.sleep(2 + 3*t)
        else: raise RuntimeError(f'{path}: {err}')
        open(path, 'wb').write(b)
    return open(path, 'rb').read()

def horizons(r):
    h = max(float(r['exposure_min']), 1)/2880; jd = float(r['mid_jd_utc'])
    p = dict(format='json', COMMAND=f"'{r['number']};'", EPHEM_TYPE='OBSERVER', CENTER="'coord@399'", TIME_TYPE='UT', QUANTITIES="'1,9,36'",
             SITE_COORD=f"'{float(r['east_lon_deg']) % 360},{r['lat_deg']},0.1'", TLIST=' '.join(f"'{jd+k*h:.6f}'" for k in (-1, 0, 1)),
             ANG_FORMAT='DEG', OBJ_DATA='NO', CSV_FORMAT='YES', EXTRA_PREC='YES')
    def make():
        t = requests.get('https://ssd.jpl.nasa.gov/api/horizons.api', params=p, timeout=60).json()['result']
        return t.split('$$SOE')[1].split('$$EOE')[0].strip().encode()
    L = [[c.strip() for c in l.split(',')] for l in keep(f"{cache}/{r['plate']}_{r['number']}.eph", make).decode().splitlines()]
    return np.array([[float(l[3]), float(l[4])] for l in L]), L[1][5], L[1][7], L[1][8]

def cutout(r):
    def make():
        q = requests.post('https://api.starglass.cfa.harvard.edu/public/dasch/dr7/cutout', timeout=60, json=dict(plate_id=r['plate'],
            solution_number=int(r['solution']), center_ra_deg=float(r['ra_deg']), center_dec_deg=float(r['dec_deg'])))
        q.raise_for_status(); return gzip.decompress(base64.b64decode(q.json()))
    return fits.open(io.BytesIO(keep(f"{cache}/{r['plate']}_{r['number']}.fits", make)))[0]

def measure(r):
    tr, V, su, sv = horizons(r); h = cutout(r); w = WCS(h.header); d = np.nan_to_num(h.data.astype(float))
    ra, de = tr[1]; c = np.cos(np.radians(de)); E = ((tr[:, 0]-ra+180) % 360-180)*3600*c; N = (tr[:, 1]-de)*3600
    L = np.hypot(E[2]-E[0], N[2]-N[0]); Lf = min(L, 600.); an = np.arctan2(N[2]-N[0], E[2]-E[0])
    px = max(1., 3600*np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))); R = max(260, .75*Lf+60); g = np.arange(-R, R+px, px); X, Y = np.meshgrid(g, g)
    x, y = w.all_world2pix(ra+X/3600/c, de+Y/3600, 0); im = map_coordinates(d, [y, x], order=1)
    bad = (x < 0) | (y < 0) | (x >= d.shape[1]) | (y >= d.shape[0]) | (im == 0); m = np.median(im[~bad]); im[bad] = m
    lo, hi = np.percentile(im, [.3, 99.7])
    if hi-m < m-lo: im = 2*m-im                                   # stars and trails bright
    bg = median_filter(im[::4, ::4], size=25, mode='nearest').repeat(4, 0).repeat(4, 1)[:im.shape[0], :im.shape[1]]
    im = im-bg; im = np.clip(im/(1.48*np.median(np.abs(im-np.median(im)))), -4, 6)      # clip, so one bright star cannot win
    s = max(.02*SCALE[r['plate'].rstrip('0123456789')], 1.2*px); n = int(np.ceil((Lf/2+3*s)/px)); k = np.arange(-n, n+1)*px; A, B = np.meshgrid(k, k)
    u = A*np.cos(an)+B*np.sin(an); v = -A*np.sin(an)+B*np.cos(an); K = np.exp(-(np.maximum(abs(u)-Lf/2, 0)**2+v*v)/2/s**2); K -= K.mean(); K /= np.sqrt((K*K).sum())
    F = fftconvolve(im, K[::-1, ::-1], mode='same'); q = F[~bad]; md = np.median(q); F = (F-md)/(1.48*np.median(abs(q-md)))
    def best(e0, n0):
        G = np.where((np.hypot(X-e0, Y-n0) < 25) & ~bad, F, -99); i = np.unravel_index(G.argmax(), G.shape); return G[i], X[i], Y[i]
    z, e, nn = best(0, 0); ctl = [best(110*np.cos(an+a), 110*np.sin(an+a))[0] for a in (.8, 2.34, -.8, -2.34)]
    return {**{k: r[k] for k in ('number', 'name', 'plate', 'mid_utc', 'exposure_min', 'observatory', 'lat_deg', 'east_lon_deg', 'first_mpc_observation')},
            'years_earlier': round((np.datetime64(r['first_mpc_observation'])-np.datetime64(r['mid_utc'][:10])).astype(int)/365.25, 1),
            'jpl_ra_deg': f'{ra:.6f}', 'jpl_dec_deg': f'{de:.6f}', 'jpl_v_mag': V, 'jpl_3sigma_ra_arcsec': su, 'jpl_3sigma_dec_arcsec': sv, 'trail_arcsec': round(L, 1),
            'snr': round(z, 1), 'offset_east_arcsec': round(e, 1), 'offset_north_arcsec': round(nn, 1),
            'measured_ra_deg': f'{ra+e/3600/c:.5f}', 'measured_dec_deg': f'{de+nn/3600:.5f}', 'control_snr': ' '.join(f'{v:.1f}' for v in ctl)}
if __name__ == '__main__':
    T = list(csv.DictReader(open(src)))
    with ThreadPoolExecutor(3) as P: O = list(P.map(measure, T))
    with open(out, 'w', newline='') as f: W = csv.DictWriter(f, O[0].keys(), lineterminator='\n'); W.writeheader(); W.writerows(O)
    z = np.array([o['snr'] for o in O]); c = np.array([float(v) for o in O for v in o['control_snr'].split()]); c = c[c > -50]
    print(len(O), 'plates; S/N above 5:', (z > 5).sum(), '; median offset', round(float(np.median([np.hypot(o['offset_east_arcsec'], o['offset_north_arcsec']) for o in O])), 1), 'arcsec; controls above 5:', (c > 5).sum(), 'of', len(c))
