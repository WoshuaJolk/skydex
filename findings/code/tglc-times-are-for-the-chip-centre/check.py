"""The numbers on the page, from the tables next to this file (the 1.4 s needs the FITS files, see README.md). uv run --with numpy,astropy python check.py"""
import csv, os
import numpy as np
from tglc_clock import error, centre, unit, earth, CHIPS
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(D, f)))); col = lambda R, c: np.array([float(r[c]) for r in R])
size = lambda x: f'half are off by more than {np.median(abs(x)):.1f} s, a tenth by more than {np.percentile(abs(x), 90):.1f} s, largest {abs(x).max():.1f} s; {100 * np.mean(abs(x) > 5):.0f}% by more than 5 s'
key = lambda r: (int(r['sector']), int(r['camera']), int(r['ccd']))

P = rd('pairs.csv'); m, lo, hi = col(P, 'error_mean'), col(P, 'error_min'), col(P, 'error_max')
print(f"1. TGLC minus TESS-SPOC, same star, same exposure: {len(P)} light curves, {len({r['tic'] for r in P})} stars, {int(col(P, 'exposures').sum())} exposures, sectors {min(key(r) for r in P)[0]} to {max(key(r) for r in P)[0]}")
print('   mean error of each light curve:', size(m)); print(f'   single exposures from {lo.min():.1f} to {hi.max():.1f} s; change within one sector: median {np.median(hi - lo):.1f} s, largest {(hi - lo).max():.1f} s')
print(f"2. After the repair, every shared exposure: largest difference {col(P, 'left_absmax').max():.2f} s, largest mean {abs(col(P, 'left_mean')).max():.2f} s")
b = a = 0
for r in P:
    t = np.array([float(r[f'tglc_time{i}']) for i in range(1, 6)]); T = np.array([float(r[f'spoc_time{i}']) for i in range(1, 6)]); d = (t - T) * 86400; b = max(b, abs(d).max()); a = max(a, abs(d - error(*key(r), float(r['ra']), float(r['dec']), t)).max())
print(f'   recomputed here at 5 exposures of each: {b:.1f} s before, {a:.2f} s after')
rng = np.random.default_rng(1); left = []   # control: chip centre of another chip of the same camera
for r in P:
    s, c, d = key(r); o = [x for x in range(1, 5) if x != d and (s, c, x) in CHIPS]; t = float(r['tglc_time3']); left.append((t - float(r['spoc_time3'])) * 86400 - error(s, c, int(rng.choice(o)), float(r['ra']), float(r['dec']), t))
print(f'   control, centre of a wrong chip of the same camera: half are still off by more than {np.median(np.abs(left)):.0f} s')

S = rd('stars.csv'); print(f"3. All TGLC files read: {len(S)} light curves, {len({r['gaia_dr3'] for r in S})} stars, {len({key(r) for r in S})} chips-in-a-sector, sectors {min(key(r) for r in S)[0]} to {max(key(r) for r in S)[0]}")
n = sum(float(r['chipmates']) > 0 for r in S); print(f"   {n} of them share a chip and sector with another one; largest time difference at the same frame number {col(S, 'largest_gap_s').max():.6f} s")
e = np.array([error(*key(r), float(r['ra']), float(r['dec']), [float(r['time_first']), float(r['time_middle']), float(r['time_last'])]) for r in S]); print('   error from the rule, middle of the sector:', size(e[:, 1]))
G = {}
for r, x in zip(S, e[:, 1]): G.setdefault(r['gaia_dr3'], []).append(x)
w = np.array([np.ptp(v) for v in G.values() if len(v) >= 3]); print(f'   {len(w)} stars with 3 or more sectors: the error changes from sector to sector by {np.median(w):.0f} s (median), up to {w.max():.0f} s')

x, y = [q.ravel() for q in np.meshgrid(np.linspace(45, 2092, 20), np.linspace(1, 2048, 20))]; Z = []; tm = {}   # stars spread evenly over the light-sensitive part of all 880 chips
for r in S: tm.setdefault(int(r['sector']), []).append(float(r['time_middle']))
for (s, c, d), r in CHIPS.items():
    f = lambda k: float(r[k]); dx, dy = x - f('crpix1'), y - f('crpix2'); u = np.radians(f('cd1_1') * dx + f('cd1_2') * dy); v = np.radians(f('cd2_1') * dx + f('cd2_2') * dy); a0, d0 = np.radians(f('crval1')), np.radians(f('crval2')); den = np.cos(d0) - v * np.sin(d0)
    ra = a0 + np.arctan2(u, den); de = np.arctan2(np.sin(d0) + v * np.cos(d0), np.hypot(u, den)); Z.append((unit(f('ra_centre'), f('dec_centre')) - unit(np.degrees(ra), np.degrees(de))) @ earth(np.median(tm[s])))
print(f'4. Stars spread evenly over all {len(CHIPS)} chips, middle of each sector:', size(np.concatenate(Z)))

F = rd('spoc_frames.csv'); d = {k: max(abs(float(r['correction_s']) - earth(float(r['time'])) @ unit(float(r['ra']), float(r['dec']))) for r in F if r['kind'] == k) for k in ('full-frame', '2-minute')}
print(f"5. SPOC's own light-travel correction against the Earth's position: largest difference {d['full-frame']:.2f} s (sectors 14 to 55), {d['2-minute']:.2f} s (sectors 1 to 13)")
E = rd('early.csv'); b = []; a = []
for s in range(1, 14):   # time at the spacecraft for each full frame, from the 2-minute files: 15 of their frames make one, a straight line within a sector
    q = [r for r in F if int(r['sector']) == s]; k = np.array([(float(r['frame']) - 10) / 15 for r in q]); t = np.array([float(r['time']) - float(r['correction_s']) / 86400 for r in q]); p = np.polyfit(k - k[0], t, 1)
    for r in E:
        if int(r['sector']) != s: continue
        for i in '123': T = np.polyval(p, int(r['frame' + i]) - k[0]); u = unit(float(r['ra']), float(r['dec'])); x = (float(r['time' + i]) - T) * 86400 - earth(T) @ u; b.append(x); a.append(x - error(*key(r), float(r['ra']), float(r['dec']), float(r['time' + i])))
print(f'6. Sectors 1 to 13, {len(E)} light curves against 2-minute SPOC frame times: {min(b):.1f} to {max(b):.1f} s before the repair, {min(a):.1f} to {max(a):.1f} s after')
V = rd('flux_lags.csv'); f, t, c = (col(V, x) for x in ('lag_by_frame', 'lag_by_time', 'time_column_error')); z = np.sort(abs(t - c))
print(f'7. Brightness of {len(V)} variable star-sectors: by frame number within {abs(f).max():.1f} s of TESS-SPOC, by TIME {t.min():.0f} to {t.max():.0f} s off; that differs from the error of the TIME column by at most {z[-2]:.1f} s in {len(V) - 1} of them and {z[-1]:.1f} s in one')
