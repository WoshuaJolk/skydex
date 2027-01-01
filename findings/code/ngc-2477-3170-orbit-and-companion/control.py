"""Control: made-up positions at the real times, angles and errors, for three true periods; writes control.csv (a few minutes)."""
import csv
from model import *
Ps = [5110, 5728, 11000, 11500, 12000]; j = Joint(); rng = np.random.default_rng(11); V = {P: j.velocities_only(P) for P in Ps}; out = []
for truth in (5728, 5110, 11500):
    for n in range(20):
        q = np.r_[V[truth][0], rng.uniform(0, 6.28), np.clip(rng.uniform(-1, 1), -.97, .97)]
        j.y = .643*(j.f + j.orbit(q, truth)[0]) + rng.normal(0, 1, j.n)*j.err
        c = {P: j.at(P, V[P][0], 3)[1] for P in Ps}; a = (c[5110] - V[5110][1]) - (c[5728] - V[5728][1]); b = min(c[P] for P in Ps[2:]) - c[5728]
        out.append([truth, round(np.degrees(np.arccos(q[5])), 1), round(a, 1), round(b, 1), int(a >= 25 and b >= 25)])
w = csv.writer(open(H/'control.csv', 'w', newline=''), lineterminator='\n'); w.writerow(['true_period_d', 'tilt_deg', 'margin_a', 'margin_b', 'pass']); w.writerows(out)
