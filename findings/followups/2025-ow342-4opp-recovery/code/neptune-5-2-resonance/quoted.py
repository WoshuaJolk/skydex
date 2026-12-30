"""Prints the numbers used in the text from results.csv and starts.csv (Python standard library only)."""
import csv, statistics as st
R = list(csv.DictReader(open('results.csv'))); f = lambda S, k: [float(r[k]) for r in S]
for c in ('all', 'no_author', 'remeasured', 'mpc'):
    a = [float(r['a_au']) for r in csv.DictReader(open('starts.csv')) if r['case'] == c]
    if a: print(f'start orbits "{c}": semi-major axis {a[0]:.3f} +- {st.stdev(a[1:]):.3f} au')
for n in dict.fromkeys(r['run'] for r in R):
    S = [r for r in R if r['run'] == n]
    if n == 'shifted': print('orbit moved by (au), locked of 10:', {d: sum(int(r['locked']) for r in S if r['copy'] == d) for d in dict.fromkeys(r['copy'] for r in S)}); continue
    print(f"{n}: {sum(int(r['locked']) for r in S)} of {len(S)} locked; smallest empty range {min(f(S, 'empty_range_deg')):.0f} deg; perihelion {min(f(S, 'q_min_au')):.1f} to {max(f(S, 'q_max_au')):.1f} au; semi-major axis {min(f(S, 'a_min_au')):.2f} to {max(f(S, 'a_max_au')):.2f} au, mean of each orbit {min(f(S, 'a_mean_au')):.4f} to {max(f(S, 'a_mean_au')):.4f}; turns of the angle {min(f(S, 'turns')):.1f} to {max(f(S, 'turns')):.1f}")
