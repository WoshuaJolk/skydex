"""Prints every number quoted in the text from results.csv, curves.csv and curves_long.csv (Python standard library only)."""
import csv, json
B = json.load(open('body.json')); R = list(csv.DictReader(open('results.csv'))); f = lambda S, k: [float(r[k]) for r in S]
for n in dict.fromkeys(r['run'] for r in R):
    S = [r for r in R if r['run'] == n]
    if n == 'shifted':
        print('orbit moved by (au), locked of 10:', {d: sum(int(r['locked']) for r in S if r['copy'] == d) for d in dict.fromkeys(r['copy'] for r in S)}); continue
    g = f(S, 'empty_range_deg'); print(f"{n}: {sum(int(r['locked']) for r in S)} of {len(S)} locked; smallest empty range {min(g):.0f} deg; perihelion between {min(f(S,'q_min_au')):.1f} and {max(f(S,'q_max_au')):.1f} au (lowest point {min(f(S,'q_min_au')):.2f} to {max(f(S,'q_min_au')):.2f}, highest {min(f(S,'q_max_au')):.2f} to {max(f(S,'q_max_au')):.2f}); mean distance {min(f(S,'a_min_au')):.2f} to {max(f(S,'a_max_au')):.2f} au")
C = list(csv.DictReader(open('curves.csv'))); q = f(C, 'q_au'); t = f(C, 'myr'); lo = q.index(min(q)); hi = q.index(max(q))
print(f"best orbit: perihelion {q[0]:.1f} au now, lowest {q[lo]:.1f} au at {t[lo]:.1f} million years, highest {q[hi]:.1f} au at {t[hi]:.1f}, {q[-1]:.1f} au at the end")
L = [[float(v) for v in r] for r in list(csv.reader(open('curves_long.csv')))[1:]]; T = [r[0] for r in L]; n = (len(L[0])-1)//2
if B['body'] == '2026 FZ35':
    D = []; above = []
    for k in range(n):
        x = [r[1+n+k] for r in L]; up = [T[j] for j in range(1, len(T)) if x[j-1] < 46 <= x[j]]; D += [b-a for a, b in zip(up, up[1:])]; above.append(sum(v > 50 for v in x)/len(x))
    print(f'100 million years: one perihelion cycle takes {min(D):.1f} to {max(D):.1f} million years; above 50 au {100*min(above):.0f} to {100*max(above):.0f} % of the time')
