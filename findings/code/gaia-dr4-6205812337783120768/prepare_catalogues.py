"""Makes gaia.csv and panstarrs.csv.
usage: python prepare_catalogues.py EPOCH_PHOTOMETRY.csv PS1_DETECTIONS.csv OUTFOLDER    (needs numpy, astropy)
EPOCH_PHOTOMETRY: Gaia DR4 DataLink, EPOCH_PHOTOMETRY of source 6205812337783120768. PS1_DETECTIONS: MAST, Pan-STARRS DR2 detection table, objID 70882242410118661.
Gaia times (TCB) are turned into TDB; Pan-STARRS mid-exposure times (UTC, Haleakala) into BJD(TDB). Pan-STARRS magnitudes: 8.90 - 2.5 log10(psfFlux in Jy)."""
import sys, csv, numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord, EarthLocation
import astropy.units as u
g = list(csv.DictReader(open(sys.argv[1]))); p = list(csv.DictReader(open(sys.argv[2])))
with open(sys.argv[3] + '/gaia.csv', 'w') as o:
    print('bjd_tdb,g_mag,g_flux_e_per_s,g_flux_error,bp_mag,rp_mag', file=o)
    for r in sorted(g, key=lambda r: float(r['g_obs_time'])):
        flags = [int(q) for q in r['phot_ccd_proc_flags'].strip('()').split(',')]
        if int(r['transit_proc_flags']) & 0xF800 or any(q & 0x110 for q in flags[:10]) or int(r['g_n_obs']) < 3: print('flagged pass left out', r['g_obs_time'], file=sys.stderr); continue
        t = float(r['g_obs_time']) + 2455197.5; t -= 1.550519768e-8*(t - 2443144.5003725)
        print(f"{t:.5f},{float(r['g_mag']):.3f},{float(r['g_flux']):.1f},{float(r['g_flux_error']):.1f},{r['bp_mag'][:6]},{r['rp_mag'][:6]}", file=o)
sc = SkyCoord(224.240995, -30.926377, unit='deg'); loc = EarthLocation.from_geodetic(-156.2559*u.deg, 20.7082*u.deg, 3055*u.m)
with open(sys.argv[3] + '/panstarrs.csv', 'w') as o:
    print('utc_mid,bjd_tdb,band,mag,error,exposure_s,seeing_arcsec', file=o)
    for r in sorted(p, key=lambda r: float(r['obsTime'])):
        t = Time(float(r['obsTime']), format='mjd', scale='utc', location=loc); b = (t.tdb + t.light_travel_time(sc)).jd; f, e = float(r['psfFlux']), float(r['psfFluxErr'])
        print(f"{t.isot[:16]},{b:.5f},{'?grizy'[int(r['filterID'])]},{8.90-2.5*np.log10(f):.3f},{1.0857*e/f:.3f},{float(r['expTime']):.0f},{float(r['psfMajorFWHM']):.2f}", file=o)
