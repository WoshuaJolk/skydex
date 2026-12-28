#!/usr/bin/env python3
"""Read the DESI DR1 coadded spectrum of TARGETID 39632961930269432 (observed 2022-04-10) and measure the emission lines (desi_lines.csv).
Needs numpy, astropy, fsspec, aiohttp. Reads only the needed parts of the public file. A straight line is fitted to the continuum on both
sides of each line, other strong lines are masked, and the errors are scaled with the scatter of the continuum."""
import csv, os
import numpy as np
from astropy.io import fits
HERE = os.path.dirname(os.path.abspath(__file__)); C = 299792.458; Z = 0.2564; TID = 39632961930269432
URL = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/main/bright/95/9506/coadd-main-bright-9506.fits"
s = {}
with fits.open(URL, use_fsspec=True, fsspec_kwargs={"block_size": 4 << 20}) as h:
    i = int(np.where(h["FIBERMAP"].data["TARGETID"] == TID)[0][0])
    for b in "BRZ": s[b] = [np.asarray(h[f"{b}_{k}"].data if k == "WAVELENGTH" else h[f"{b}_{k}"].section[i, :], float) for k in ("WAVELENGTH", "FLUX", "IVAR")]
out = []
for name, l, hw in (("He II 4686", 4687, 45), ("Hbeta", 4862.7, 45), ("[O III] 5007", 5008.2, 12), ("[Fe XIV] 5303", 5304.5, 12), ("[Fe VII] 6087", 6088.6, 12), ("[Fe X] 6375", 6376.3, 12), ("Halpha", 6564.6, 45), ("[S II] 6716,6731", 6725, 12)):
    for b in "BRZ":
        x, f, iv = s[b]; x = x / (1 + Z)
        if l - 90 < x[0] or l + 90 > x[-1]: continue
        q = (abs(x - l) < hw) & (iv > 0); c = (abs(x - l) > hw + 4) & (abs(x - l) < hw + 50) & (iv > 0)
        for m in (6376, 6564.6, 4862.7, 5008, 4960, 5304, 4687, 4642, 6300):
            if abs(m - l) > 5: c &= abs(x - m) > 18
        y = f - np.polyval(np.polyfit(x[c] - l, f[c], 1), x - l); dx = np.gradient(x); k = np.std((y * np.sqrt(iv))[c])
        F = (y * dx)[q].sum() * (1 + Z); E = np.sqrt((dx[q] ** 2 / iv[q]).sum()) * (1 + Z) * k
        out.append([name, b, round(F, 1), round(E, 1), round(F / E, 1), round(((x * y)[q].sum() / y[q].sum() / l - 1) * C) if F > 3 * E else ""]); break
with open(os.path.join(HERE, "desi_lines.csv"), "w", newline="") as o:
    w = csv.writer(o); w.writerow("line arm flux_1e-17_erg_s_cm2 err sigma velocity_kms".split()); w.writerows(out)
