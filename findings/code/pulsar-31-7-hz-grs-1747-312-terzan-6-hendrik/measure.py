"""31.67 Hz pulsations of GRS 1747-312 on its known orbit. Needs numpy, runs in under a minute.

sums.csv holds the photons of 23 RXTE observations, demodulated at 31.67 Hz on an orbit of 2.23 light
seconds and summed in steps of 8 s. Times are barycentric (TDB), in seconds after MJD 49353.
"""
import csv
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
P = 0.514980303 * 86400                     # orbital period from eclipses, in 't Zand et al. 2003
T0 = (52066.274504 - 49353) * 86400         # middle of an eclipse
W = 2 * np.pi / P
F0, A0 = 31.67, 2.23
obs, nr = {}, {}
for r in csv.DictReader(open(os.path.join(here, "observations.csv"))):
    nr[r["nr"]] = r["observation"]
    obs[r["observation"]] = [float(r["start_s"]), int(r["photons"]), [], []]
for r in csv.DictReader(open(os.path.join(here, "sums.csv"))):
    o = obs[nr[r["nr"]]]
    o[2].append(int(r["bin"]) * 8.0 + 4.0)
    o[3].append(float(r["re"]) + 1j * float(r["im"]))
obs = {k: (o[0], o[1], np.array(o[2]), np.array(o[3])) for k, o in obs.items()}

def power(o, f, a, phase):
    """Leahy power for the frequencies f, orbit size a (light seconds) and an orbital phase shift (radians)."""
    t0, n, t, c = o
    d = a * np.cos(W * (t + t0 - T0) - phase) - A0 * np.cos(W * (t + t0 - T0))
    f = np.atleast_1d(f)[:, None]
    return 2 / n * abs(np.exp(-2j * np.pi * ((f - F0) * t - f * a * np.cos(W * (t + t0 - T0) - phase)
                                             + F0 * A0 * np.cos(W * (t + t0 - T0)))) @ c) ** 2

def total(f, a, phase):
    return sum(power(o, f, a, phase) for o in obs.values())

print(f"{len(obs)} observations, {sum(o[1] for o in obs.values()) / 1e6:.1f} million photons, noise alone gives {2 * len(obs)} +- {2 * len(obs) ** 0.5:.0f}")
f = F0 + np.linspace(-0.006, 0.006, 121)
phases = np.linspace(-np.pi, np.pi, 181)
best = np.array([total(f, 2.23, p).max() for p in phases])
print(f"Orbital phase left free: best at {phases[best.argmax()] / 2 / np.pi:.3f} cycles from the eclipse prediction, summed power {best.max():.0f}")
print(f"Best at any phase more than 0.05 cycles away: {best[abs(phases) > 0.1 * np.pi].max():.0f}")
fine = F0 + np.linspace(-0.0004, 0.0008, 49)
grid = [(total(fine, a, 0.0).max(), a, fine[total(fine, a, 0.0).argmax()]) for a in np.arange(2.20, 2.261, 0.003)]
s, a, fr = max(grid)
print(f"Best fit: {fr:.4f} Hz, a sin i {a:.3f} light seconds, summed power {s:.0f}")
top = sorted(((float(power(o, fr, a, 0.0)[0]), k, o[1]) for k, o in obs.items()), reverse=True)[:6]
for p, k, n in top:
    print(f"{k}: power {p:.0f}, amplitude {100 * (2 * (p - 2) / n) ** 0.5:.2f} percent")
lines = open(os.path.join(here, "july_2006.csv")).read().split("\n")
head, d = lines[0].split(), np.array([[float(x) for x in l.split(",")] for l in lines[2:] if l])
o = (float(head[2]), int(head[4]), d[:, 0] * 8.0 + 4.0, d[:, 1] + 1j * d[:, 2])
g = fr + np.linspace(-0.002, 0.002, 81)
p = power(o, g, a, 0.0)
print(f"31 July 2006, same orbit: power {p.max():.0f} at {g[p.argmax()]:.4f} Hz, amplitude {100 * (2 * (p.max() - 2) / o[1]) ** 0.5:.1f} percent")
m = 4 * np.pi ** 2 * a ** 3 / (4.925491e-6 * P ** 2)
c = np.linspace(0.05, 2, 195001)
print(f"Companion at least {c[np.searchsorted(c ** 3 / (c + 1.4) ** 2, m)]:.2f} solar masses for a neutron star of 1.4")
