"""Measures the dips from DESI's own public files (about 5 MB each; nothing is stored).
usage: uv run --with numpy,astropy python measure.py              the eclipse exposures of 2022-05-16, petal 0, dark sky of the same night (14 files)
       uv run --with numpy,astropy python measure.py 20220216     one ordinary night of ordinary_pairs.csv, 5 nearest moonless exposures as dark sky
The spectrum of an exposure is the median over the 500 fibres of the pipeline's sky model (HDU SKY), divided by the exposure time, one spectrum per arm.
Dip: ln[(test - dark)/(reference - dark)] pixel by pixel, median in 10 nm bands at 500, 600 and 750 nm; dip = 1 - exp(value at 600 - straight line through the other two)."""
import csv, gzip, io, os, sys, urllib.request, warnings, numpy as np
from astropy.io import fits
warnings.filterwarnings('ignore'); H = os.path.dirname(os.path.abspath(__file__))+'/'
B = 'https://desidata.s3.amazonaws.com/dr1/spectro/redux/iron/exposures/%s/%08d/sky-%s%d-%08d.fits.gz'
rd = lambda f: list(csv.DictReader(open(H+f)))

def sky(night, e, petal=0):
    out = {}
    for arm in 'br':                                                # 500 nm is in the blue arm, 600 and 750 nm in the red arm
        q = urllib.request.Request(B % (night, e, arm, petal, e), headers={'User-Agent': 'generic-astro-client/1.0'})
        with fits.open(io.BytesIO(gzip.decompress(urllib.request.urlopen(q, timeout=120).read()))) as h:
            s = h['SKY'].data; ok = (h['IVAR'].data > 0).sum(1) > 1000; ok = ok if ok.sum() > 50 else np.ones(len(s), bool)
            out[arm] = np.median(s[ok], 0)/h[0].header['EXPTIME']; out['w'+arm] = h['WAVELENGTH'].data/10
            out['mjd'] = h[0].header['MJD-OBS']
    return out

def dip(test, ref, dt, dr=None):
    dr = dr or dt; v = []
    for arm, c in (('b', 500), ('r', 600), ('r', 750)):
        w = test['w'+arm]; k = (abs(w-c) <= 5) & ((w < 757) if arm == 'r' else True); v.append(np.nanmedian(np.log((test[arm]-dt[arm])/(ref[arm]-dr[arm]))[k]))
    return 1-np.exp(v[1]-(.6*v[0]+.4*v[2])), np.exp(v[1])
def coarse(test, ref, dt, f):                                       # coarser: average or median of the whole band first (airglow lines included), then subtract
    v = []
    for arm, c in (('b', 500), ('r', 600), ('r', 750)):
        w = test['w'+arm]; k = (abs(w-c) <= 5) & ((w < 757) if arm == 'r' else True); v.append(np.log((f(test[arm][k])-f(dt[arm][k]))/(f(ref[arm][k])-f(dt[arm][k]))))
    return 1-np.exp(v[1]-(.6*v[0]+.4*v[2]))
mix = lambda S, f: {a: f([s[a] for s in S], 0) for a in 'br'}

if len(sys.argv) < 2:
    dark = mix([sky(20220515, e) for e in (134910, 134911, 134912)], np.mean); ref = sky(20220515, 134924)
    T = {r['expid']: r for r in rd('eclipse_dips.csv') if r['petal'] == '0' and r['dark_sky'] == 'same_night_totality'}
    for e in (134913, 134915, 134919):
        s = sky(20220515, e); d, m = dip(s, ref, dark); print(e, 'dip %.4f (table %s), moonlight left %.4f (table %s)' % (d, T[str(e)]['dip'], m, T[str(e)]['moonlight_left_600nm']), flush=True)
        if e == 134915: print('       same exposure, band averages %.4f, band medians %.4f' % (coarse(s, ref, dark, np.mean), coarse(s, ref, dark, np.median)), flush=True)
else:
    N = sys.argv[1]; T = [r for r in rd('ordinary_pairs.csv') if r['night'] == N and r['petal'] == '0' and r['dark_sky'] == '5_nearest_moonless']
    S = {e: sky(N, e) for e in sorted(set(int(r[k]) for r in T for k in ('expid', 'reference')))}; t0 = S[min(S)]['mjd']
    near = sorted(rd('moonless_exposures.csv'), key=lambda r: abs(float(r['mjd_start'])-t0))[:5]; dark = mix([sky(r['night'], int(r['expid'])) for r in near], np.median)
    for r in T: print(r['expid'], 'dip %.5f (table %s)' % (dip(S[int(r['expid'])], S[int(r['reference'])], dark)[0], r['dip']), flush=True)
