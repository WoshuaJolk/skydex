"""How deep should the dip of December 2026 be, compared with that of February 2025? python depth_model.py  (numpy, scipy)
The pair is taken as two limb-darkened spheres, partly covered by star A. Sizes, distances and the pair's share of the light (14.4%) are from the
preprint (Doos 2026, doi:10.5281/zenodo.25114994). For each of 48 orientations of the pair on the sky, star A's path is set so that the TESS dip is 5.2% deep."""
import numpy as np
from scipy.optimize import brentq
from orbit import delay, T_PAIR, P_IN
A, Q, R_A, SHARE, INC, P_OUT = 2.516, .3, 3.459, .144, np.radians(76), 664.79      # solar radii, mass ratio, inclination of the pair
roche = lambda x: .49*x**(2/3)/(.6*x**(2/3)+np.log(1+x**(1/3))); R1, R2 = roche(1/Q)*A, roche(Q)*A
a_out = (3.128*(P_OUT/365.25)**2)**(1/3)*215.03; speed = 2*np.pi*a_out/P_OUT/np.sqrt(1-.36)*(1+.6*np.cos(np.radians(13.6)))        # across the sky near periastron, solar radii a day
v = np.random.default_rng(5).normal(size=(60000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; v[:, 2] = np.abs(v[:, 2]); w = v[:, 2]*(1-.5*(1-v[:, 2]))
def dip(b, phase, dt, angle, swap):
    th = 2*np.pi*(phase+swap/2); x, y, z = np.sin(th), np.cos(th)*np.cos(INC), np.cos(th)*np.sin(INC); c, s = np.cos(angle), np.sin(angle); u = np.array([x*c-y*s, x*s+y*c, z])
    stars = ((-u*A*Q/(1+Q), R1), (u*A/(1+Q), R2)); total = lost = 0
    for (p, r), (p2, r2) in (stars, stars[::-1]):
        xy = p[:2]+r*v[:, :2]; d2 = ((xy-p2[:2])**2).sum(1); hidden = (d2 < r2**2) & (p2[2]+np.sqrt(np.clip(r2**2-d2, 0, None)) > p[2]+r*v[:, 2]); f = np.where(hidden, 0, w)*r*r
        total += f.sum(); lost += f[(xy[:, 0]-dt*speed)**2+(xy[:, 1]-b)**2 < R_A**2].sum()
    return SHARE*lost/total
seen = {'TESS': (2460063.0, 0), 'Gaia 2016': (2457403.825, -4), 'Feb 2025': (2460727.829, 1), 'Dec 2026': (2461392.593, 2)}
arg = {k: (((t-delay(t)-T_PAIR)/P_IN) % 1, t-2460063-n*P_OUT) for k, (t, n) in seen.items()}; out = []
for swap in (0, 1):
    for side in (1, -1):
        for angle in np.radians(np.arange(0, 180, 15)):
            f = lambda b: dip(side*b, *arg['TESS'], angle, swap)-.052
            if f(1.5)*f(5.2) < 0: b = brentq(f, 1.5, 5.2, xtol=.005); out.append([dip(side*b, *arg[k], angle, swap) for k in ('Gaia 2016', 'Feb 2025', 'Dec 2026')])
m = -2.5*np.log10(1-np.array(out)); r = m[:, 2]/m[:, 1]
print('%d orientations; December 2026 over February 2025: %.2f to %.2f' % (len(m), r.min(), r.max())); print('with 0.055 to 0.058 mag in February 2025: %.3f to %.3f mag in December 2026' % (.055*r.min(), .058*r.max()))
