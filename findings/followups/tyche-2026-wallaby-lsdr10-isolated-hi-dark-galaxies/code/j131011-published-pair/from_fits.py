"""Verify the J131011-112257 radio tables and masked peaks with standard Python 3.10+.

Usage: python3 from_fits.py CUBE.fits MASK.fits
Keep optical.csv, lines.csv and channels.csv beside the script. Optical centers
are inputs from the Legacy Surveys, not quantities measured in the radio cube.
"""
import csv
import hashlib
from math import asin, atan2, cos, degrees, dist, exp, fsum, isfinite, log, radians, sin, sqrt
from pathlib import Path
import struct
import sys

HERE = Path(__file__).resolve().parent
W, H, N = 45, 43, 74
SIZE = W * H
RA0, DEC0, V0, W20 = 197.546688, -11.382672, 7258.4, 144.2


def require(test, reason):
    if not test:
        raise ValueError(reason)


def fits(path, digest, bits):
    """Read just the two pinned, unscaled SIN-projected primary arrays."""
    raw = Path(path).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == digest, 'Wrong file or digest: ' + str(path))
    hdr = {}
    for i in range(0, len(raw), 80):
        line = raw[i:i+80].decode('ascii')
        key = line[:8].strip()
        if key == 'END':
            break
        if line[8:10] == '= ':
            value = line[10:].split('/')[0].strip()
            try:
                hdr[key] = float(value)
            except ValueError:
                hdr[key] = value.strip("'").strip()
    start = (i // 2880 + 1) * 2880
    require(hdr['BITPIX'] == bits and
            [hdr['NAXIS'+a] for a in '123'] == [W, H, N], 'Array layout')
    body = struct.unpack_from('>' + str(N * SIZE) + {-32: 'f', 8: 'B'}[bits], raw, start)
    return hdr, [body[j:j+SIZE] for j in range(0, len(body), SIZE)]


def table(name):
    with (HERE / name).open(newline='', encoding='utf8') as f:
        return list(csv.DictReader(f))


def offset(ra, dec):
    return ((ra - RA0) * cos(radians(DEC0)) * 3600, (dec - DEC0) * 3600)


def sky(h, x, y):
    # Invert the native SIN projection, with 1-based FITS reference pixels.
    u = radians((x + 1 - h['CRPIX1']) * h['CDELT1'])
    v = radians((y + 1 - h['CRPIX2']) * h['CDELT2'])
    w = sqrt(1 - u*u - v*v)
    d = radians(h['CRVAL2'])
    ra = h['CRVAL1'] + degrees(atan2(u, w*cos(d) - v*sin(d)))
    dec = degrees(asin(v*cos(d) + w*sin(d)))
    return offset(ra, dec)


def match(row, key, expected, epsilon):
    require(abs(float(row[key]) - expected) <= epsilon,
            f"{key} mismatch: {row[key]} vs {expected}")


def main(cube_path, mask_path):
    h, cube = fits(cube_path, 'f80c82c0635c1dba37a1a708b306dffd0a6bc066c71e0ea44bbb7859beaf5641', -32)
    m, mask = fits(mask_path, 'ede17a99481d8dc88415d6608e2c0c6a1fd5ccf6509f26a810f277acedba7079', 8)
    require(all(m[k+a] == h[k+a] for k in ('CRPIX','CDELT','CRVAL') for a in '123'), 'Grid mismatch')
    require(all(isfinite(t) for plane in cube for t in plane), 'Nonfinite data')
    require(all(t in (0,1) for plane in mask for t in plane), 'Nonbinary mask')
    coords = [sky(h, j % W, j // W) for j in range(SIZE)]
    freq = [h['CRVAL3'] + (k + 1 - h['CRPIX3']) * h['CDELT3'] for k in range(N)]
    vel = [299792.458 * (h['RESTFRQ']/f - 1) for f in freq]
    select = [k for k in range(N) if abs(vel[k] - V0) <= W20/2]
    low = [k for k in select if vel[k] < V0]
    high = [k for k in select if vel[k] >= V0]
    require((len(low), len(high)) == (18, 17), 'Unexpected split')

    def mean_map(indices):
        return [1000 * fsum(cube[k][j] for k in indices) / len(indices) for j in range(SIZE)]

    a, b = mean_map(low), mean_map(high)
    rows = table('channels.csv')
    require(len(rows) == SIZE, 'Map dimensions')
    for j, row in enumerate(rows):
        require((int(row['x']), int(row['y'])) == (j % W, j // W), 'Map pixel order')
        match(row, 'east', coords[j][0], 1e-6)
        match(row, 'north', coords[j][1], 1e-6)
        match(row, 'low_mJy_beam', a[j], 1e-8)
        match(row, 'high_mJy_beam', b[j], 1e-8)

    # Separately sum signed emission over the full survey mask. Select the two
    # strongest interior 8-neighbor peaks with separation of at least 30 arcsec.
    image = [fsum(cube[k][j] * mask[k][j] for k in range(N)) for j in range(SIZE)]
    peaks = [j for j in range(SIZE) if 0 < j % W < W-1 and 0 < j // W < H-1
             and all(image[j] > image[j+t] for t in (-W-1,-W,-W+1,-1,1,W-1,W,W+1))]
    first = max(peaks, key=image.__getitem__)
    second = max((j for j in peaks if dist(coords[first], coords[j]) >= 30), key=image.__getitem__)
    require(first == b.index(max(b)) and second == a.index(max(a)), 'Masked/unmasked mismatch')

    hosts = sorted(table('optical.csv'), key=lambda t: float(t['ra']))
    require([s['objid'] for s in hosts] == ['4775','5253'], 'Optical IDs')
    lines = table('lines.csv')
    require(len(lines) == N, 'Wrong spectrum length')
    for k, row in enumerate(lines):
        require(int(row['k']) == k, 'Channel order')
        match(row, 'velocity', vel[k], 1e-7)
    for label, t, peak in zip(('nw','se'), hosts, (first, second)):
        p = offset(float(t['ra']), float(t['dec']))
        weights = [exp(-4*log(2)*(dist(q, p)/30)**2) for q in coords]
        norm = fsum(weights)
        samples = [1000 * fsum(x*w for x,w in zip(plane, weights))/norm for plane in cube]
        for row, sample in zip(lines, samples):
            match(row, label+'_mJy_beam', sample, 1e-8)
        v = fsum(vel[k]*samples[k] for k in select) / fsum(samples[k] for k in select)
        print(f'{label.upper()} masked and unmasked peak (x,y) = ({peak % W},{peak // W}), '
              f'{dist(coords[peak],p):.3f} arcsec from optical center, mean {v:.3f} km/s')
    print(f'Verified both {W} x {H} maps and both {N}-channel spectra.')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Usage: python3 from_fits.py CUBE.fits MASK.fits')
    main(*sys.argv[1:])
