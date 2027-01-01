"""400 resamples of all three data sets; writes bootstrap.csv (about a minute)."""
import csv
from model import *
o, g, G = table('velocities_old.csv'), table('velocities_dr4.csv'), table('transits.csv'); j = Joint()
A = j.at(5750)[0]; B = j.at(11550)[0]; rng = np.random.default_rng(3); pick = lambda a: a[rng.integers(0, len(a), len(a))]; out = []
for k in range(400):
    b = Joint(old=pick(o), new=pick(g), G=pick(G)); P, q, c, _ = b.free(5750, A); P2, _, c2, _ = b.free(11550, B); r = b.residuals(q, P, full=True)
    out.append([round(P, 1), round(r['e'], 4), round(r['K'], 3), round(r['tilt'], 2), round(companion(r, 2.33)[0], 3), round(c, 1), round(P2, 1), round(c2, 1)])
w = csv.writer(open(H/'bootstrap.csv', 'w', newline=''), lineterminator='\n'); w.writerow('period_d e K_kms tilt_deg companion_suns chi2 other_period_d other_chi2'.split()); w.writerows(out)
