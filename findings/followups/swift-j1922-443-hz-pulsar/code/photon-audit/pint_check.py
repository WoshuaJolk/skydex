#!/usr/bin/env python3
"""Compare the barycentre times of photons.py with the pulsar-timing package PINT, on the same photons and the same JPL DE440 file.

    pip install pint-pulsar naif-de440
    python3 pint_check.py CACHE_FOLDER          run audit.py with the same folder first
"""
import gzip, io, sys, tempfile
from pathlib import Path
import numpy as np
from astropy.io import fits
import naif_de440
import pint.logging
pint.logging.setup(level="ERROR")
import pint.event_toas as et
import pint.models as models
from pint.observatory.satellite_obs import get_satellite_observatory
from pint.solar_system_ephemerides import load_kernel

load_kernel("de440", path=naif_de440.de440)
MODEL = models.get_model(io.StringIO("PSR J1922-1716\nRAJ 19:22:36.996\nDECJ -17:17:01.068\nPOSEPOCH 60396\nF0 443.06\nPEPOCH 60396\n"
                                     "EPHEM DE440\nCLK TT(TAI)\nUNITS TDB\nPLANET_SHAPIRO N\n"))
cache, tmp = Path(sys.argv[1]), Path(tempfile.mkdtemp())
N, X = np.load(cache / "nicer.npz"), np.load(cache / "rxte.npz")
day = np.longdouble(86400)


def raw(pattern):
    b = next(cache.glob(pattern)).read_bytes()
    return gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b


def thinned(pattern, name):
    """About 1,500 photons of a file, written for PINT."""
    h = fits.open(io.BytesIO(raw(pattern)))
    i = [e.name.upper() for e in h].index(name)
    h[i] = fits.BinTableHDU(np.array(h[i].data[::max(1, len(h[i].data) // 1500)]).copy(), h[i].header)
    h.writeto(tmp / "ev.fits", overwrite=True)
    return str(tmp / "ev.fits")


def orbit(pattern, name):
    (tmp / "orb.fits").write_bytes(raw(pattern))
    get_satellite_observatory(name, str(tmp / "orb.fits"), overwrite=True)


def show(label, toas, ours):
    a, b = np.sort(MODEL.get_barycentric_toas(toas).to_value("day").astype(np.longdouble)), np.sort(ours)
    j = np.clip(np.searchsorted(b, a), 1, len(b) - 1)
    d = np.where(abs(b[j] - a) < abs(b[j - 1] - a), a - b[j], a - b[j - 1]) * day * 1000000
    print(f"{label}: {len(a)} photons, PINT minus ours: median {np.median(d):+.2f}, smallest {d.min():+.2f}, largest {d.max():+.2f} microseconds")


ref = N["ref"]
for o in (6204180101, 7204180108, 7204180118, 7204180138):
    orbit(f"*ni{o}.orb.gz", "nicer")
    t = et.get_NICER_TOAs(thinned(f"*{o}_0mpu7_cl.evt.gz", "EVENTS"), ephem="DE440", planets=False, include_bipm=False)
    s = N["obs"] == o
    show(f"NICER {o}", t, np.longdouble(ref[0]) + (np.longdouble(ref[1]) + (N["t"][s] + np.longdouble(1) * N["corr"][s]) / day))
orbit("*FPorbit_Day4311", "xte")
ref = X["ref"]
for k, f in enumerate(("SE7_1633f050-1633fe33", "SE7_16340680-163407d1")):
    t = et.get_RXTE_TOAs(thinned(f"*{f}*", "XTE_SE"), ephem="DE440", planets=False, include_bipm=False)
    show(f"RXTE {f}", t, np.longdouble(ref[0]) + (np.longdouble(ref[1]) + (X[f"t{k}"] + np.longdouble(1) * X[f"corr{k}"]) / day))
