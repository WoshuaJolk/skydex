"""Recompute the S067 numbers on the page from the tables in this folder. Python 3, no packages, no network."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
MU = 0.00029591220828559 * (1 + 1/6023600 + 1/408523.71 + 1/328900.56 + 1/3098708 + 1/1047.3486 + 1/3497.898 + 1/22902.98 + 1/19412.24)
I, o = rd('images.csv'), rd('orbit.csv')[0]
def score(r): s = [(float(x['snr_at_predicted_position']), float(x['weight'])) for x in r]; return sum(a*b for a, b in s) / math.sqrt(sum(b*b for a, b in s))
print(len(I), 'images,', I[0]['night'], 'to', I[-1]['night'])
for n in ('search_2024', 'test_2015_2018', 'test_2013_2014'):
    r = [x for x in I if x['set'] == n]; print(f"{n}: {len(r)} images, {sum(float(x['snr_at_predicted_position']) > 0 for x in r)} positive, score {score(r):.2f}")
a = [float(x['score']) for x in rd('shifted_2013_2014.csv')]; s = score([x for x in I if x['set'] == 'test_2013_2014']); print(f"2013-14 shifted positions: {sum(v >= s for v in a)} of {len(a)} as high, max {max(a):.2f}")
b = [float(x['best_score_on_shifted_sky']) for x in rd('shifted_2015_2018.csv')]; print(f"2015-18 shifted searches: max {max(b):.2f} of {len(b)}; S067 found at 7.66")
x = [float(o[k]) for k in ('x_au', 'y_au', 'z_au')]; v = [float(o[k]) for k in ('vx_au_d', 'vy_au_d', 'vz_au_d')]
r = math.sqrt(sum(q*q for q in x)); A = 1 / (2/r - sum(q*q for q in v)/MU); h = (x[1]*v[2]-x[2]*v[1], x[2]*v[0]-x[0]*v[2], x[0]*v[1]-x[1]*v[0]); h2 = sum(q*q for q in h)
e = math.sqrt(1 - h2/(MU*A)); ep = math.radians(23.4392911); inc = math.degrees(math.acos((h[2]*math.cos(ep) - h[1]*math.sin(ep)) / math.sqrt(h2)))
print(f"barycentric orbit: a {A:.3f} au, e {e:.4f}, i {inc:.2f} deg, perihelion {A*(1-e):.2f} au, distance now {r:.2f} au")
