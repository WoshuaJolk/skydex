"""Chi2 against period: writes scan.csv (about a minute)."""
import csv
from model import *
j = Joint(); out = []
for P in sorted(set(list(range(4500, 5500, 100)) + list(range(5500, 6000, 25)) + list(range(6000, 11000, 200)) + list(range(11000, 12000, 50)) + list(range(12000, 14001, 200)) + [5110, 5728])):
    q, cv = j.velocities_only(P); q, c = j.at(P, q); r = j.residuals(q, P, full=True); out.append([P, round(cv, 1), round(c, 1), round(r['chi_p'], 1)])
w = csv.writer(open(H/'scan.csv', 'w', newline=''), lineterminator='\n'); w.writerow(['period_d', 'chi2_velocities', 'chi2_all', 'chi2_positions_in_joint_fit']); w.writerows(out)
