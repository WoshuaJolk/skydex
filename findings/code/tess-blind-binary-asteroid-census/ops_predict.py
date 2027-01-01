"""Regenerate ops_2027_eclipse_predictions.csv (geocentric UTC mid-eclipse times, 15 Apr-15 Jun 2027).
Inputs: joint_T0.json (P, emission-time epoch T0e_jd in TDB) and ops2027.csv (JPL Horizons geocentric
daily positions; column 8 = geocentric distance delta in AU).  Chain:
  t_emit = T0e + (n + k*off2) * P          (k=0 deeper dip, k=1 shallower dip)
  t_obs  = t_emit + delta_geo(t_obs)/c     (iterated)
  UTC    = TDB - 69.184 s                  (TT-UTC = 69.184 s; TDB-TT < 2 ms ignored)
one_sigma_min is passed on the command line (see draft for how it is set)."""
import json, sys, csv, numpy as np
from datetime import datetime, timedelta
SIG = sys.argv[1] if len(sys.argv) > 1 else '30'
J = json.load(open('joint_T0.json')); P = J['P']/24; T0e = J['T0e_jd']; OFF2 = 0.50125
C_AU_D = 173.1446327                        # AU per day
rows = [l.split(',') for l in open('ops2027.csv') if l.strip()]
def jd(s): d = datetime.strptime(s.strip(), '%Y-%b-%d %H:%M'); return 2440587.5 + (d - datetime(1970,1,1)).total_seconds()/86400
tj = np.array([jd(r[0]) for r in rows]); dl = np.array([float(r[7]) for r in rows])
lo, hi = jd('2027-Apr-16 00:00'), jd('2027-Jun-15 23:59')
out = []
for n in range(int((lo - T0e)/P) - 2, int((hi - T0e)/P) + 2):
    for k, name in ((0, 'deeper'), (1, 'shallower')):
        te = T0e + (n + k*OFF2)*P; to = te
        for _ in range(4): to = te + np.interp(to, tj, dl)/C_AU_D
        utc = to - 69.184/86400
        if lo <= utc <= hi:
            out.append((datetime(1970,1,1) + timedelta(days=utc - 2440587.5), name))
out.sort()
w = csv.writer(open('ops_2027_eclipse_predictions.csv', 'w', newline=''))
w.writerow(['mid_time_UTC', 'dip', 'one_sigma_min'])
for d, name in out: w.writerow([d.strftime('%Y-%m-%d %H:%M'), name, SIG])
print(len(out), 'events written')
