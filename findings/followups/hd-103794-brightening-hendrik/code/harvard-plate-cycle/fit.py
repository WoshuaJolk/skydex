"""Reproduce the period, amplitude and withheld tests using NumPy and SciPy.

DASCH DR7 ATLAS ref 9968707570, comparison refs 9961613550, 9960675472,
9962587073, 9966475635, 9967326642, 9967517637. In each CSV require
reject_flag == 0 and (aflags & ~0x80000) == 0 with magcal_magdep.
Subtract each comparison's own mean over its clean detections.
Join on series and plate_number, subtract the mean available residual
from the target magnitude. For each comparison subtract only the mean
of the other available controls on shared plates. Year from date_jd,
2000 + (JD - 2451545)/365.25. G data are in the original finding.
"""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar

folder = Path(__file__).resolve().parent
parent = folder.parents[1].name
gaia = folder.parents[3] / 'code' / parent / 'photometry.csv'
with gaia.open() as f:
    g, z = np.array(sorted((float(r['year']), float(r['value']))
                           for r in csv.DictReader(f)
                           if r['object'] == 'HD 103794' and r['band'] == 'G')).T
with (folder / 'differential.csv').open() as f:
    rows = list(csv.DictReader(f))
train = g < (g[0] + g[-1]) / 2
assert (train.sum(), (~train).sum()) == (48, 45)

def regress(X,y):
    return np.linalg.lstsq(X,y,rcond=None)[0]
def design(t,P,k=2):
    x=np.outer(t,np.arange(1,k+1))*2*np.pi/P
    return np.column_stack((np.ones(len(t)),np.sin(x),np.cos(x)))
def scan(t,y):
    def rss(p):
        X=design(t,p)
        return np.mean((y-X@regress(X,y))**2)
    periods=1/np.linspace(1/60,1/2,1300)
    j=np.argmin([rss(p) for p in periods])
    p=minimize_scalar(rss,bounds=(periods[j+1],periods[j-1]),method='bounded').x
    return p,regress(design(t,p),y),1-rss(p)/np.var(y)

def error(X):
    pred = X[~train] @ regress(X[train], z[train])
    return 1000 * np.sqrt(np.mean((z[~train] - pred)**2))

def run(min_refs):
    sel = [r for r in rows if int(r['n_controls']) >= min_refs]
    t, y = np.array([(float(r['year']), float(r['corrected_mag'])) for r in sel]).T
    p, b, r2 = scan(t, y)
    model = np.column_stack((np.ones(len(g)), design(g, p) @ b))
    print(f'{min_refs}+ controls, {len(y)} plates, {p:.4f} years, '
          f'R2 {r2:.3f}, test RMS {error(model):.2f} mmag')
    if min_refs != 1:
        return
    grid = np.linspace(2023, 2041, 10000)
    curve = design(grid, p) @ b
    print('Amplitude', np.ptp(curve), 'next low near', grid[np.argmax(curve)])
    early = t < 1959
    late = np.array([row['series']=='dnb' for row in sel])
    assert not np.any(early & late)
    period, coefs, _ = scan(t[early], y[early])
    delta = y[late] - design(t[late], period) @ coefs
    print('Damon', late.sum(), 'R2', 1 - np.mean(delta**2) / np.var(y[late]))
    lookup = {(r['series'], r['plate']): float(r['year']) for r in sel}
    with (folder / 'control_residuals.csv').open() as f:
        controls = list(csv.DictReader(f))
    for j in range(1, 7):
        field = f'c{j}'
        u, v = np.array([(lookup[r['series'], r['plate']], float(r[field]))
                         for r in controls if r[field]]).T
        X = design(u, p)
        print(field, len(v), 'R2', 1 - np.mean((v - X @ regress(X, v))**2) / np.var(v))

for n in [1, 2, 3, 6]:
    run(n)
for d in [1, 2]:
    print(f'degree {d} trend, test RMS {error(np.vander(g-g.mean(), d+1)):.2f} mmag')

# The differential comparison works offline from the attached table.
# To remeasure the same positions, save the first bytes_from_zero bytes
# of each public file in frames.csv under filename in a separate folder.
# Run fit.py --images /path/to/folder with Astropy installed.
import argparse
args = argparse.ArgumentParser()
args.add_argument('--images', type=Path)
images = args.parse_args().images
tab = np.genfromtxt(folder/'apertures.csv', names=True, delimiter=',')
assert tab['target'][0] == 1 and not tab['target'][1:].any()
dm = np.column_stack([tab['dm_r'+str(r)] for r in range(3,10)])
raw = -2.5*np.log10(tab['S75_e_per_sec']/tab['S21_e_per_sec'])
assert np.max(abs(raw-dm[:,3]))<1e-6
diff = dm[0]-np.median(dm[1:],axis=0)
print('TESS relative change (mag), radii 3 to 9:', diff.round(5))
print('r6 relative loss (%)',100*(1-10**(-.4*diff[3])))
print('r6 removing largest control fade',raw[0]-np.median(np.sort(raw[1:])[:-1]))

def original_grid():
    """Recreate the original batch for iterative WCS inversion.

    Controls lie on whole pixels in the reference frame. Tiny changes
    in convergence can move sky pixels across an annulus boundary.
    """
    from astropy.io import fits
    from astropy.wcs import WCS
    from scipy.ndimage import maximum_filter
    with fits.open(images/'s21_3.part', memmap=False, lazy_load_hdus=True) as f:
        ref=f[1].data
        w=WCS(f[1].header, fix=False)
        sky=[tab['RA_deg'][0],tab['Dec_deg'][0]]
        x0,y0=w.all_world2pix([sky],0)[0]
        y,x=np.nonzero((maximum_filter(ref,7)==ref)&(ref>400))
        dist=np.hypot(x-x0,y-y0)
        keep=(dist<600)&(x>60)&(y>16)&(dist>18)
        peaks=w.all_pix2world(np.column_stack((x[keep],y[keep])),0)
        return np.vstack([sky,peaks])

def extract(path):
    from astropy.io import fits
    from astropy.wcs import WCS
    with fits.open(path,memmap=False,lazy_load_hdus=True) as hdus:
        image = hdus[1]
        if image.header['DQUALITY'] != 0:
            return None
        points = np.column_stack([tab['RA_deg'],tab['Dec_deg']])
        indices = [np.argmin(np.sum((batch-pt)**2,axis=1)) for pt in points]
        assert np.allclose(batch[indices],points,atol=1e-9,rtol=0)
        xy = WCS(image.header,fix=False).all_world2pix(batch,0,quiet=True)[indices]
        values = []
        dy,dx = np.mgrid[-14:15,-14:15]
        for x,y in xy:
            i,j = round(x),round(y)
            q = image.data[j+dy,i+dx].astype(float)
            r = np.hypot(j+dy-y,i+dx-x)
            q -= np.median(q[(r>=10)&(r<14)])
            values.append([(q*np.clip(radius+.5-r,0,1)).sum() for radius in range(3,10)])
        return values

if images:
    from hashlib import sha256
    batch = original_grid()
    sample = {'s21':[], 's75':[]}
    with (folder/'frames.csv').open() as f:
        for row in csv.DictReader(f):
            path = images / row['filename']
            assert sha256(path.read_bytes()).hexdigest()==row['sha256']
            flux = extract(path)
            if flux is not None:
                sample[path.name[:3]].append(flux)
    assert list(map(len,sample.values()))==[5,4]
    early,late = (np.median(v,axis=0) for v in sample.values())
    rebuilt = -2.5*np.log10(late/early)
    # Magnitude changes are rounded to 7 decimal places.
    print('Maximum absolute difference from table (mag)',np.max(abs(rebuilt-dm)))
    assert np.max(abs(rebuilt-dm))<0.0001
