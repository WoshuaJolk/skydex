"""How much starlight is mixed in, and what that does to the shape of the dust cloud: every disc of model_grid.csv is fitted to all exposures together with a free share of starlight.
uv run --with numpy,scipy python starlight.py     (about 3 minutes)
Starlight: an even part plus a part that follows a star map made from Gaia DR3; stars at rest apart from the Sun's own motion, which is free within loose bounds; the share grows where the sunlight in the sky is weak.
Also free: the zero of speed, and the part of the shift that DESI's own wavelength step may remove (0.90 +- 0.05)."""
import numpy as np
from scipy.optimize import least_squares
from scipy.interpolate import RegularGridInterpolator
from analyse import table
d, G = table('exposures.csv'), table('model_grid.csv'); r = np.radians; ad, ab, sg = abs(d['dlon']), abs(d['beta']), np.sign(d['dlon']); A, H = np.unique(G['sun_angle']), np.unique(G['height'])
gx, gy, gz = np.cos(r(d['gal_b']))*np.cos(r(d['gal_l'])), np.cos(r(d['gal_b']))*np.sin(r(d['gal_l'])), np.sin(r(d['gal_b'])); L = r(d['sunlon'] - 180); yr = np.c_[np.cos(L), np.sin(L)]
for fit, light in (('fit1', 'sunlight1'), ('fit2', 'sunlight1'), ('fit3', 'sunlight3')):
    for season in (False, True):
        y = d[fit]; q = np.isfinite(y) & np.isfinite(d[light]) & (d[light] > 0) & (ad > 75); q &= abs(y - np.nanmedian(y[q])) < 45; rel = np.clip(d[light]/np.nanmedian(d[light][q & (ab < 10)]), .3, 3); out = []
        for e in np.unique(G['ecc_scale']):
            for t in np.unique(G['tilt_scale']):
                g = (G['ecc_scale'] == e) & (G['tilt_scale'] == t); V = RegularGridInterpolator((A, H), G['shift'][g].reshape(len(A), len(H)))(np.c_[np.clip(ad, 70, 180), np.clip(ab, .5, 86)])*sg
                share = lambda p: np.clip((p[2] + p[3]*d['star_map']/100)/rel, 0, .95)
                model = lambda p: p[0] + p[1]*((1 - share(p))*V + share(p)*(d['at_rest'] - p[4]*gx - p[5]*gy - p[6]*gz)) + (yr@p[7:9] if season else 0)
                f = lambda p: np.r_[(y - model(p))[q]/1.5, (p[1] - .9)/.05, (p[4] - 11)/3, (p[5] - 25)/10, (p[6] - 7)/3]
                o = min((least_squares(f, [0, .9, s0, .02, 11, 25, 7, 0, 0], bounds=([-20, .5, 0, 0, -20, -60, -20, -20, -20], [20, 1.2, 1, 1, 40, 80, 40, 20, 20]), loss='soft_l1') for s0 in (.03, .12)), key=lambda o: o.cost)
                out.append((2*o.cost, t, e, np.median(share(o.x)[q & (ab < 10)])))
        out.sort(); best = out[0][0]; near = [x for x in out if x[0] < best + 25]
        print(f'{fit}, yearly term {"free" if season else "off"}: discs within 25 of the best chi-square have tilt scales {min(x[1] for x in near):.0f} to {max(x[1] for x in near):.0f} deg and starlight shares near the plane of {100*min(x[3] for x in near):.0f} to {100*max(x[3] for x in near):.0f} %; best disc with tilt scale 8: +{min(x[0] for x in out if x[1] == 8) - best:.0f}, share {100*min((x for x in out if x[1] == 8))[3]:.0f} %', flush=True)
