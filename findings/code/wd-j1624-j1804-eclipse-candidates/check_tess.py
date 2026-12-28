"""Repeat the fixed-period TESS check with Python 3, NumPy, pandas and Astropy.

Run python3 check_tess.py tess_checks.csv [cache_directory] > repeated.csv
The first eight columns of tess_checks.csv supply the aperture centers, ephemeris,
fitted width at half depth (length_min), sector and original fit membership.
The script ignores the saved measurements and prints fresh results for comparison.
It downloads 11 x 11 SPOC pixels per row from MAST and caches them locally.
Allow about 1 GB. Times use an Earth-based barycentric approximation.

"fit" denotes original sectors and "extra" denotes sectors outside the final fit.
The 18 extra pairs are a retrospective check. Sector 38 landed off the science
columns for J1353 and J1424, so those two pairs are excluded.
Positive deficit_e_s means lost light in the aperture, in electrons per second.
The estimated error (se_e_s) groups residuals by day. Ratio is deficit/error.
half_phase_ratio moves the template by half a cycle. odd_even_ratio compares
alternating eclipse depths. best_shift_min is for diagnosis only.
For each of the seven stars, sum its fit ratios and divide by the square root
of its fit sector count. At a descriptive cutoff of 5, all seven pass and none
pass at half phase. These scores do not measure a survey false-positive rate.
"""
import csv, io, sys, zipfile, warnings
from pathlib import Path
import urllib.request
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from astropy.wcs import WCS, FITSFixedWarning

warnings.simplefilter('ignore', FITSFixedWarning)
def check(row, data, series=False):
    ra, dec, P, t0, w = (float(row[k]) for k in
        ('cutout_ra_deg','cutout_dec_deg','period_d','mid_eclipse_bjd_tdb','length_min'))
    with zipfile.ZipFile(data) as z:
        names = [n for n in z.namelist() if n.endswith('.fits')]
        if len(names)!=1:
            raise ValueError(names)
        with fits.open(io.BytesIO(z.read(names[0]))) as h:
            x, y = WCS(h[2].header).all_world2pix([[ra,dec]],0)[0]
            if not 45 <= h[1].header['1CRV5P']+x <= 2092:
                raise ValueError('Position outside the imaging columns')
            d = h[1].data
            ok = (d['QUALITY']==0) & np.isfinite(d['TIME']) & np.isfinite(d['FLUX']).all((1,2))
            q = d[ok]
            cube = q['FLUX'].astype(float)
            t = q['TIME'] + h[1].header['BJDREFI'] - q['TIMECORR']
            dt = h[1].header['TIMEDEL']*1440
    # Approximate the spacecraft location with the Earth to ~1 second.
    a,b = np.deg2rad([ra,dec])
    direction = np.array([np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)])
    grid = np.linspace(t.min(),t.max(),100)
    earth = get_body_barycentric('earth',Time(grid,format='jd',scale='tdb')).xyz.to_value('au')
    t += np.interp(t,grid,direction @ earth)*499.004784/86400
    yy,xx = np.indices(cube.shape[1:])
    r = np.hypot(yy-y,xx-x)
    sky = np.median(cube[:,r>=3], axis=1)
    # Fixed circularly tapered aperture, slow background & drift removed.
    keep = sky <= np.percentile(sky,90)
    t, cube = t[keep], cube[keep] - sky[keep,None,None]
    ap = np.clip(1.65-r,0,1)
    flux = (cube*ap).sum((1,2))
    window = max(11, int(1.5*P*1440/dt)|1)
    slow = pd.Series(flux).rolling(window,center=True,min_periods=3).median().to_numpy()
    f = slow-flux
    scale = 1.4826*np.median(abs(f-np.median(f)))
    f = f.clip(-6*scale,6*scale)
    if series:
        return t,f
    cycles = (t-t0)/P
    phase = (cycles-np.rint(cycles))*P*1440
    odd = np.rint(cycles).astype(int)%2==1
    def template(delta):
        distance = abs((phase-delta+720*P)%(1440*P)-720*P)
        return np.clip((w+dt)/2-distance,0,min(w,dt))/dt
    day = (t-t.min()).astype(int)
    # Fit the box in the presence of smooth orbital variations. Estimate
    # cluster-robust standard errors allowing correlation within a day.
    harm = np.array([np.ones_like(t),np.sin(2*np.pi*cycles),np.cos(2*np.pi*cycles),
                     np.sin(4*np.pi*cycles),np.cos(4*np.pi*cycles)]).T
    dip=template(0)
    def fit(terms):
        X = np.column_stack([*terms,harm])
        inv = np.linalg.pinv(X)
        b = inv @ f
        residual = f - X @ b
        u = np.array([np.bincount(day, weights=v*residual) for v in inv])
        n = len(np.unique(day))
        cov = u @ u.T * (n/(n-1))
        return b, cov, inv[0]
    b, cov, vect = fit([dip])
    se = np.sqrt(cov[0,0])
    half, hc, _ = fit([template(720*P)])
    alt, ac, _ = fit([dip,dip*(odd-.5)])
    # Best center is diagnostic only. All statistics above use the fixed time.
    Q = np.linalg.qr(harm,mode='reduced')[0]
    profile = []
    shifts = np.arange(-10,10.01,.2)
    for shift in shifts:
        v = template(shift)
        v -= Q @ (Q.T @ v)
        profile.append(v @ f / np.linalg.norm(v))
    return [row['star'],row['sector'],row['sample'],round(dt,2),len(f),len(np.unique(day)),
             round(b[0],4), round(se,4), round(b[0]/se,2),round(half[0]/np.sqrt(hc[0,0]),2),
             round(alt[1]/np.sqrt(ac[1,1]),2),round(shifts[np.argmax(profile)],2)]
if __name__=='__main__':
    out = csv.writer(sys.stdout)
    out.writerow('star sector sample cadence_min exposures days deficit_e_s se_e_s ratio half_phase_ratio odd_even_ratio best_shift_min'.split())
    root=Path(sys.argv[2] if len(sys.argv)>2 else 'cutouts')
    root.mkdir(exist_ok=True)
    for row in csv.DictReader(open(sys.argv[1])):
        key=row['star'].split()[-1][:5]
        if len(key)!=5 or not key.startswith('J') or not key[1:].isdigit():
            raise ValueError('Invalid star identifier')
        path=root/f"{key}_s{int(row['sector'])}.zip"
        if not path.exists():
            url='https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={cutout_ra_deg}&dec={cutout_dec_deg}&y=11&x=11&units=px&sector={sector}&product=SPOC'.format(**row)
            with urllib.request.urlopen(url,timeout=180) as response:
                data=response.read()
                if not zipfile.is_zipfile(io.BytesIO(data)):
                    raise ValueError('Invalid response for '+url)
                path.write_bytes(data)
        out.writerow(check(row,path))
        sys.stdout.flush()
