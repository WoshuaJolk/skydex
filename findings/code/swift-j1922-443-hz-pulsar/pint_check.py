#!/usr/bin/env python3
"""Compare the barycentre times of j1922_pulsar.py with the pulsar-timing package PINT, photon by photon.

    pip install pint-pulsar skyfield-data jplephem numba requests
    python pint_check.py

Both sides use the JPL DE421 ephemeris. Prints PINT minus ours in microseconds for about 3,000 photons of each file.
"""
import io, os, sys, tempfile
import numpy as np
from astropy.io import fits
import skyfield_data
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import j1922_pulsar as J
import pint, pint.logging
import pint.event_toas as et
import pint.models as models
from pint.observatory.satellite_obs import get_satellite_observatory
from pint.solar_system_ephemerides import load_kernel

pint.logging.setup(level="ERROR")
load_kernel("de421", path=os.path.join(skyfield_data.get_skyfield_data_path(), "de421.bsp"))
MODEL = models.get_model(io.StringIO("""PSR J1922-1716
RAJ 19:22:36.996
DECJ -17:17:01.068
POSEPOCH 60396
F0 443.0618143
PEPOCH 60396.66988
EPHEM DE421
CLK TT(TAI)
UNITS TDB
PLANET_SHAPIRO N
"""))


def thin(raw, name, path):
    """Write the event file with only every k-th photon."""
    raw = J.gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
    with fits.open(io.BytesIO(raw)) as h:
        i = [e.name.upper() for e in h].index(name)
        k = max(1, len(h[i].data) // 3000)
        h[i].data = h[i].data[::k]
        h.writeto(path, overwrite=True)
    return k


def show(name, toas, ours):
    pint_t = np.sort(MODEL.get_barycentric_toas(toas).to_value("day").astype(np.longdouble))
    d = ((pint_t - np.sort(ours)) * 86400e6).astype(float)
    print(f"{name}: {len(d)} photons, PINT minus ours: median {np.median(d):+.2f}, smallest {d.min():+.2f}, largest {d.max():+.2f} microseconds", flush=True)


print("PINT", pint.__version__)
with tempfile.TemporaryDirectory() as W:
    ev, orb = os.path.join(W, "ev.fits"), os.path.join(W, "orb.fits")
    day = np.longdouble(86400)
    for month, obs in (("2024_02", "6204180101"), ("2024_02", "7204180101"), ("2024_03", "7204180120"), ("2024_06", "7204180138")):
        base = next(b for b in (f"nicer/data/obs/{m}/{obs}/" for m in (month, "2024_03", "2024_04", "2024_05", "2024_06")) if J.listing(b)[0])
        _, e, _ = J.one_nicer(base)
        k = thin(J.get(f"{base}xti/event_cl/ni{obs}_0mpu7_cl.evt.gz"), "EVENTS", ev)
        open(orb, "wb").write(J.gzip.decompress(J.get(f"{base}auxil/ni{obs}.orb.gz")))
        get_satellite_observatory("nicer", orb, overwrite=True)
        t = et.get_NICER_TOAs(ev, ephem="DE421", planets=False, include_bipm=False)
        mine = np.longdouble(J.NICER_REF) + (e["t"] + e["c"]) / day
        show("NICER " + obs, t, mine[::k])
    base = "xte/data/archive/AO10/P91430/91430-01-02-00/"
    raw = J.get(base + "orbit/FPorbit_Day4311")
    open(orb, "wb").write(J.gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)
    get_satellite_observatory("xte", orb, overwrite=True)
    for f in ("SE7_1633f050-1633fe33.evt.gz", "SE7_16340680-163407d1.evt.gz"):
        x = J.rxte_piece(("91430-01-02-00", f))[0]
        k = thin(J.get(base + "pca/" + f), "XTE_SE", ev)
        show("RXTE " + f[:-7], et.get_RXTE_TOAs(ev, ephem="DE421", planets=False, include_bipm=False), np.longdouble(J.RXTE_REF) + x[::k] / day)
