import numpy as np
import csv
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

t0 = 2000 + (2461200.5 - 2451545) / 365.25


def get(k):
    b, f = [np.load("angles%d_%d.npy" % (k, s)) for s in (-1, 1)]
    assert len(b) == 7601 and len(f) == 13001
    y = np.concatenate([b[:0:-1], f])
    y -= 360 * np.round(y[7600] / 360)
    assert abs(np.diff(y, axis=0)).max() < 90
    return y


def assess(t, z):
    p = (t >= 600) & (t < 2040)
    r = []
    for x in z.T:
        i = np.where(p)[0][np.argmin(x[p])]
        k = np.polyfit(t[i - 1 : i + 2] - t[i], x[i - 1 : i + 2], 2)
        h = -k[1] / (2 * k[0])
        v = np.polyval(k, h)
        prev = x[(t >= 600) & (t <= t[i])]
        future = x[(t >= t[i]) & (t <= 4600)]
        u = find_peaks(future, prominence=20)[0]
        last = find_peaks(-future, prominence=20)[0]
        r.append(
            [
                t[i] + h,
                v,
                (np.interp(600, t, x) - v) / 360,
                np.max(prev - np.minimum.accumulate(prev)),
                np.max(np.diff(prev)),
                np.ptp(x[(t >= t[i]) & (t <= t[i] + 1000)]),
                np.ptp(future),
                t[i + u[0]],
                t[i + last[0]],
                t[i + u[2]] if len(u) > 2 else np.nan,
                np.interp(3000, t, x),
            ]
        )
    return np.array(r)


t = t0 + np.arange(-7600, 13001) * 0.2
a = [get(i) for i in range(8)]
raw = np.column_stack([a[0][:, 0]] + [x[:, 1:] for x in a])
nom = np.column_stack([x[:, 0] for x in a])
moon = get(8)
z = gaussian_filter1d(raw, 5, axis=0)
# The chart samples all paths on a common grid. Extrema need not belong to one path.
years = np.unique(np.r_[np.arange(600, 3001, 4), 2033.5])
vals = np.array([np.interp(years, t, path) for path in z.T])
np.savetxt(
    "turn.csv",
    np.column_stack([years, vals[0], vals[1:].min(0), vals[1:].max(0)]),
    fmt="%.5f",
    delimiter=",",
    comments="",
    header="year,nominal,low,high",
)
with open("checks.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(
        "sample id first_min_year theta_min cycles_since600 largest_retrace largest_step width1000 width4600 max1 min2 max3 theta3000".split()
    )
    for label, Y in [
        ("main", z),
        ("moon_on_off_A2", gaussian_filter1d(moon, 5, axis=0)),
        ("sigma0.5", gaussian_filter1d(raw, 2.5, axis=0)),
        ("sigma1.5", gaussian_filter1d(raw, 7.5, axis=0)),
    ]:
        q = assess(t, Y)
        for i, r in enumerate(q):
            w.writerow([label, i, *[round(float(v), 6) for v in r]])
        print(
            label,
            len(q),
            "paths, no earlier backtrack",
            sum(q[:, 3] < 1e-6),
            "below 360 degrees in first millennium",
            sum(q[:, 5] < 360),
        )
