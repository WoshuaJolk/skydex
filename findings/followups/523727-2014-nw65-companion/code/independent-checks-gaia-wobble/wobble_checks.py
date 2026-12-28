"""Tests of the Gaia wobble of 2014 NW65, from passes.csv. Needs: numpy pandas scipy. About one minute.
1. Can a slightly different orbit around the Sun absorb the shifts?
2. How well does one round, two-body moon orbit fit, against moons planted in the same passes?
3. Does that orbit predict a visit that was left out of the fit?"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

t = pd.read_csv(Path(__file__).resolve().parent / "passes.csv").sort_values("jd_utc").reset_index(drop=True)
rng = np.random.default_rng(3)
AU_KM, MAS = 149597870.7, 206264806.2
LIGHT = 0.0057755183                      # days per au
GM_SUN = 0.0002959122082855911            # au^3 / day^2
EPOCH = 2457900.5
# JPL Horizons, 523727, Solar System barycentre, equatorial, au and au/day, at EPOCH
STATE = np.array([18.5382706, -16.1437527, 2.03065638, 5.00959385e-4, 3.27330724e-3, 4.86461462e-4])
n = len(t)
gaia = t[["gaia_x", "gaia_y", "gaia_z"]].to_numpy()
days = t.jd_utc.to_numpy() - EPOCH
sp, cp = np.sin(np.radians(t.scan_pa.to_numpy())), np.cos(np.radians(t.scan_pa.to_numpy()))
w = 1 / t.err_mas.to_numpy()
visit = np.r_[0, np.cumsum(np.diff(t.jd_utc) > 2)]
groups = [np.where(visit == v)[0] for v in range(visit.max() + 1)]


def sun_orbit(state):
    f = lambda _, y: np.r_[y[3:], -GM_SUN * y[:3] / np.linalg.norm(y[:3]) ** 3]
    go = lambda end: solve_ivp(f, (0, end), state, "DOP853", rtol=1e-12, atol=1e-15, dense_output=True).sol
    fwd, back = go(days.max() + 1), go(days.min() - 1)
    return lambda x: np.array([(fwd if v >= 0 else back)(v)[:3] for v in x])


def sky(state):
    path, lt = sun_orbit(state), np.zeros(n)
    for _ in range(3):
        v = path(days - lt) - gaia
        lt = np.linalg.norm(v, axis=1) * LIGHT
    return np.unwrap(np.arctan2(v[:, 1], v[:, 0])), np.arcsin(v[:, 2] / np.linalg.norm(v, axis=1)), lt


_, dec0, lt = sky(STATE)
sun = []
for i in range(6):                         # how each orbit number moves the along-scan position
    h = 1e-5 if i < 3 else 1e-8
    a, b = STATE.copy(), STATE.copy()
    a[i] += h
    b[i] -= h
    (ra1, de1, _), (ra2, de2, _) = sky(a), sky(b)
    sun.append(((ra1 - ra2) * np.cos(dec0) * sp + (de1 - de2) * cp) / 2 / h * MAS)
sun = np.array(sun).T * w[:, None]
sun /= np.linalg.norm(sun, axis=0)
Q6 = np.linalg.qr(sun)[0]
no_sun = lambda y: y - Q6 @ (Q6.T @ y)
y = t.shift_mas.to_numpy() * w
print(f"1. Sun orbit: chi-square {(y ** 2).sum():.1f} before, {(no_sun(y) ** 2).sum():.1f} after refitting six numbers")

mas_per_1000km = 1000 / (lt / LIGHT * AU_KM) * MAS
tau = days - lt
tau = tau - tau.mean()
freq = np.arange(1 / 120, 1.0, 1 / (1540 * 6))
ang = 2 * np.pi * freq[:, None] * tau
moon = np.stack([np.cos(ang) * sp, np.sin(ang) * sp, np.cos(ang) * cp, np.sin(ang) * cp], -1) * (mas_per_1000km * w)[:, None]
Q = np.linalg.qr(np.concatenate([moon, np.broadcast_to(sun, (len(freq),) + sun.shape)], -1))[0]
inv = lambda q: [np.linalg.inv(np.eye(len(g)) * (1 + 1e-6) - np.einsum("fik,fjk->fij", q[:, g], q[:, g])) for g in groups]
LEV, LEV6 = inv(Q), inv(Q6[None])


def test(y):
    """best chi-square per degree of freedom, its period, and left-out error relative to having no moon"""
    r = y - np.einsum("fnk,fk->fn", Q, np.einsum("fnk,n->fk", Q, y))
    chi, r6, err, err6 = (r ** 2).sum(1), no_sun(y), 0, 0
    for g, L, L6 in zip(groups, LEV, LEV6):
        u = np.einsum("fij,fj->fi", L, r[:, g])
        best = (chi - (u * r[:, g]).sum(1)).argmin()   # period chosen without this visit
        err += (u[best] ** 2).sum()
        err6 += ((L6[0] @ r6[g]) ** 2).sum()
    return chi.min() / (n - 11), 1 / freq[chi.argmin()], err / err6


def planted(noise):
    period, turn = np.exp(rng.uniform(np.log(3), np.log(40))), np.linalg.qr(rng.normal(size=(3, 3)))[0]
    a = 2 * np.pi * tau / period + rng.uniform(0, 2 * np.pi)
    v = (np.cos(a) * turn[0, 0] + np.sin(a) * turn[0, 1]) * sp + (np.cos(a) * turn[1, 0] + np.sin(a) * turn[1, 1]) * cp
    v = no_sun(v * mas_per_1000km * w)
    v *= np.sqrt(((no_sun(y) ** 2).sum() - n * noise ** 2) / (v ** 2).sum())   # same total size as the real wobble
    return no_sun(v + rng.normal(size=n) * noise)


chi, period, left = test(y)
print(f"2. One round moon orbit: best period {period:.3f} d, chi-square {chi * (n - 11):.1f} for {n - 11} = {chi:.2f}; left-out error ratio {left:.2f}")
for noise in (1.2, 1.5, 1.8):
    r = np.array([test(planted(noise)) for _ in range(200)])
    print(f"   200 planted moons, errors x{noise}: median {np.median(r[:, 0]):.2f}, fit as badly as real {np.mean(r[:, 0] >= chi):.0%}; "
          f"left-out median {np.median(r[:, 2]):.2f}, as bad as real {np.mean(r[:, 2] >= left):.0%}")
flip = np.array([test(no_sun(y * rng.choice([-1, 1], len(groups))[visit])) for _ in range(200)])
print(f"3. Real shifts with random signs per visit, 200 times: left-out as good as real {np.mean(flip[:, 2] <= left):.0%}")
