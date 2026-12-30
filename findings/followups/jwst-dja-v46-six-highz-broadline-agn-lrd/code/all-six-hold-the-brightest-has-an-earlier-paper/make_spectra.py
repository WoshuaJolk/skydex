"""make_spectra.py FOLDER : makes spectra.csv, the pieces of the spectra that fit.py needs, from the public files listed in objects.csv.
The files belong to the DAWN JWST Archive (msaexp reductions, version 4). One that isn't in FOLDER yet is loaded once from the archive's
public address, five seconds apart, and the program stops if the server refuses. Needs numpy and astropy.
Wavelengths in micrometers as observed, light and error in microjansky, both as in the files. Places without data are left out."""
import csv, os, re, sys, time, urllib.request
import numpy as np
from astropy.io import fits
HERE = os.path.dirname(os.path.abspath(__file__))
ADDRESS = 'https://s3.amazonaws.com/msaexp-nirspec/extractions/%s/%s.spec.fits'
ALPHA, BETA = (6380, 6750), (4780, 5080)          # around H-alpha; around H-beta with oxygen (wavelengths at rest, in angstroms)
PIECES = dict(six=[ALPHA, BETA], second=[BETA], coarse=[(6200, 6950)], known=[ALPHA], ordinary=[ALPHA])

folder = sys.argv[1]; rows = []
for r in csv.DictReader(open(os.path.join(HERE, 'objects.csv'))):
    path = os.path.join(folder, r['file'] + '.spec.fits')
    if not os.path.exists(path):
        urllib.request.urlretrieve(ADDRESS % (re.sub(r'_(g\d+\w|prism)-.*', '', r['file']), r['file']), path); time.sleep(5)   # an error (403, 429) ends the program
    d = fits.getdata(path, 'SPEC1D'); rest = d['wave'] * 1e4 / (1 + float(r['redshift']))
    good = np.isfinite(d['flux']) & np.isfinite(d['err']) & (d['err'] > 0)
    for low, high in PIECES[r['kind']]:
        for i in np.flatnonzero(good & (rest > low) & (rest < high)): rows.append((r['file'], '%.7f' % d['wave'][i], '%.6g' % d['flux'][i], '%.5g' % d['err'][i]))
with open(os.path.join(HERE, 'spectra.csv'), 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(('file', 'micrometers', 'microjansky', 'error')); w.writerows(rows)
print(len(rows), 'points')
