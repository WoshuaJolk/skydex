"""Our measurements on the page, from files.csv and samples.csv; writes chips.csv. uv run --with numpy,astropy python check.py"""
import csv, os
from collections import Counter
import numpy as np
from qlp_clock import earth, error, unit
D = os.path.dirname(os.path.abspath(__file__)); F = list(csv.DictReader(open(f'{D}/files.csv'))); S = {}; W = csv.writer(open(f'{D}/chips.csv', 'w')); W.writerow('sector camera ccd stars stars_with_second_orbit first_orbit_lo first_orbit_hi second_orbit_lo second_orbit_hi stars_off_by_over_4s verdict'.split())
for r in csv.DictReader(open(f'{D}/samples.csv')): S.setdefault((r['sector'], r['tic']), []).append((int(r['orbit']), float(r['qlp_time']), float(r['spacecraft_time'])))
val = lambda R, k: [float(r[k]) for r in R if r[k] != '']
for s in ('83', '85', '105'):
    R = [r for r in F if r['sector'] == s]; b = []; a = []
    for r in R:
        o, t, sc = np.array(S[s, r['tic']]).T; e = (t - sc) * 86400 - earth(sc) @ unit(float(r['ra']), float(r['dec'])); b.append(e); a.append(e - error(int(s), int(r['camera']), int(r['ccd']), float(r['ra']), float(r['dec']), t))
    b, a = np.concatenate(b), np.concatenate(a); bad = []; good = []; none = []; B = []
    for k in sorted({(r['camera'], r['ccd']) for r in R}):
        q = [r for r in R if (r['camera'], r['ccd']) == k]; two = [r for r in q if r['lo2'] != '']; far = [r for r in two if max(abs(float(r['lo2']) - 2), abs(float(r['hi2']) - 2)) > 4]; name = '-'.join(k); v = 'no second orbit in the files' if not two else 'wrong' if len(far) == len(two) else 'right' if not far else 'mixed'
        assert v != 'mixed'; (none if not two else bad if far else good).append(name); B += far; W.writerow([s, *k, len(q), len(two), min(val(q, 'lo1')), max(val(q, 'hi1')), *((min(val(two, 'lo2')), max(val(two, 'hi2'))) if two else ('', '')), len(far), v])
    G = [r for r in R if r not in B]; print(f"sector {s}: {len(R)} stars on {len(bad) + len(good) + len(none)} chips; second orbit wrong on {len(bad)} chips ({' '.join(bad)}), right on {len(good)} ({' '.join(good)}), no data {' '.join(none)}")
    print(f"   first orbit {min(val(R, 'lo1')):+.1f} to {max(val(R, 'hi1')):+.1f} s; second orbit, {len(B)} stars on the wrong chips {min(val(B, 'lo2')):+.1f} to {max(val(B, 'hi2')):+.1f} s" + (f"; {len([r for r in G if r['lo2'] != ''])} stars on the right chips {min(val(G, 'lo2')):+.1f} to {max(val(G, 'hi2')):+.1f} s" if good else ''))
    print(f"   after the repair, all exposures: {min(val(R, 'left_lo')):+.1f} to {max(val(R, 'left_hi')):+.1f} s; recomputed here at {len(b)} exposures: {b.min():+.1f} to {b.max():+.1f} s before, {a.min():+.1f} to {a.max():+.1f} s after")
    q = [x for r in R for x in S[s, r['tic']] if x[0] == 2]; print(f"   second orbit starts at BTJD {min(x[1] for x in q):.2f}; {min(int(c) for c in Counter((r['camera'], r['ccd']) for r in R).values())} to {max(int(c) for c in Counter((r['camera'], r['ccd']) for r in R).values())} stars on a chip")
    w = val(R, 'same_star')
    if w: print(f'   {len(w)} of the stars have their own {"2-minute SPOC" if s == "105" else "TESS-SPOC"} file: same error to {max(w):.1f} s')
