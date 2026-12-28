"""Makes candidates.csv and visits.csv from the public files. Needs a folder with
  detections.csv        gaiadr4.astrometric_satellite_detections (all columns), from the Gaia archive
  obs_*.csv             gaiadr4.sso_observation for the same source_id values (transit_id, epoch, al_orbit_residual, position_angle_scan, g_mag, obs_rejected_by_fit)
  lc_summary_pub.txt    LCDB release of 2023 October 1 (minplanobs.org), not redistributed here
Run: uv run --with numpy,pandas python build_tables.py <that folder>"""
import glob, os, sys
import numpy as np, pandas as pd
IN = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__))
num = lambda x: pd.to_numeric(pd.Series([x.strip()]), errors='coerce')[0]
det = pd.read_csv(f'{IN}/detections.csv')
rows = []
for l in open(f'{IN}/lc_summary_pub.txt', encoding='latin-1').read().split('\n')[5:]:   # fixed-width table, column map in the LCDB readme
    if l[0:7].strip().isdigit():
        rows.append((int(l[0:7]), l[10:40].strip(), num(l[88:96]), l[143:144].strip(), num(l[145:158]), l[187:189].strip()))
lc = pd.DataFrame(rows, columns='number name lcdb_diameter_km flag spin_h lcdb_quality'.split()).drop_duplicates('number')
lc = lc[lc.lcdb_quality.isin(['2', '2+', '3-', '3']) & (lc.spin_h > 0) & ~lc.flag.isin(['<', '>', 'D', 'U'])]
one = det.sort_values(['p_value', 'wobble_snr'], ascending=[True, False]).drop_duplicates('number_mp')   # one window per asteroid: lowest p-value
c = one.merge(lc, left_on='number_mp', right_on='number').sort_values('number').reset_index(drop=True)
c['gaia_diameter_km'] = 2 * c.radius
pool = lc[~lc.number.isin(det.number_mp) & (lc.lcdb_diameter_km > 0)]; lD = np.log(pool.lcdb_diameter_km.values); PP = pool.spin_h.values
def chance(T, D, sel):   # share of asteroids of the same size (within 20%, at least 30 of them) whose spin would match by accident
    i = np.where((np.abs(lD - np.log(D)) < np.log(1.2)) & sel)[0]
    if len(i) < 30: o = np.argsort(np.abs(lD - np.log(D))); i = o[sel[o]][:30]
    return [np.mean(np.abs(T / (k * PP[i]) - 1) <= .05) for k in (.5, 1, 2)]
e = np.array([chance(t, d, PP > 0) + chance(t, d, PP >= 7) for t, d in zip(c.wobble_period, c.gaia_diameter_km)]).round(5)
for j, n in enumerate(['half', 'one', 'two', 'half_slow', 'one_slow', 'two_slow']): c['chance_' + n] = e[:, j]
r = c.wobble_period / c.spin_h; c['wobble_over_spin'] = r.round(4); c['match'] = np.select([abs(r / k - 1) <= .05 for k in (.5, 1, 2)], ['half', 'one', 'two'], '')
c['other_wobbles_h'] = [' '.join(f'{x:g}' for x in det.wobble_period[(det.number_mp == q.number) & (det.transit_id != q.transit_id)]) for q in c.itertuples()]   # other windows of the same asteroid in the Gaia table
KNOWN = [134421, 55637, 47171, 31450, 18301, 9069, 5232, 4337, 2871, 1967, 1879, 1770, 720]   # the 13 known pairs named by the Gaia Collaboration, Tanga et al. 2026
c['known_pair'] = np.where(c.number.isin(KNOWN), 'yes', '')
obs = pd.concat([pd.read_csv(f, usecols=['source_id', 'transit_id', 'epoch', 'al_orbit_residual', 'position_angle_scan', 'g_mag', 'obs_rejected_by_fit']) for f in sorted(glob.glob(f'{IN}/obs_*.csv'))])
obs = obs[obs.source_id.isin(c.source_id)]; start = obs.groupby(['source_id', 'transit_id']).epoch.mean()
obs = obs[(obs.obs_rejected_by_fit.astype(str).str.lower() != 'true') & obs.al_orbit_residual.notna()]
v = obs.groupby(['source_id', 'transit_id']).agg(t=('epoch', 'mean'), al=('al_orbit_residual', 'mean'), sd=('al_orbit_residual', 'std'), n=('al_orbit_residual', 'size'), scan=('position_angle_scan', 'mean'), g=('g_mag', 'mean')).reset_index().sort_values(['source_id', 't'])
out = []
for q in c.itertuples():     # the table gives the first visit of each window; a window lasts at most 10 days
    s = v[v.source_id == q.source_id]; t0 = start[(q.source_id, q.transit_id)]; w = s[(s.t >= t0 - .01) & (s.t <= t0 + 10)]
    err = np.hypot(w.sd.fillna(.5) / np.sqrt(w.n), .2)
    out.append(pd.DataFrame(dict(number=q.number, day=(w.t - t0).round(5), residual_mas=w.al.round(4), error_mas=err.round(3), scan_angle_deg=w.scan.round(2), g_mag=w.g.round(4))))
V = pd.concat(out); V.to_csv(OUT + '/visits.csv', index=False)
c = c.rename(columns=dict(wobble_period='wobble_h', wobble_period_error='wobble_error_h', wobble_amplitude='wobble_mas', p_value='p_value_percent', average_apparent_diam='apparent_diameter_mas'))
c[['number', 'name', 'match', 'wobble_h', 'wobble_error_h', 'spin_h', 'lcdb_quality', 'wobble_over_spin', 'wobble_mas', 'p_value_percent', 'gaia_diameter_km', 'lcdb_diameter_km', 'apparent_diameter_mas', 'chance_half', 'chance_one', 'chance_two', 'chance_half_slow', 'chance_one_slow', 'chance_two_slow', 'other_wobbles_h', 'known_pair']].to_csv(OUT + '/candidates.csv', index=False)
print(len(c), 'asteroids', c.match.value_counts().to_dict(), len(V), 'visits', V.groupby('number').size().describe().to_dict())
