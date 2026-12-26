"""Finds the times of the two flashes and of the two lasting image changes from the attached tables, and prints the segment table,
how often a flash falls between two mirror maps by chance, and where Webb pointed at each flash.
The step search is not given the flash time: it starts from the middle of whatever stretch it gets, then moves to the step it found and repeats. It is run on stretches
in which the flash is not in the middle; the full 20 minutes, centred on the flash, are printed for comparison only.
Run: uv run --with numpy python check.py"""
import csv, json
from datetime import datetime
import numpy as np


def read(name):
    rows = list(csv.reader(open(name)))
    return rows[0], rows[1:]


def seconds(text, zero):
    return (datetime.fromisoformat(text) - zero).total_seconds()


def search(shares, cov, w):
    """shares: times x pixels (sum 1). cov: position terms. Returns the first index after the best step, its strength in sigma, the strength of the pattern
    at each time (0 before, 1 after), the pattern (last quarter minus first quarter, position taken out) and the coefficients of the position terms."""
    n = len(shares); q = n // 4; k = n // 2; seen = []
    X = np.c_[np.ones(n), cov - np.median(cov, 0)]
    while k not in seen and len(seen) < 6:
        seen.append(k)
        half = (np.arange(n) >= k) * 1.0                    # keeps the fit of the position from eating the change; its place is updated below
        c = np.linalg.lstsq(np.c_[X, half], shares, rcond=None)[0][:-1]
        r = shares - X @ c
        pat = np.median(r[-q:], 0) - np.median(r[:q], 0)
        sg = 1.4826 * np.median(np.abs(np.diff(r, axis=0)), 0) / 2**0.5 + 1e-9
        A = np.c_[c[1:].T, np.ones(shares.shape[1]), pat] / sg[:, None]
        amp = (np.linalg.pinv(A) @ (r / sg).T)[-1]
        amp = amp - np.median(amp[:q])
        b = np.clip(amp, *np.percentile(amp, [0.5, 99.5]))
        noise = 1.4826 * np.median(np.abs(np.diff(b))) / 2**0.5
        i = np.arange(1, n); cs = np.cumsum(b)[:-1]
        g = np.abs(b.sum() / n * i - cs) * np.sqrt(n / (i * (n - i))) / noise
        g[:w] = 0; g[-w:] = 0
        k = int(np.argmax(g)) + 1
    return k, float(g[k - 1]), amp, pat, c


def position(s):
    X, Y = np.tile(np.arange(8), 8), np.repeat(np.arange(8), 8)
    ring = (X == 0) | (X == 7) | (Y == 0) | (Y == 7)
    a = s - np.median(s[:, ring], 1)[:, None]; f = a.sum(1)
    return (a * X).sum(1) / f, (a * Y).sum(1) / f


def guide(ev, name="guide"):
    _, r = read(f"{name}_{ev}.csv")
    s = np.array([x[2:] for x in r], float); s /= s.sum(1)[:, None]
    x, y = position(s)
    return [x[0] for x in r], s, x, y


def terms(x, y, x0, y0):
    x, y = x - x0, y - y0
    return np.c_[x, y, x * x, y * y, x * y]


def miri():
    _, r = read("miri_b3.csv")
    t0 = [x[1] for x in r]
    s = np.array([x[3:] for x in r], float) / 1e6
    ok = np.abs(s - np.median(s, 0)).max(1) < 0.02          # drops integrations spoiled by the flash glow or a cosmic ray
    x = np.stack([(s[:, g:g + 23] * np.arange(23)).sum(1) for g in (0, 23, 46)], 1)
    return [int(x[0]) for x in r], t0, s, x, ok


def onset(ev):
    """MIRI reads row after row: the first row of the flash that is brighter gives the time in MIRI's own time table."""
    _, r = read("miri_flash.csv"); r = [x for x in r if x[0] == ev]; v = np.array([float(x[5]) for x in r])
    q = v[: len(v) // 3]; z = (v - np.median(q)) / (1.4826 * np.median(np.abs(q - np.median(q))))
    i = next(i for i in range(len(v) - 8) if (z[i:i + 8] > 5).all())
    return r[i][4], int(r[i][1])


if __name__ == "__main__":
    out = {}
    for ev, name in (("b3", "B3"), ("c6", "C6")):
        h, r = read(f"flash_{ev}.csv")
        v = np.array([[float(z) for z in x[1:]] for x in r]); k = int(np.argmax(v[:, 0])); tf = r[k][0]; zero = datetime.fromisoformat(tf)
        tm, num = onset(ev); d = seconds(tm, zero)
        print(f"{name}: guider flash {tf} (middle of a 0.064 s frame), {v[k,0]:.0f} DN/s, {int(v[k,3])} of 64 pixels brighter")
        print(f"   MIRI, integration {num}: flash begins {tm}, {d:+.3f} s from the guider time")
        t, s, x, y = guide(ev); m = np.array([seconds(z, zero) for z in t]); x0, y0 = np.median(x), np.median(y); cov = terms(x, y, x0, y0)
        off = []
        for lo, hi in ((-600, 240), (-240, 600)):
            z = (m > lo) & (m < hi); j, g = search(s[z], cov[z], 20)[:2]; mz = m[z]
            print(f"   guide star, stretch {lo/60:+.0f} to {hi/60:+.0f} min: lasting step between {mz[j-1]:+.1f} and {mz[j]:+.1f} s from the flash (bin middles), {g:.0f} sigma")
            off.append([lo, hi, round(float(mz[j-1]), 1), round(float(mz[j]), 1), round(g)])
        i, sig, amp, pat, c = search(s, cov, 20); quiet = [search(s[z], cov[z], 20)[1] for z in (m < -3, m > 3)]
        print(f"   same search without the flash (10 min before, 10 min after): {quiet[0]:.0f} and {quiet[1]:.0f} sigma; full stretch, flash in the middle: {sig:.0f} sigma, {m[i-1]:+.1f} to {m[i]:+.1f} s")
        print(f"   size: summed absolute change {100*np.abs(pat).sum():.1f} % of the light")
        tv, sv, xv, yv = guide(ev, "visit"); mv = np.array([seconds(z, zero) for z in tv]) / 60
        rv = sv - np.c_[np.ones(len(sv)), terms(xv, yv, x0, y0) - np.median(cov, 0)] @ c
        A = np.c_[c[1:].T, np.ones(64), pat]; w = 1 / np.sqrt(np.maximum(s.mean(0), s.mean(0).max() * 1e-3))
        a = np.linalg.lstsq(A * w[:, None], (rv * w).T, rcond=None)[0][-1]; a = (a - np.median(a[mv < 0]))
        print(f"   whole visit, two-minute blocks: strength {np.median(a[mv<0]):.2f} before (range {a[mv<0].min():.2f} to {a[mv<0].max():.2f}), {np.median(a[mv>0]):.2f} after ({a[mv>0].min():.2f} to {a[mv>0].max():.2f}); last hour {np.median(a[mv>mv.max()-60]):.2f}, last block {mv.max():.0f} min after the flash")
        out[name] = dict(flash_utc_guider=tf, flash_dn_s=round(v[k, 0]), flash_utc_miri=tm, miri_minus_guider_s=round(d, 3), stretch_from_to_step_between_sigma=off, quiet_sigma=[round(q) for q in quiet],
                         strength_before_min_median_max=[round(float(q), 2) for q in (a[mv < 0].min(), np.median(a[mv < 0]), a[mv < 0].max())], strength_after_min_median_max=[round(float(q), 2) for q in (a[mv > 0].min(), np.median(a[mv > 0]), a[mv > 0].max())],
                         last_block_minutes_after=round(float(mv.max())))
        if ev == "b3":
            nr, t0, s, x, ok = miri(); idx = np.flatnonzero(ok); mm = np.array([seconds(z, zero) for z in t0])
            for lo, hi in ((-600, 240), (-240, 600)):
                q = idx[(mm[idx] > lo) & (mm[idx] < hi)]; i, sig = search(s[q], x[q], 20)[:2]
                print(f"   MIRI spectra, stretch {lo/60:+.0f} to {hi/60:+.0f} min: lasting step between the starts of integrations {nr[q[i-1]]} and {nr[q[i]]}, {mm[q[i-1]]:+.1f} and {mm[q[i]]:+.1f} s from the flash, {sig:.0f} sigma")
                out[name].setdefault("miri_stretch_from_to_step_between_sigma", []).append([lo, hi, round(float(mm[q[i-1]]), 1), round(float(mm[q[i]]), 1), round(sig)])
            qs = [search(s[z], x[z], 20)[1] for z in (idx[mm[idx] < -5], idx[mm[idx] > 5])]; print(f"   MIRI spectra without the flash: {qs[0]:.0f} and {qs[1]:.0f} sigma; integrations left out near the flash: {[nr[j] for j in np.flatnonzero(~ok) if abs(mm[j]) < 10]}")
            out[name]["miri_quiet_sigma"] = [round(q) for q in qs]
    h, r = read("segments.csv")
    for e in ("A3", "B2", "B3", "C6"):
        q = sorted((x for x in r if x[0] == e), key=lambda x: -float(x[9]) / float(x[10])); a, b = q[:2]; f = [float(x[9]) / float(x[10]) for x in q]
        print(f"{e}: maps of {a[1]} and {a[2]}: most changed segment {a[5]}, {a[9]} nm rms ({f[0]:.1f} times usual; {a[6]} nm with focus removed too); next {b[5]}, {f[1]:.1f} times usual")
        out.setdefault(e, {}).update(maps_utc=a[1:3], most_changed_segment=a[5], change_nm_rms=float(a[9]), times_usual=round(f[0], 1), change_nm_rms_focus_removed=float(a[6]), next_segment=b[5], next_times_usual=round(f[1], 1))
    h, r = read("bright_flashes.csv"); r = [x for x in r if float(x[1]) > 40]; hours = 9406       # hours: all guider frames searched, 0.064 s each
    for e, day in (("B3", "2025-08-25"), ("C6", "2026-08-02")):
        x = next(x for x in r if x[0].startswith(day)); gap = (datetime.fromisoformat(x[5]) - datetime.fromisoformat(x[4])).total_seconds() / 3600
        for text, k in (("at least as bright", sum(float(y[1]) >= float(x[1]) for y in r)), ("at least 90% as bright", sum(float(y[1]) >= 0.9 * float(x[1]) for y in r))):
            p = 1 - np.exp(-k / hours * gap); print(f"{e}: {k} flashes {text} in {hours} hours; chance that a gap of {gap/24:.1f} days holds one: {100*p:.0f} %")
            out[e].setdefault("chance_of_such_a_flash_in_the_gap", {})[text] = [k, round(float(p), 3)]
    print("bright flashes whose map gap shows a segment changed by more than 3 times usual:", [(x[0], x[7], x[8]) for x in r if float(x[9]) > 3], "of", len(r))
    # telescope axis (RA_V1, DEC_V1, degrees) and velocity (JWST_DX, DY, DZ, km/s) from the headers of the guider files next to each flash
    for e, ra, dec, vel in (("B3", 49.05459, 15.73337, (13.48106, 24.45753, 10.73743)), ("C6", 163.92671, -73.14439, (22.49398, 17.65481, 7.78902))):
        a, d = np.radians([ra, dec]); axis = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]); vel = np.array(vel)
        angle = np.degrees(np.arccos(axis @ vel / np.linalg.norm(vel))); print(f"{e} flash: Webb pointed {angle:.1f} degrees from its direction of motion")
        out[e]["degrees_from_direction_of_motion"] = round(float(angle), 1)
    json.dump(out, open("numbers.json", "w"), indent=1)
