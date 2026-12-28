"""Doppler shift of the solar Ca II lines (842-880 nm) in the moonlit sky on 2021-11-19, one petal, from DESI's public files (135 files of about 5 MB, a few minutes).
usage: uv run --with numpy,scipy,astropy python line_shift.py [petal, default 5]
Each exposure = the reference exposure's own moonlight (06:40 UT, dark part removed) shifted by v and multiplied by a smooth curve + airglow (median and 12 principal
components of 120 moonless exposures; the shift of the airglow lines is the wavelength zero). Subtracted: the change of the speed along the path Sun-Moon-telescope.
line_shifts.csv holds the median over the petals, each petal first shifted to a common median."""
import csv, gzip, io, os, sys, urllib.request, concurrent.futures as cf, numpy as np, astropy.units as u
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, EarthLocation
from scipy.interpolate import CubicSpline
H = os.path.dirname(os.path.abspath(__file__))+'/'; PET = int(sys.argv[1]) if len(sys.argv) > 1 else 5; REF = 109355; C = 299792.458
B = 'https://desidata.s3.amazonaws.com/dr1/spectro/redux/iron/exposures/%s/%08d/sky-z%d-%08d.fits.gz'
W = np.arange(8420., 8800., .8); x = (W-8610)/190; KP = EarthLocation.from_geodetic(-111.5997*u.deg, 31.9640*u.deg, 2120*u.m)
rd = lambda f: list(csv.DictReader(open(H+f)))
def sky(q):
    night, e = q
    try: b = urllib.request.urlopen(urllib.request.Request(B % (night, e, PET, e), headers={'User-Agent': 'generic-astro-client/1.0'}), timeout=120).read()
    except urllib.error.HTTPError: return None
    with fits.open(io.BytesIO(gzip.decompress(b))) as h:
        s = h['SKY'].data; ok = (h['IVAR'].data > 0).sum(1) > 1000; ok = ok if ok.sum() > 50 else np.ones(len(s), bool); d = h[0].header
        w = h['WAVELENGTH'].data/d['HELIOCOR']; k = (w > 8380) & (w < 8840); return CubicSpline(w[k], np.median(s[ok], 0)[k]/d['EXPTIME'])(W), d['MJD-OBS']+d['EXPTIME']/172800
def speed(m):
    L = []
    for s in (-60, 60):
        t = Time(m+s/86400, format='mjd', location=KP); p = lambda b: get_body_barycentric(b, t).xyz.to_value(u.km); o = p('earth')+KP.get_gcrs_posvel(t)[0].xyz.to_value(u.km); L.append(np.linalg.norm(p('moon')-p('sun'))+np.linalg.norm(p('moon')-o))
    return (L[1]-L[0])/120
E = [int(r['expid']) for r in rd('exposures.csv') if r['night'] == '20211118']; D = [(r['night'], int(r['expid'])) for r in rd('moonless_exposures.csv')]
with cf.ThreadPoolExecutor(3) as ex: S = dict(zip(E, ex.map(sky, [('20211118', e) for e in E]))); Q = [q for q in ex.map(sky, D) if q]
Q = np.array([q[0] for q in Q]); m = np.median(Q, 0); R = Q-(Q@m/(m@m))[:, None]*m; k = abs(R).sum(1) < np.percentile(abs(R).sum(1), 95); w0 = np.sqrt(np.maximum(m, 1e-3)); PC = list(np.linalg.svd(R[k]/w0, full_matrices=False)[2][:12]*w0)
dv = lambda s: -CubicSpline(W, s)(W, 1)*W/C; ref, tref = S[REF]
c = np.linalg.lstsq(np.array([np.ones(len(W)), x, m]+PC).T, ref, rcond=None)[0]; M0 = ref-(c[2]*m+c[3:]@np.array(PC)); cs = CubicSpline(W, M0); M = lambda v: cs(W*(1-v/C))
z = np.linalg.lstsq(np.array([M0*x**j for j in range(4)]+[m, dv(m)]+PC).T, ref, rcond=None)[0]; zero = z[5]/z[4]
T = {r['expid']: r['line_shift_km_s'] for r in rd('expected.csv')}; UT = {r['expid']: r['ut_start'] for r in rd('exposures.csv')}
for e in E:
    if S[e] is None or e == REF: continue
    y, t = S[e]; v = 0.
    for _ in range(4):
        Mv = M(v); A = np.array([Mv*x**j for j in range(4)]+[dv(Mv), m, dv(m)]+PC).T; w = 1/np.sqrt(np.maximum(y, 1e-3)+(.05*np.clip(m-np.percentile(m, 15), 0, None))**2+(.004*y)**2); c = np.linalg.lstsq(A*w[:, None], y*w, rcond=None)[0]; g = sum(c[j]*x**j for j in range(4)); v += np.clip(c[4]/c[0], -20, 20)
    share = np.median(g*Mv)/np.median(y)
    print(e, UT[str(e)], 'shift against 06:40 UT %+.2f km/s, expected %+.2f' % (v-(c[6]/c[5]-zero)-(speed(t)-speed(tref)), float(T[str(e)])-float(T[str(REF)])), '' if share > .3 else '(too little moonlight, not used)')
