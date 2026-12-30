"""From Gemini's raw recordings to red-map.csv and blue-map.csv: python3 make_maps.py  (12 files of about 130 MB, one after the other, each deleted after use; needs numpy, scipy, astropy, curl)"""
import os, subprocess, time
import numpy as np
from astropy.io import fits
import speckle as s
URL = 'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/gemini:GEMINI/%s.fits'
for color in ('red', 'blue'):
    spectra = []
    for number in range(255, 261):
        subprocess.run(['curl', '-sSf', '-L', '--max-redirs', '3', '-o', 'one.tmp', URL % ('N20250218A0%d%s' % (number, color[0]))], check=True)
        with fits.open('one.tmp', memmap=False) as h:
            pictures = [q for q in h if q.data is not None][0].data
        os.remove('one.tmp')
        spectra.append(s.reduce(pictures)[0])
        time.sleep(5)
    m = s.response(spectra)
    np.savetxt(color + '-map-new.csv', np.rint(m[256:347, 166:347] * 1e5).astype(int), fmt='%d', delimiter=',')
    print(color, 'strongest spot (x, y, height, scatters):', s.peaks(m))
