"""Compare two DSS archives in integer scan coordinates. Python standard library."""
import argparse
import csv
import hashlib
from pathlib import Path
import time
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent


def read_url(url, filename, live=False):
    if live:
        time.sleep(1.5)
        with urlopen(url, timeout=60) as f:
            data = f.read(2_000_001)
    else:
        data = (HERE / filename).read_bytes()
    if len(data) > 2_000_000 or not data.startswith(b'SIMPLE'):
        raise ValueError(f'Expected a small FITS image from {url}')
    return data


def fits16(data):
    """Read these primary 2D unscaled signed 16-bit FITS arrays only."""
    h = {}
    for k in range(0, len(data), 80):
        card = data[k:k+80].decode('ascii')
        key = card[:8].strip()
        if key == 'END':
            start = ((k + 80 + 2879) // 2880) * 2880
            break
        if card[8:10] == '= ':
            text = card[10:].lstrip()
            h[key] = text[1:].split("'")[0].strip() if text.startswith("'") else text.split('/')[0].strip()
    else:
        raise ValueError("FITS END card missing")
    if (int(h['BITPIX']), int(h['NAXIS']), float(h.get('BZERO',0)), float(h.get('BSCALE',1))) != (16,2,0,1):
        raise ValueError('Unexpected image type or scaling')
    nx, ny = int(h['NAXIS1']), int(h['NAXIS2'])
    pixels = data[start:start+2*nx*ny]
    if len(pixels) != 2*nx*ny:
        raise ValueError('Truncated FITS array')
    return h, nx, ny, pixels


def cut(pixels, nx, x, y, w, h):
    return b''.join(pixels[2*(nx*row+x):2*(nx*row+x+w)] for row in range(y,y+h))


def identical(a,b):
    if len(a) != len(b):
        raise ValueError('Unequal byte counts')
    return sum(a[k:k+2] == b[k:k+2] for k in range(0,len(a),2))


def check(row, live=False):
    raw_eso = read_url(row['eso_url'], row['eso_file'], live)
    raw_st = read_url(row['stsci_url'], row['stsci_file'], live)
    e, nx, ny, large = fits16(raw_eso)
    s, w, h, small = fits16(raw_st)
    dx = int(s['CNPIX1']) - int(e['CNPIX1'])
    dy = int(s['CNPIX2']) - int(e['CNPIX2'])
    if (s['REGION'],e['REGION'])!=('XJ434','XJ434'):
        raise ValueError('Unexpected sky region')
    if min(dx,dy) < 1 or dx+w >= nx or dy+h >= ny:
        raise ValueError('The specified scan region no longer fits')
    region = cut(large,nx,dx,dy,w,h)
    n = identical(region,small)
    unique = len(set(zip(small[::2],small[1::2])))
    count_x = identical(cut(large,nx,dx+1,dy,w,h),small)
    count_y = identical(cut(large,nx,dx,dy+1,w,h),small)
    return dict(
        field=row['field'],eso_plate=e['PLTLABEL'],eso_id=e['PLATEID'],
        eso_date=e['DATE-OBS'],eso_minutes=float(e['EXPOSURE']),
        stsci_plate=s['PLTLABEL'],stsci_id=s['PLATEID'],
        stsci_date=s['DATE-OBS'],stsci_minutes=float(s['EXPOSURE']),
        x=dx, y=dy, width=w, height=h, pixels=w*h, identical=n,
        original_x=int(s["CNPIX1"]), original_y=int(s["CNPIX2"]),
        equal_plus_x=count_x, equal_plus_y=count_y, distinct_values=unique,
        eso_pixel_sha256=hashlib.sha256(region).hexdigest(),
        stsci_pixel_sha256=hashlib.sha256(small).hexdigest(),
        eso_file_sha256=hashlib.sha256(raw_eso).hexdigest(),
        stsci_file_sha256=hashlib.sha256(raw_st).hexdigest()
    )


def union_size(results):
    """Count distinct array positions across possibly overlapping rectangles."""
    rows = {}
    for r in results:
        x,y = r['original_x'],r['original_y']
        for j in range(y,y+r['height']):
            rows.setdefault(j,[]).append((x,x+r['width']))
    total = 0
    for intervals in rows.values():
        end = -1
        for a,b in sorted(intervals):
            total += max(0,b-max(a,end))
            end = max(end,b)
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true', help='Fetch current responses in memory')
    parser.add_argument('--first', action='store_true', help='Check only the first pair')
    parser.add_argument('--out', type=Path, help='Optional diagnostic CSV')
    args = parser.parse_args()
    with (HERE/'fields.csv').open() as f:
        rows = list(csv.DictReader(f))
    results = []
    for row in rows[:1] if args.first else rows:
        r = check(row,args.live)
        print(r['field'],r['eso_plate'],r['stsci_plate'],r['identical'],r['pixels'],r['eso_pixel_sha256'],flush=True)
        results.append(r)
    if args.out:
        with args.out.open('w',newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(results[0]))
            w.writeheader()
            w.writerows(results)
    print('Equal',sum(r['identical'] for r in results),'of',sum(r['pixels'] for r in results))
    print('Distinct scan coordinates',union_size(results))
    for r in results:
        if (r['eso_plate'],r['stsci_plate'],r['eso_id'],r['stsci_id']) != ('SJ01752','SJ07576','A1WR','A2N8'):
            raise ValueError('Plate metadata has changed')
        if (r['eso_date'],r['stsci_date'],r['eso_minutes'],r['stsci_minutes'])!=('1988/03/19','1998-01-01T11:52:00',90.,40.):
            raise ValueError('Observation metadata has changed')
        if r['pixels']!=r['identical'] or r['distinct_values']<100:
            raise ValueError('Pixel identity failed or field lacks variation')


if __name__=='__main__':
    main()
