"""Compare published xCOLD GASS Figure 5 marker positions to release fields.

Only coordinates of axes and markers are read. The PDF parser is specific
to one frozen version of the final journal article, not a generic reader.
Requires Python 3.10+, astropy, numpy, pandas, matplotlib and curl. Run with --fetch or --data.
"""
from pathlib import Path
import subprocess
import argparse
import hashlib
import re
import zlib

import numpy as np
from astropy.table import Table

C = 299792.458
INPUTS = {
    'saintonge-2017.pdf': (
        'https://api.research-repository.uwa.edu.au/ws/portalfiles/portal/105313981/Full_text.pdf',
        'f37a788038cb5c8c9ee012c8561dcca1d3681ff1b11fd7c4ca0478549507aba1'),
    'xCOLDGASS_PubCat.fits': (
        'https://www.iram.fr/ILPA/LP008/xCOLDGASS_PubCat.fits',
        '81d67c6d1b8f76c2e6eabd63ad163101ff4778f3aee2eac6ae3925161334bd40'),
}
# Visible labels in Figure 5, read from left to right in each row.
IDS = [114113, 109050, 122002, 113141,
       123006, 123010, 3261, 11956,
       11340, 56312, 10850, 51276,
       31592, 39548, 36169, 4045,
       3981, 4048, 11845, 11223,
       3519, 24183, 1977, 3962,
       11311, 41783, 11295, 4030]


def files(data, fetch):
    data.mkdir(exist_ok=True, parents=True)
    for name, (url, digest) in INPUTS.items():
        path = data/name
        if not path.exists() and fetch:
            body = subprocess.check_output([
                'curl', '-q', '-fsSL', '--proto', '=https', '--proto-redir', '=https',
                '--max-time', '90', '--max-filesize', '6000000', url])
            if hashlib.sha256(body).hexdigest() != digest:
                raise ValueError(f'New version or incomplete download of {name}')
            path.write_bytes(body)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f'Unexpected version of {name}')


def positions(pdf):
    # Direct coordinates (points) from the publisher PDF, p. 7, object 318.
    data = pdf.split(b'\n318 0 obj', 1)[1].split(b'stream\r\n', 1)[1]
    page = zlib.decompress(data[:87111]).decode('latin1')
    # Straight horizontal axes with both endpoints in view. The bottom row
    # has both lower and upper edges. Identify one lower edge per panel.
    frames = re.findall(r'q 1 0 0 1 ([.\d]+) ([.\d]+) cm 0 0 m\n(107\.\d*) 0 l', page)
    frames = np.asarray(frames, dtype=float)
    parts = page.split('.58824 .58824 .58824 RG\n')[1:]
    assert len(parts) == len(IDS)
    for n, part in enumerate(parts):
        # Gray dashed, blue dashed, solid red (translated origin), blue dots.
        g = part.split('0 0 0 RG')[0].splitlines()
        assert g[0].startswith('.883 w [11.775 5.8877')
        assert g[4] == g[15] == '0 .38039 1 RG'
        assert g[5].startswith('1.472 w [5.8877 5.8877')
        assert g[9] == '1 .047059 0 RG' and g[10] == '.589 w [] 0 d'
        assert g[11].startswith('q 1 0 0 1 ') and g[11].endswith(' cm 0 0 m')
        assert g[16].startswith('1.472 w [1.1775 2.9439')
        gray, y = map(float, g[1].split()[:2])
        blue, lo, hi = [float(g[i].split()[0]) for i in (6, 17, 19)]
        red = float(g[11].split()[5])
        row, col = divmod(n, 4)
        axis = frames[np.abs(frames[:, 1] - y) < .05]
        assert len(axis) == 4 and np.all(np.diff(axis[:, 0]) > 120)
        left, _, width = axis[col]
        assert abs(y - (684.65 - 67.23 * row)) < .1
        # Endpoints of the horizontal axis are −1000 and +1000 km/s.
        scale = 2000/width
        zero = left + width/2
        assert abs(gray-zero)*scale < .4
        assert abs(.5*(lo+hi)-blue)*scale < .6
        yield ((gray-zero)*scale, (red-zero)*scale, (blue-zero)*scale, (hi-lo)*scale)


def audit(data):
    catalog = Table.read(data/'xCOLDGASS_PubCat.fits').to_pandas().set_index('ID')
    assert catalog.index.is_unique and set(catalog[catalog.FLAG_APEX == 1].index) == set(IDS)
    d = catalog.loc[IDS].copy()
    d['row'] = np.arange(len(d))//4 + 1
    d['col'] = np.arange(len(d))%4 + 1
    markers = ['gray', 'red', 'blue', 'dotted_width']
    d[markers] = np.array(list(positions((data/'saintonge-2017.pdf').read_bytes())))
    paired = (d.FLAG_CO == 1) & (d.Z_CO > 0)
    assert d.index[~paired].tolist() == [11956]
    for col, label in [('ZCO_APEX', 'apex_offset'), ('Z_CO', 'iram_offset')]:
        d[label] = C*(d[col].astype(float)-d.Z_SDSS)
    d.loc[~paired, 'iram_offset'] = np.nan
    d['iram_width'] = d.WCO.astype(float).where(paired)
    d['apex_width'] = d.WCO_APEX.astype(float)
    cols = ['row', 'col'] + markers + ['iram_offset', 'iram_width', 'apex_offset', 'apex_width']
    out = d[cols].copy()
    print('All quantities in km/s, centers relative to the midpoint of the labeled x-axis')
    for a, b in [('gray', None), ('red', None), ('red', 'iram_offset'),
                 ('blue', 'apex_offset'), ('dotted_width', 'iram_width'),
                 ('dotted_width', 'apex_width')]:
        delta = abs(out[a] - (0 if b is None else out[b])).dropna()
        print(f'{a} vs {b or "zero"}   n = {len(delta)}, median = {delta.median():.3f}, '
              f'max = {delta.max():.3f}, <1 = {(delta < 1).sum()}, >20 = {(delta > 20).sum()}')
    print(out.loc[[31592, 36169, 4030, 11956]].round(2).to_string())
    return out


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--data', type=Path, default=Path('xcoldgass-data'))
    cli.add_argument('--fetch', action='store_true')
    cli.add_argument('--output', type=Path, default=Path('markers.csv'))
    args = cli.parse_args()
    files(args.data, args.fetch)
    audit(args.data).to_csv(args.output, float_format='%.4f')
