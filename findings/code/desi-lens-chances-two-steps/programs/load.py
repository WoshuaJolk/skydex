"""Makes data/candidates.csv from the authors' table. The chances are filled in by chances.py.

Get the table first: https://zenodo.org/records/17795798, file desi_single_fiber_strong_lens_vac.fits (3.3 MB)
python3 load.py desi_single_fiber_strong_lens_vac.fits
"""
import csv
import sys
import numpy as np
from astropy.table import Table
from lens import DATA

t = Table.read(sys.argv[1])
seen = set()
with open(DATA / 'candidates.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['row', 'name', 'desi_target_id', 'survey', 'repeat', 'z_near', 'z_far', 'speed_km_s', 'line_strength',
                'ring_arcsec', 'chance_listed'])
    for i, r in enumerate(t):
        text = lambda c: (r[c].decode() if isinstance(r[c], bytes) else str(r[c])).strip()
        measured = np.isfinite(r['VDISP']) and r['VDISP_IVAR'] > 0
        w.writerow([i + 1, text('NAME'), int(r['TARGETID']), text('SURVEY'), 'yes' if r['TARGETID'] in seen else '',
                    '%.6f' % r['Z'], '%.6f' % r['BGRND_Z'], '%.2f' % r['VDISP'] if measured else '',
                    '%.4f' % (r['AMP1'] + r['AMP2']), '%.6f' % r['EINSTEIN_RAD'], '%.6f' % r['LENS_PROBABILITY']])
        seen.add(r['TARGETID'])
print(len(t), 'rows,', len(seen), 'different galaxies')
