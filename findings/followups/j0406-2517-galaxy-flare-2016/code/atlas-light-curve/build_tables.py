"""From the downloaded files to the three input tables. Usage: python build_tables.py ATLAS_FILE GAIA_EPOCHS PASSBAND_FOLDER
ATLAS_FILE: answer of the ATLAS forced photometry server for RA 61.53504, Dec -25.29686, difference images.
GAIA_EPOCHS: gaia_epochs.csv of the parent entry. PASSBAND_FOLDER: gaia_passbands.csv of the parent entry, and cyan.txt and orange.txt
(Misc/Atlas.cyan and Misc/Atlas.orange of the SVO Filter Profile Service). Needs numpy."""
import csv, sys
import numpy as np
raw, gaia, pb = sys.argv[1:4]
R = [l.split() for l in open(raw) if not l.startswith('#')]
with open('atlas_exposures.csv', 'w') as o:
    o.write('mjd,filter,flux_uJy,err_uJy,chi_n,x,y,seeing_px,limit_5sig_mag,sky_mag,exposure\n')
    for r in R:
        assert len(r) == 19 and r[6] == '0'                      # the server's own error flag is 0 in every row
        o.write(','.join([r[0], r[5], r[3], r[4], r[7], '%.0f' % float(r[10]), '%.0f' % float(r[11]), r[12], r[16], r[17], r[18]]) + '\n')
with open('gaia_g.csv', 'w') as o:
    o.write('mjd,g_flux,g_err\n'); n = 0
    for r in csv.DictReader(open(gaia)): o.write('%s,%s,%s\n' % (r['mjd'], r['g_flux'], r['g_err'])); n += 1
G = np.genfromtxt(pb + '/gaia_passbands.csv', delimiter=',', names=True); c, r = np.loadtxt(pb + '/cyan.txt'), np.loadtxt(pb + '/orange.txt')
with open('passbands.csv', 'w') as o:
    o.write('nm,gaia_G,atlas_cyan,atlas_orange\n')
    for l, g in zip(G['nm'], G['G']): o.write('%d,%.4g,%.4g,%.4g\n' % (l, g, np.interp(l, c[:, 0]/10, c[:, 1], 0, 0), np.interp(l, r[:, 0]/10, r[:, 1], 0, 0)))
print(len(R), 'ATLAS exposures,', n, 'Gaia passes,', len(G), 'steps of the passbands')
