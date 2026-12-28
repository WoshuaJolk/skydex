"""Pulse period search in the photon arrival times."""
import os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
L = lambda k: {n: np.loadtxt(os.path.join(here, f"{k}_{n}.txt")) for n in ("fpma", "fpmb")}
T, R = L("arrival_times"), L("ring")
def z2(t, f, n=2):
    out = np.zeros(len(f))
    for i in range(0, len(f), 200):
        ph = 2 * np.pi * np.outer(f[i:i + 200], t)
        for k in range(1, n + 1):
            out[i:i + 200] += np.cos(k * ph).sum(1) ** 2 + np.sin(k * ph).sum(1) ** 2
    return 2 / len(t) * out
f = np.arange(14.3105, 14.3170, 2e-6)
def best(t):
    z = z2(t, f)
    i = int(np.argmax(z))
    return f[i], z[i]
al = np.concatenate(list(T.values()))
span = al.max()
fb, z = best(al)
print(f"Both modules: {len(al)} photons in {span:.0f} s, frequency {fb:.6f} Hz, period {1e3 / fb:.4f} ms, Z2 with two harmonics {z:.0f}")
for n, t in T.items():
    print("%s alone: %d photons, frequency %.6f Hz, Z2 %.0f" % (n.upper(), len(t), *best(t)))
for i in range(2):
    t = al[(al >= i * span / 2) & (al < (i + 1) * span / 2)]
    print("Half %d: %d photons, frequency %.6f Hz, Z2 %.0f" % (i + 1, len(t), *best(t)))
r = np.concatenate(list(R.values()))
print("Ring around the source: %d photons, Z2 at the same frequency %.1f" % (len(r), z2(r, np.array([fb]))[0]))
h = np.histogram((al * fb) % 1, 20, (0, 1))[0]
print("Pulse profile in 20 bins:", " ".join(map(str, h)))
