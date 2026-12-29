"""Rebuilds every measured number on the page from public Chandra level 2 files.
Needs Python 3 with numpy, scipy, astropy and pillow. Run:  python3 analyse.py DATA_DIR
Event files are downloaded to DATA_DIR (about 1 GB) if they are not there already.
tie.csv (Chandra Source Catalogue 2.1 positions) is an input; the other CSVs are written here."""
import sys, os, glob, re, csv, urllib.request as U
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from astropy.io import fits
from scipy.optimize import minimize, brentq
from scipy.ndimage import gaussian_filter
D = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); PIX = 0.492
S3 = 'https://nasa-heasarc.s3.amazonaws.com/'
FLARE = (266.03362, -29.33903)            # centroid in the frame of observation 30967
NEIGH = (266.031499, -29.338514)          # 2CXO J174407.5-292018
QUIET = [2267,2272,5892,7038,8459,16174,16642,16643,28729,28728,30896,28731,28730,30974,28726,30982,28128,30991,28727]
R, R0 = 5.6, 22.                          # source circle and fitting radius, arcsec
def path(o):
    g = sorted(glob.glob(f'{D}/acisf{o:05d}*_evt2.fits.gz'))
    if g: return g[-1]
    p = f'chandra/data/byobsid/{o%10}/{o}/primary/'
    k = [x for x in re.findall('<Key>(.*?)</Key>', U.urlopen(S3+'?list-type=2&prefix='+p).read().decode()) if x.endswith('_evt2.fits.gz')][-1]
    f = f'{D}/{os.path.basename(k)}'; U.urlretrieve(S3+k, f); return f
def load(o):
    h = fits.open(path(o)); E = h['EVENTS']; d = E.data; H = E.header; c = [n.lower() for n in E.columns.names]
    i, j = c.index('x')+1, c.index('y')+1
    a0, d0, s = np.radians(H[f'TCRVL{i}']), np.radians(H[f'TCRVL{j}']), H[f'TCDLT{j}']
    def pix(ra, de):
        a, q = np.radians(ra), np.radians(de); z = np.sin(d0)*np.sin(q)+np.cos(d0)*np.cos(q)*np.cos(a-a0)
        return (H[f'TCRPX{i}']-np.degrees(np.cos(q)*np.sin(a-a0)/z)/s,
                H[f'TCRPX{j}']+np.degrees((np.cos(d0)*np.sin(q)-np.sin(d0)*np.cos(q)*np.cos(a-a0))/z)/s)
    m = (d['energy'] > 500) & (d['energy'] < 7000) & (np.asarray(d['status']).reshape(len(d), -1).sum(1) == 0)
    x, y = pix(*FLARE); X, Y = pix(*NEIGH); xo, yo = pix(H['RA_PNT'], H['DEC_PNT'])
    g = [t for t in h if t.name == 'GTI'][0].data
    # dx positive towards the west, dy towards the north
    return dict(dx=(d['x'][m]-x)*PIX, dy=(d['y'][m]-y)*PIX, E=d['energy'][m].astype(float), t=d['time'][m]-g['START'][0], ccd=d['ccd_id'][m],
                nb=((X-x)*PIX, (Y-y)*PIX), th=np.hypot(x-xo, y-yo)*PIX/60, on=H['ONTIME'], date=H['DATE-OBS'][:10], gap=len(g))
def psf(r2, s): return .8*np.exp(-r2/2/s**2)/(2*np.pi*s**2)+.2*np.exp(-r2/2/(2.2*s)**2)/(2*np.pi*(2.2*s)**2)
def nll(p, dx, dy, nb, s):
    a, b, c = p; m = a*psf(dx**2+dy**2, s)+b*psf((dx-nb[0])**2+(dy-nb[1])**2, s)+c/(np.pi*R0**2)
    return a+b+c-np.log(m+1e-12).sum()
def fit(dx, dy, nb, s, fa=None):
    best = None
    for st in ((3, 3), (20, 5), (5, 20)):
        if fa is None: r = minimize(nll, (*st, max(len(dx)-sum(st), 2)), args=(dx, dy, nb, s), bounds=[(0, None)]*3)
        else: r = minimize(lambda q: nll((fa, *q), dx, dy, nb, s), (st[1], max(len(dx)/2, 2)), bounds=[(0, None)]*2)
        if best is None or r.fun < best.fun: best = r
    return best
def visit(o):
    v = load(o); k = (np.hypot(v['dx'], v['dy']) < R0) & (v['E'] > 1000); dx, dy = v['dx'][k], v['dy'][k]
    s = .36*(1.2+10*(v['th']/10)**2)       # blur grows off axis; .36 is fitted to the flare itself
    b = fit(dx, dy, v['nb'], s); a = b.x[0]; f = lambda q: fit(dx, dy, v['nb'], s, q).fun-b.fun-1.353
    hi = a+3
    while f(hi) < 0: hi *= 1.5
    sig = max(0, 2*(fit(dx, dy, v['nb'], s, 0.).fun-b.fun))**.5
    ul = brentq(f, a, hi); ks = v['on']/1000
    return [o, v['date'], round(ks, 1), round(v['th'], 1), round(a, 1), round(sig, 1), round(ul, 1), round(ul/ks, 3), round(b.x[1], 1)]
def image(o, name):
    from PIL import Image
    v = load(o); n = 160; w = 40.; h, _, _ = np.histogram2d(v['dy'], v['dx'], bins=n, range=[[-w/2, w/2]]*2)
    z = np.clip(gaussian_filter(h/v['on']*1000, .7/(w/n))/0.017, 0, 1)   # same scale for every visit
    Image.fromarray((z[::-1]*255).astype('u1')).resize((512, 512), Image.BICUBIC).save(name, quality=85); print(name, 'max', z.max())
def out(n, head, rows):
    with open(f'{HERE}/{n}', 'w', newline='') as f: w = csv.writer(f); w.writerow(head); w.writerows(rows)
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True); v = load(30967); r = np.hypot(v['dx'], v['dy']); k = r < R; t = v['t'][k]/60; E = v['E'][k]
    A = (r > 15) & (r < 60) & (v['ccd'] == 0); area = R**2/(60**2-15**2)
    print('exposure ks', v['on']/1000, 'good-time blocks', v['gap'], 'off axis arcmin', round(v['th'], 2))
    print('photons', k.sum(), 'background expected', round(A.sum()*area, 2), 'above 2 keV', (E > 2000).sum(), 'median keV', round(np.median(E)/1000, 2))
    b = np.arange(0, v['on']/60+10, 10.); b[-1] = v['on']/60
    n = np.histogram(t, b)[0]; q = np.histogram(v['t'][A]/60, b)[0]*area; w = np.diff(b)
    out('lightcurve.csv', ['minutes', 'photons_per_10_min', 'error', 'background_per_10_min', 'photons', 'bin_minutes'],
        [[round((x+y)/2, 2), round(c*10/z, 2), round(c**.5*10/z, 2), round(A.sum()*area*10/(v['on']/60), 3), c, round(z, 2)] for x, y, c, z in zip(b, b[1:], n, w)])
    o = np.argsort(t); out('photons.csv', ['minutes', 'kev', 'west_arcsec', 'north_arcsec'], np.c_[t.round(3), (E/1000).round(3), v['dx'][k].round(2), v['dy'][k].round(2)][o])
    s = np.sort(t); print('middle 90% of photons span minutes', np.percentile(s, [5, 95]).round(1), 'last', s[-1].round(1), 'end', round(v['on']/60, 1))
    c = [((s >= x) & (s < x+30)).sum() for x in s]; pk = max(c); print('busiest 30 min:', pk, 'photons from minute', s[int(np.argmax(c))].round(1), '=', round(pk/1.8, 1), 'per 1,000 s')
    T = np.genfromtxt(f'{HERE}/tie.csv', delimiter=',', names=True); W = 1/T['error']**2
    m = [(T[a]*W).sum()/W.sum() for a in ('d_east', 'd_north')]; ce = [v['dx'][k].std()/k.sum()**.5, v['dy'][k].std()/k.sum()**.5]
    ra, de = FLARE[0]+m[0]/3600/np.cos(np.radians(FLARE[1])), FLARE[1]+m[1]/3600
    print('tie to catalogue from', len(T), 'sources: east', round(m[0], 2), 'north', round(m[1], 2), '+/-', round(W.sum()**-.5, 2), 'centroid +/-', np.round(ce, 2), '-> position', round(ra, 6), round(de, 6))
    for nm, x, y in (('2MASS/VVV K 11.7 star', 266.033222, -29.338966), ('2CXO J174407.5-292018', *NEIGH)): print(nm, 'distance', round(np.hypot((x-ra)*np.cos(np.radians(de)), y-de)*3600, 2))
    with ProcessPoolExecutor(4) as p: V = list(p.map(visit, [*QUIET, 30967]))
    V.sort(key=lambda z: (z[1], z[0])); out('visits.csv', ['observation', 'date', 'exposure_ks', 'off_axis_arcmin', 'photons_at_flare', 'sigma', 'upper_limit_95_photons', 'upper_limit_95_per_ks', 'photons_at_neighbour'], V)
    Q = [z for z in V if z[0] != 30967]; print('quiet visits', len(Q), 'ks', round(sum(z[2] for z in Q), 1), 'limits per ks', min(z[7] for z in Q), max(z[7] for z in Q), 'max sigma', max(z[5] for z in Q), 'peak/limit', sorted(round(pk/1.8/z[7]) for z in Q))
    if len(sys.argv) > 2:
        for ob, nm in ((28731, 'before'), (30967, 'flare'), (28730, 'after')): image(ob, f'{sys.argv[2]}/{nm}.webp')
