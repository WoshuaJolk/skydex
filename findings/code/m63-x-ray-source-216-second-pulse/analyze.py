#!/usr/bin/env python3
"""The 216-second pulse of NGC 5055 ULX2, an X-ray source in the galaxy M63.

Needs Python 3 and numpy, nothing else. Run: python3 analyze.py   (about ten seconds)
It reads the tables beside it, prints every number of the entry and writes
folded_pulse.csv, the table behind the chart.

Photon times are seconds after the zero of each visit (visits.csv, MJD), moved to
the centre of the Solar System. Cameras: 0 = pn, 1 = MOS1, 2 = MOS2. The weight is
the chance that a photon comes from this source and not from its neighbours or from
the background. on_times.csv says when each camera was looking.

Strength of a pulse of frequency f: 2 |sum w exp(-2 pi i f t) - window|^2 / sum w^2,
where "window" is what a steady source would give with the gaps of the cameras.
Noise gives 2 on average and follows chi-square with 2 degrees of freedom.
"""
import csv
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DAY = 86400.0
PN, MOS, ALL = (0,), (1, 2), (0, 1, 2)


def read(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


VIS = {int(r["visit"]): r for r in read("visits.csv")}
ZERO = {k: float(r["zero_mjd"]) for k, r in VIS.items()}
PH = np.concatenate([np.loadtxt(os.path.join(HERE, n), delimiter=",", skiprows=1)
                     for n in ("photons_2021.csv", "photons_2025.csv")])
ON = np.loadtxt(os.path.join(HERE, "on_times.csv"), delimiter=",", skiprows=1)


def take(visit, cams, ref):
    """Photon times (s after ref, MJD), weights, and the on-times of each camera."""
    dt = (ZERO[visit] - ref) * DAY
    q = (PH[:, 0] == visit) & np.isin(PH[:, 1], cams)
    on = {c: ON[(ON[:, 0] == visit) & (ON[:, 1] == c)][:, 2:] + dt for c in cams}
    return PH[q, 2] + dt, PH[q, 3], PH[q, 1].astype(int), on


def strength(visits, freq, cams=ALL):
    """Strength at equally spaced frequencies, phases kept from visit to visit."""
    ref = ZERO[visits[0]]
    df = freq[1] - freq[0] if len(freq) > 1 else 0.0
    total, norm = np.zeros(len(freq), complex), 0.0
    for v in visits:
        t, w, c, on = take(v, cams, ref)
        z, step = w * np.exp(-2j * np.pi * freq[0] * t), np.exp(-2j * np.pi * df * t)
        for m in range(len(freq)):
            total[m] += z.sum()
            z *= step
        for cam, span in on.items():
            if len(span) == 0:
                continue
            e = np.exp(-2j * np.pi * np.outer(freq, span[:, 0])) - np.exp(-2j * np.pi * np.outer(freq, span[:, 1]))
            window = e.sum(1) / (2j * np.pi * freq) / (span[:, 1] - span[:, 0]).sum()
            total -= w[c == cam].sum() * window
        norm += (w * w).sum()
    return 2 * abs(total) ** 2 / norm, norm


def best(visits, cams=ALL, lo=213.5, hi=217.8, step=0.002):
    """Best period between lo and hi, its error (strength down by 1), strength, and the swing of the
    wave: half the distance from lowest to highest brightness, divided by the mean."""
    freq = np.arange(1 / hi, 1 / lo, step / 215.6 ** 2)
    s, norm = strength(visits, freq, cams)
    k = int(s.argmax())
    a = b = k
    while a > 0 and s[a] > s[k] - 1:
        a -= 1
    while b < len(s) - 1 and s[b] > s[k] - 1:
        b += 1
    return 1 / freq[k], (1 / freq[a] - 1 / freq[b]) / 2, s[k], math.sqrt(2 * s[k] / norm), math.sqrt(2 / norm)


def scrambled(visit, copies, seed=7, bin_s=5.0, jitter=1500.0):
    """Highest strength between 10 and 1,500 s, in the real data and in copies whose photons
    are each moved by up to +-1,500 s: that keeps slow changes and wipes out faster pulses."""
    t, w, _, _ = take(visit, ALL, ZERO[visit])
    t = t - t.min()
    length, norm = t.max(), (w * w).sum()
    n = int(length / bin_s) + 1
    f = np.fft.rfftfreq(2 * n, bin_s)
    q = (f > 1 / 1500.0) & (f < 1 / 10.0)
    rng = np.random.default_rng(seed)

    def highest(x):
        h = np.bincount(np.clip((x / bin_s).astype(int), 0, n - 1), w, minlength=n)
        p = 2 * abs(np.fft.rfft(h - h.mean(), 2 * n)) ** 2 / norm
        k = int(p[q].argmax())
        return p[q][k], 1 / f[q][k]

    real = highest(t)
    out = np.empty(copies)
    for k in range(copies):
        x = abs(t + rng.uniform(-jitter, jitter, len(t)))
        out[k] = highest(np.where(x > length, 2 * length - x, x))[0]
    return real, out


def fold(visits, period, bins=12):
    """Brightness of the source itself through the pulse (mean = 1), corrected for the cameras' gaps."""
    ref = ZERO[visits[0]]
    top, low, var = np.zeros(bins), np.zeros(bins), np.zeros(bins)
    for v in visits:
        t, w, c, on = take(v, ALL, ref)
        for cam, span in on.items():
            k = c == cam
            if not k.any():
                continue
            x = np.concatenate([np.arange(a + 0.5, b, 1.0) for a, b in span])
            e = np.bincount((x / period % 1 * bins).astype(int) % bins, minlength=bins) / len(x)
            i = (t[k] / period % 1 * bins).astype(int) % bins
            s1, s2 = w[k].sum(), (w[k] ** 2).sum()
            top += np.bincount(i, w[k], bins) - e * (s1 - s2)
            low += e * s2
            var += np.bincount(i, w[k] ** 2, bins)
    y, err = top / low, np.sqrt(var) / low
    ph = (np.arange(bins) + 0.5) / bins
    c = np.linalg.lstsq(np.c_[np.ones(bins), np.cos(2 * np.pi * ph), np.sin(2 * np.pi * ph)], y, rcond=None)[0]
    return ph, y, err, math.atan2(c[2], c[1]) / (2 * np.pi)


def main():
    copies = int(sys.argv[1]) if len(sys.argv) > 1 else 7000
    june = [2, 3, 4]
    print("1. Each visit by itself, all cameras")
    for v in VIS:
        p, e, s, a, da = best([v])
        print(f"   {VIS[v]['observation']} ({VIS[v]['date']}): {p:.3f} +- {e:.3f} s, strength {s:.1f}, "
              f"swing {a:.3f} +- {da:.3f}")
    freq = np.arange(1 / 217.8, 1 / 213.5, 0.002 / 215.6 ** 2)
    total = sum(strength([v], freq)[0] for v in VIS)
    k = int(total.argmax())
    half = total[k] / 2
    chance = math.exp(-half) * sum(half ** j / math.factorial(j) for j in range(len(VIS)))
    print(f"   all four added at one period: {1 / freq[k]:.3f} s, strength {total[k]:.1f}, chance per try {chance:.1e}")
    print("2. The three visits of June 2025 joined, phases kept")
    res = {}
    for name, cams in (("all cameras", ALL), ("pn alone", PN), ("MOS alone", MOS)):
        res[name] = best(june, cams, 215.2, 216.1, 0.0005)
        p, e, s, a, da = res[name]
        print(f"   {name}: {p:.3f} +- {e:.3f} s, strength {s:.1f}, swing {a:.3f} +- {da:.3f}")
    p21, e21 = best([1])[:2]
    p25, e25 = res["all cameras"][:2]
    err = math.hypot(e21, e25)
    print(f"   change from December 2021 to June 2025: {p25 - p21:+.3f} +- {err:.3f} s, "
          f"so less than {abs(p25 - p21) + 1.96 * err:.2f} s (95 percent)")
    for h, name in ((2.0, "second wave"), (0.5, "double period")):
        print(f"   {name}: strength {strength(june, np.array([h / p25]))[0][0]:.1f}")
    print(f"3. 8 June 2025 against {copies:,} scrambled copies, periods of 10 to 1,500 s")
    real, out = scrambled(2, copies)
    print(f"   real data: highest strength {real[0]:.1f} at {real[1]:.2f} s")
    print(f"   copies: middle {np.median(out):.1f}, 999 of 1,000 below {np.percentile(out, 99.9):.1f}, highest {out.max():.1f}")
    print("4. The pulse, folded (folded_pulse.csv)")
    with open(os.path.join(HERE, "folded_pulse.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["seconds", "brightness", "error", "when"])
        for name, visits, p in (("June 2025", june, p25), ("December 2021", [1], p21)):
            ph, y, err, peak = fold(visits, p)
            x = (ph - peak + 0.5) % 1.0 * p
            print(f"   {name}: lowest {y.min():.2f}, highest {y.max():.2f} of the mean, error {err.mean():.2f}")
            for k in np.argsort(x):
                w.writerow([f"{x[k]:.1f}", f"{y[k]:.3f}", f"{err[k]:.3f}", name])


if __name__ == "__main__":
    main()
