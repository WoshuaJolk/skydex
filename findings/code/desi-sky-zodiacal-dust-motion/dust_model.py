"""Doppler shift of sunlight scattered by dust on Kepler orbits, as seen from the Earth. Writes model_grid.csv and disc_models.csv.   uv run --with numpy,scipy python dust_model.py
A disc is a set of orbits: tilts and eccentricities drawn from Rayleigh distributions, sizes 0.25 to 5 au with density falling as r^-1.3, all other angles even.
At each point of the line of sight the density and the four possible velocities of every orbit are known exactly. Phase function: Hong (1985). Earth on a circle at 29.785 km/s."""
import numpy as np
from scipy.interpolate import RegularGridInterpolator
VE = 29.785
ANGLE = np.array([70, 85, 100, 115, 130, 145, 160, 172, 180.]); HEIGHT = np.array([.5, 5, 10, 15, 20, 25, 30, 36, 43, 50, 58, 66, 75, 86.])
DISCS = {'thin': (.12, 8), 'medium': (.3, 16), 'thick': (.35, 22)}          # (eccentricity scale, tilt scale in degrees); the mean tilt is 1.25 times the scale
phase = lambda c: sum(w*(1 - g*g)/(4*np.pi*(1 + g*g - 2*g*c)**1.5) for w, g in ((.665, .70), (.330, -.20), (.005, -.81)))
def disc(ecc, tilt, n, seed=1):
    r = np.random.default_rng(seed); a = .25 + 4.75*r.random(n); return a, np.clip(r.rayleigh(ecc, n), .01, .9), np.radians(np.clip(r.rayleigh(tilt, n), .5, 85)), a**.7
def shift(angle, height, a, e, i, weight, steps=50, far=4.5):
    """mean shift in km/s, positive = away; angle and height in degrees (evening side)"""
    t, b = np.radians(angle), np.radians(height); l = np.array([-np.cos(t)*np.cos(b), -np.sin(t)*np.cos(b), np.sin(b)]); s = np.linspace(0, 1, steps + 1)**2*far; ds = np.diff(s); s = (s[1:] + s[:-1])/2; I0 = I1 = 0.
    for sk, dk in zip(s, ds):
        P = np.array([1., 0, 0]) + sk*l; r = np.linalg.norm(P); u = P/r; sb = u[2]; cb = np.sqrt(1 - sb*sb); east = np.array([-u[1], u[0], 0])/cb; north = np.cross(u, east)
        vr2 = 2/r - 1/a - a*(1 - e*e)/r**2; lat2 = np.sin(i)**2 - sb*sb; k = (vr2 > 1e-4) & (lat2 > 1e-5)
        if not k.any(): continue
        vr = np.sqrt(vr2[k]); vt = np.sqrt(a[k]*(1 - e[k]**2))/r; ve = vt*np.cos(i[k])/cb; vn = np.sqrt(np.maximum(vt**2 - ve**2, 0)); dens = weight[k]/a[k]**1.5/(r*r*vr*np.sqrt(lat2[k])); light = dens*phase(-(u@l))/r**2*dk/4
        for x in (1, -1):
            for y in (1, -1):
                v = VE*(x*vr[:, None]*u + ve[:, None]*east + y*vn[:, None]*north); I0 += light.sum(); I1 += (light*(VE*x*vr + (v - np.array([0, VE, 0]))@l)).sum()
    return I1/I0
if __name__ == '__main__':
    from analyse import CELLS, table
    grid = lambda ecc, tilt, n: np.array([[shift(x, y, *disc(ecc, tilt, n)) for y in HEIGHT] for x in ANGLE])
    with open('model_grid.csv', 'w') as f:
        f.write('ecc_scale,tilt_scale,sun_angle,height,shift\n')
        for ecc in (.05, .12, .3):
            for tilt in (4, 8, 12, 16, 22, 30):
                V = grid(ecc, tilt, 1500); [f.write(f'{ecc},{tilt},{ANGLE[p]:.0f},{HEIGHT[q]},{V[p, q]:.2f}\n') for p in range(len(ANGLE)) for q in range(len(HEIGHT))]; print(ecc, tilt, flush=True)
    d = table('exposures.csv'); ad, ab = abs(d['dlon']), abs(d['beta']); use = np.isfinite(d['fit1']); G = {k: RegularGridInterpolator((ANGLE, HEIGHT), grid(*p, 3000)) for k, p in DISCS.items()}
    with open('disc_models.csv', 'w') as f:
        f.write('sun_angle_from,sun_angle_to,height_from,height_to,' + ','.join(DISCS) + '\n')
        for a, b, lo, hi in CELLS:
            q = use & (ad >= a) & (ad < b) & (ab >= lo) & (ab < hi); f.write(f'{a},{b},{lo},{hi},' + ','.join('%.1f' % sum(G[k](np.c_[ad[q & s], np.clip(ab[q & s], .5, 86)]).mean() for s in (d['dlon'] > 0, d['dlon'] < 0)) for k in DISCS) + '\n')
