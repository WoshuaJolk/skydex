"""Where was the companion during each GALEX visit, and how deep would an eclipse be? Needs numpy.
velocities.csv is copied from the follow-up gaia-sees-the-wobble (days from JD 2457936.875, corrected to the Sun)."""
import csv, os
from datetime import datetime, timezone
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(H + '/' + f)))
t, v, e = np.array([[float(r[k]) for k in ('day', 'velocity_km_s', 'error_km_s')] for r in rd('velocities.csv')]).T
def fit(P):
    A = np.c_[np.ones(len(t)), np.cos(2*np.pi*t/P), np.sin(2*np.pi*t/P)]; c = np.linalg.lstsq(A/e[:, None], v/e, rcond=None)[0]; return c, (((v - A@c)/e)**2).sum()
G = np.linspace(.661595, .661615, 2001); P = G[np.argmin([fit(p)[1] for p in G])]; c = fit(P)[0]
T = -np.arctan2(c[1], c[2])/(2*np.pi)*P      # star turns from approaching to receding = star nearest to us = companion behind it
print(f'P = {P:.7f} d, half swing {np.hypot(c[1], c[2]):.1f} km/s')
def suntime(jd):                             # light travel time to the centre of the Sun (seconds would do)
    r = np.radians; g = r(357.528 + .9856003*(jd - 2451545)); L = r(280.460 + .9856474*(jd - 2451545)) + r(1.915)*np.sin(g); o = r(23.44); a, d = r(200.194), r(7.024)
    return jd - 499/86400*(np.cos(L)*np.cos(d)*np.cos(a) + np.cos(o)*np.sin(L)*np.cos(d)*np.sin(a) + np.sin(o)*np.sin(L)*np.sin(d))
for r in rd('galex_visits.csv'):
    jd = (datetime.fromisoformat(r['start_utc']).replace(tzinfo=timezone.utc).timestamp() + float(r['exposure_s'])/2)/86400 + 2440587.5
    y = (suntime(jd) - 2457936.875 - T)/P; print(f"  {r['visit']:28s} {r['band']} {r['mag_ab']} +/- {r['mag_err']}  phase {y % 1:.3f} +/- {abs(y)*1.5e-6/P:.3f} (0 = companion behind the star)")
print('Eclipse depth for a 0.90 Msun hydrogen white dwarf (system: M_FUV 14.80, M_NUV 12.22, M_RP 5.54)')
for r in rd('white_dwarf_models.csv'):
    if r['mass'] == '0.90' and r['atmosphere'] == 'hydrogen' and r['teff_K'] in ('9000', '10000', '11000'):
        f, n, q = (10**(-.4*(float(r[k]) - m)) for k, m in (('M_FUV', 14.80), ('M_NUV', 12.217), ('M_RP', 5.535))); print(f"  {r['teff_K']} K: FUV {100*f:.0f} %, NUV {100*n:.0f} %, red light {1e6*q:.0f} parts per million")
for i in (79, 80, 82):
    b, s = 3.78*np.cos(np.radians(i)), 3.78*np.sin(np.radians(i)); print(f'  tilt {i} degrees: eclipse lasts {P*1440/np.pi*np.arcsin(np.sqrt(.759**2 - b*b)/s):.0f} minutes')
if os.environ.get('TEST'): print('Agola T0 relative to companion hidden:', round(((736.272722458 + 2457000 - 2457936.875 - T)/P) % 1, 3))
