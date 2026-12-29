"""orbits.py EVENTS NICER_AREA SWIFT_AREA : the flare of 6 March 2025 in NICER, orbit by orbit. Writes nicer-orbits.csv. Needs numpy and astropy.
EVENTS: the public file ni7716010103_0mpu7_cl.evt.gz (https://nasa-heasarc.s3.amazonaws.com/nicer/data/obs/2025_03/7716010103/xti/event_cl/).
NICER_AREA, SWIFT_AREA: the observatories' own tables of effective area, nixtiaveonaxis20170601v005.arf and swxpc0to12s6_20010101v013.arf.
Columns kev_...: photons in that range of energy. as_swift_per_1000s: what Swift would count of the same light in 1,000 seconds (0.3 to 8 keV),
every photon weighted with Swift's area over NICER's area at its energy."""
import csv, sys
import numpy as np
from astropy.io import fits

def area(name):
    t = [h for h in fits.open(name) if h.name == 'SPECRESP'][0].data
    return (t['ENERG_LO'] + t['ENERG_HI']) / 2, t['SPECRESP']

BANDS = ((0.35, 1.2), (1.2, 2.5), (2.5, 5), (5, 10), (12, 15))
h = fits.open(sys.argv[1]); H = h['EVENTS'].header; time = h['EVENTS'].data['TIME']; kev = h['EVENTS'].data['PI'] / 100.; good = h['GTI'].data
zero = H['MJDREFI'] + H['MJDREFF'] + H['TIMEZERO'] / 86400
weight = np.interp(kev, *area(sys.argv[3])) / np.interp(kev, *area(sys.argv[2]))
with open('nicer-orbits.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['mjd_middle', 'seconds'] + ['kev_%g_%g' % b for b in BANDS] + ['as_swift_per_1000s'])
    for a, b in zip(good['START'], good['STOP']):
        k = (time >= a) & (time <= b)
        w.writerow(['%.5f' % (zero + (a + b) / 2 / 86400), '%.0f' % (b - a)] + [int((k & (kev >= x) & (kev < y)).sum()) for x, y in BANDS]
                   + ['%.1f' % (1000 * weight[k & (kev >= 0.3) & (kev < 8)].sum() / (b - a))])
