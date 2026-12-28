"""Remeasure selected trails in DSS cutouts. Download only if --fetch is specified."""
import argparse
import csv
from datetime import datetime, timedelta
from pathlib import Path
import time
from urllib.parse import urlencode
from urllib.request import urlopen
import warnings

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS, FITSFixedWarning
from scipy.interpolate import CubicSpline
from scipy.ndimage import map_coordinates

ROOT = Path(__file__).resolve().parent
SIDES = [*range(-75, -10, 4), *range(11, 76, 4)]
warnings.filterwarnings('ignore', category=FITSFixedWarning)


def read(name):
    with (ROOT / name).open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def urls(r):
    t = datetime.fromisoformat(r['tested_start_UT'])
    exp = int(r['exposure_min'])
    def stamp(minutes):
        return (t + timedelta(minutes=minutes)).strftime("'%Y-%m-%d %H:%M'")
    args = dict(format='text', COMMAND="'"+r['asteroid']+";'", CENTER="'675@399'",
                OBJ_DATA='NO', MAKE_EPHEM='YES', EPHEM_TYPE='OBSERVER',
                START_TIME=stamp(-45), STOP_TIME=stamp(exp+45), STEP_SIZE="'5 m'",
                QUANTITIES="'1'", ANG_FORMAT='DEG', EXTRA_PREC='YES', CSV_FORMAT='YES',
                CAL_FORMAT='CAL', TIME_DIGITS='MINUTES')
    query = urlencode(args).replace('+', '%20')
    band = {'F':'red', 'J':'blue', 'N':'ir'}[r['plate'][1]]
    cut = urlencode(dict(v='poss2ukstu_'+band, r=r['ra_deg'], d=r['dec_deg'],
                         e='J2000', h=r['height_arcmin'], w=r['width_arcmin'],
                         f='fits', c='gz', fov='NONE', v3=''))
    return ('https://ssd.jpl.nasa.gov/api/horizons.api?'+query,
            'https://archive.stsci.edu/cgi-bin/dss_search?'+cut)


def cached(path, url, fetch, marker):
    if not path.exists():
        if not fetch:
            raise FileNotFoundError(f'{path} is missing. Supply --fetch to retrieve it.')
        with urlopen(url, timeout=60) as response:
            result = response.read()
        if marker not in result:
            raise ValueError('Unexpected archive response for ' + path.name)
        path.write_bytes(result)
        time.sleep(1)
    return path


def load(r, cache, fetch=False):
    label, n = r['plate'], r['asteroid']
    if not n.isdigit() or not label.isalnum():
        raise ValueError('Invalid plate or asteroid identifier')
    key = label + ('log' if r['trial']=='log date' else '') + '-' + n
    suffix = '-offset' if int(r['width_arcmin'])>4 else ''
    jpl, dss = urls(r)
    text = cached(cache/(key+'.txt'), jpl, fetch, b'$$EOE').read_text()
    if 'Center-site name: Palomar Mountain' not in text or 'Target body name: '+n+' ' not in text:
        raise ValueError('Check Horizons target and site for '+key)
    table = text.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()
    t = datetime.fromisoformat(r['tested_start_UT'])
    # Last columns are astrometric RA and Dec, followed by an empty field.
    times, ra, dec = [], [], []
    for v in csv.reader(table):
        stamp = datetime.strptime(v[0].strip(), '%Y-%b-%d %H:%M')
        times.append((stamp-t).total_seconds()/60)
        ra.append(float(v[-3]))
        dec.append(float(v[-2]))
    exp = int(r['exposure_min'])
    if min(times)>-30 or max(times)<exp+30:
        raise ValueError('Insufficient time coverage for '+key)
    file = cached(cache/(key+suffix+'.fits.gz'), dss, fetch, b'\x1f\x8b')
    with fits.open(file) as hdus:
        h = hdus[0].header
        if (h['PLATEID'], h['PLTLABEL'], h['EXPOSURE']) != (r['plate_id'], label, exp):
            raise ValueError('Archive returned another plate or exposure for '+key)
        im = hdus[0].data.astype(float)
        x, y = WCS(h).all_world2pix(ra, dec, 0)
    level = np.median(im)
    scale = 1.4826*np.median(np.abs(im-level))
    z = np.clip((im-level)/scale, -5, 12)
    return z, CubicSpline(times, np.c_[x, y])


def contrast(z, track, minutes, shifts):
    x, y = track(minutes).T
    dx, dy = track(minutes, 1).T
    nx, ny = -dy/np.hypot(dx, dy), dx/np.hypot(dx, dy)
    offsets = np.asarray(shifts)[:,None,None] + np.array([-1,0,1,-7,-6,-5,5,6,7])[None,:,None]
    strips = map_coordinates(z, [y+ny*offsets, x+nx*offsets], order=1, cval=np.nan)
    return strips[:,:3].mean(axis=1) - strips[:,3:].mean(axis=1)


def measure(r, cache, fetch=False):
    z, track = load(r, cache, fetch)
    exp = int(r['exposure_min'])
    C = contrast(z, track, np.arange(-30, exp+30)+0.5, [0]+SIDES)
    means = np.lib.stride_tricks.sliding_window_view(C, exp, axis=1).mean(axis=-1)
    scores = np.r_[means[0], means[1:,30]]
    if not np.isfinite(scores).all():
        raise ValueError('At least one comparison falls off the scan')
    curve = contrast(z, track, np.linspace(-0.36,1.36,250)*exp, [0])[0]
    return scores, curve


def key(r):
    return (r['plate'], r['asteroid'], r['trial'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--fetch', action='store_true', help='Fetch missing files one at a time')
    parser.add_argument('--plate', help='Restrict to one plate, for example SF06338')
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    saved = {key(r):r for r in read('scores.csv')}
    curves = {key(r):r for r in read('profiles.csv')}
    records = [r for r in read('tracks.csv') if not args.plate or args.plate==r['plate']]
    if not records:
        parser.error('No tracks selected')
    for r in records:
        k = key(r)
        scores, curve = measure(r, args.cache, args.fetch)
        for values, table in [(scores, saved), (curve, curves)]:
            if k in table:
                ref = np.array(list(table[k].values())[3:], dtype=float)
                if not np.allclose(values, ref, rtol=0, atol=0.0001):
                    raise ValueError(f'Changed measurement for {k}. Check the input versions.')
    print(f'Reproduced {len(records)} cutout tests on {len(set(r["plate"] for r in records))} plates.')
