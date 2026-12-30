"""Recompute the page's numbers from the tables here. Python 3, no packages, no network."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
GS = 0.00029591220828559; MU = GS * (1 + 1/6023600 + 1/408523.71 + 1/328900.56 + 1/3098708 + 1/1047.3486 + 1/3497.898 + 1/22902.98 + 1/19412.24)
I, S = rd('older_images.csv'), rd('shifted_scores.csv')
for o in rd('orbits.csv'):
    x = [float(o[k]) for k in ('x_au', 'y_au', 'z_au')]; v = [float(o[k]) for k in ('vx_au_d', 'vy_au_d', 'vz_au_d')]; r = math.sqrt(sum(q*q for q in x))
    a = 1 / (2/r - sum(q*q for q in v)/MU); h = (x[1]*v[2]-x[2]*v[1], x[2]*v[0]-x[0]*v[2], x[0]*v[1]-x[1]*v[0]); h2 = sum(q*q for q in h); e = math.sqrt(1 - h2/(MU*a)); ep = math.radians(23.4392911)
    inc = math.degrees(math.acos((h[2]*math.cos(ep) - h[1]*math.sin(ep)) / math.sqrt(h2)))
    print(f"{o['label']}: a {a:.2f} au, e {e:.3f}, i {inc:.2f} deg, perihelion {a*(1-e):.1f} au, distance {r:.2f} au (barycentric); {o['images']} images on {o['nights']} nights; arc {float(o['arc_years']):.1f} years; perihelion {-float(o['years_since_perihelion']):+.0f} years from December 2026")
    m = [(float(q['snr_at_position']), float(q['weight'])) for q in I if q['object'].endswith(o['label'])]
    if m:
        z = sum(p*w for p, w in m) / math.sqrt(sum(w*w for p, w in m)); c = [float(q['best_score_on_shifted_sky']) for q in S if q['object'] == o['label']]
        print(f"   images before 2024: {len(m)}, {sum(p > 0 for p, w in m)} positive, score {z:.1f}; best of {len(c)} shifted skies {max(c):.1f}")
N, NS, Q = rd('new_images.csv'), rd('new_shifted_scores.csv'), {r['object']: r for r in rd('new_search.csv')}
for o in Q:
    m = [(float(q['snr_at_position']), float(q['weight'])) for q in N if q['object'].endswith(o) and q['use'] == 'set aside']
    z = sum(p*w for p, w in m) / math.sqrt(sum(w*w for p, w in m)); c = [float(q['score_on_shifted_sky']) for q in NS if q['object'] == o]
    print(f"{o}: search score {Q[o]['search_score']}, best of {Q[o]['shifted_searches']} shifted searches {Q[o]['shifted_best']}; set-aside images {len(m)}, score {z:.1f}; best of {len(c)} shifted places {max(c):.1f}")
