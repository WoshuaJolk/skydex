"""Blind test of the joint TESS + Gaia DR3 orbits of Banyal et al. (Zenodo 10.5281/zenodo.24547891,
deposited 2026-11-26, before Gaia DR4) against the Gaia DR4 two-body orbits (released 2026-12-02).

Inputs (same folder):
  eclipsing_systems.csv  from the Banyal et al. record (unchanged)
  dr4.csv                Gaia DR4 gaiadr4.nss_two_body_orbit rows for the 127 source_ids (query in README)
  dr3.csv                Gaia DR3 gaiadr3.nss_two_body_orbit rows for the same source_ids
Outputs: comparison.csv, summary.json, fig1_pulls.png, fig2_eccentricity.png
Rules (fixed before the comparison was made, 2026-12-24):
  * use the 121 systems with final_sample = True;
  * Gaia DR4 and DR3 can give a source several solutions: take the non-'Alternative' solution whose
    period is closest to the joint-fit period;
  * pull z = (DR4 - joint) / sqrt(err_DR4^2 + err_joint^2), joint error = mean of the _lo/_hi half-widths;
  * omega: for astrometry-only solutions (solution_type starting 'Orbital') omega is known only modulo 180 deg;
  * inclination: Gaia DR4 i is compared with the joint-fit inc after folding i > 90 deg to 180 - i;
  * 'disagrees' means |z| > 5 in any of P, e, omega."""
import json, os, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__))
e = pd.read_csv(os.path.join(H, 'eclipsing_systems.csv')); e = e[e.final_sample].copy()
g4 = pd.read_csv(os.path.join(H, 'dr4.csv')); g3 = pd.read_csv(os.path.join(H, 'dr3.csv'))


def pick(g, sid, P):
    s = g[g.source_id == sid].copy()
    if s.empty: return None
    s['alt'] = s.solution_type.str.contains('Alternative'); s['dp'] = abs(np.log(s.period / P))
    return s.sort_values(['alt', 'dp']).iloc[0]


def half(r, c): return (r[c + '_lo'] + r[c + '_hi']) / 2


rows = []
for _, r in e.iterrows():
    s4 = pick(g4, r.Gaia_DR3, r.P); s3 = pick(g3, r.Gaia_DR3, r.P)
    o = dict(TIC=int(r.TIC), Gaia=int(r.Gaia_DR3), group=r.group, dr3_type=r.nss_solution_type, cls=r['class'], n_events=int(r.n_events),
             P_joint=r.P, eP_joint=half(r, 'P'), e_joint=r.e, ee_joint=half(r, 'e'), w_joint=r.omega, ew_joint=half(r, 'omega'),
             i_joint=r.inc, ei_joint=half(r, 'inc'))
    if s3 is not None:
        o.update(P_dr3=s3.period, eP_dr3=s3.period_error, e_dr3=s3.eccentricity, ee_dr3=s3.eccentricity_error)
    if s4 is None:
        o['dr4_type'] = 'none'; rows.append(o); continue
    o.update(dr4_type=s4.solution_type, n_dr4_solutions=int((g4.source_id == r.Gaia_DR3).sum()), P_dr4=s4.period, eP_dr4=s4.period_error,
             e_dr4=s4.eccentricity, ee_dr4=s4.eccentricity_error, w_dr4=s4.arg_periastron, ew_dr4=s4.arg_periastron_error,
             i_dr4=s4.inclination, ei_dr4=s4.inclination_error, sig_dr4=s4.significance)
    o['zP'] = (s4.period - r.P) / np.hypot(s4.period_error, o['eP_joint'])
    o['ze'] = (s4.eccentricity - r.e) / np.hypot(s4.eccentricity_error, o['ee_joint'])
    dw = ((s4.arg_periastron - r.omega + 180) % 360) - 180
    if s4.solution_type.startswith('Orbital'): dw = ((dw + 90) % 180) - 90
    o['dw'] = dw; o['zw'] = dw / np.hypot(s4.arg_periastron_error, o['ew_joint'])
    if np.isfinite(s4.inclination):
        ii = s4.inclination if s4.inclination <= 90 else 180 - s4.inclination
        o['zi'] = (ii - r.inc) / np.hypot(s4.inclination_error, o['ei_joint'])
    if s3 is not None and np.isfinite(s3.eccentricity):
        o['ze_dr3_dr4'] = (s4.eccentricity - s3.eccentricity) / np.hypot(s4.eccentricity_error, s3.eccentricity_error)
        o['ze_joint_dr3'] = (r.e - s3.eccentricity) / np.hypot(o['ee_joint'], s3.eccentricity_error)
        o['zP_dr3_dr4'] = (s4.period - s3.period) / np.hypot(s4.period_error, s3.period_error)
    rows.append(o)
c = pd.DataFrame(rows)
c['disagrees'] = (c[['zP', 'ze', 'zw']].abs() > 5).any(axis=1)
c.to_csv(os.path.join(H, 'comparison.csv'), index=False)
k = c[c.dr4_type != 'none']
S = dict(final_sample=len(c), with_dr4=int(len(k)), no_dr4=c[c.dr4_type == 'none'].TIC.tolist(), dr4_types=k.dr4_type.value_counts().to_dict())
for z in ('zP', 'ze', 'zw', 'zi'):
    x = k[z].dropna()
    S[z] = dict(n=int(len(x)), median_abs=round(float(x.abs().median()), 2), within2=round(float((x.abs() < 2).mean()), 3),
                within3=round(float((x.abs() < 3).mean()), 3), over5=int((x.abs() > 5).sum()),
                expected_within2_if_gaussian=0.954)
S['n_disagree'] = int(k.disagrees.sum())
S['disagree_TIC'] = k[k.disagrees].TIC.tolist()
d = k[k.disagrees & k.ze_dr3_dr4.notna()]
S['eccentric_outliers_dr4_closer_to_dr3_than_joint'] = int((abs(d.e_dr4 - d.e_dr3) < abs(d.e_dr4 - d.e_joint)).sum())
S['eccentric_outliers_n'] = int(len(d))
x = k.dropna(subset=['ze_dr3_dr4'])
S['e_dr3_vs_dr4_within2'] = round(float((x.ze_dr3_dr4.abs() < 2).mean()), 3)
S['e_joint_minus_dr4_median'] = round(float((k.e_joint - k.e_dr4).median()), 4)
S['e_joint_gt_dr4_fraction'] = round(float((k.e_joint > k.e_dr4).mean()), 3)
json.dump(S, open(os.path.join(H, 'summary.json'), 'w'), indent=1, default=float)
print(json.dumps(S, indent=1, default=float))
cols = ['TIC', 'Gaia', 'group', 'dr4_type', 'n_events', 'P_joint', 'P_dr3', 'P_dr4', 'zP', 'e_joint', 'e_dr3', 'e_dr4', 'ze', 'dw', 'zw']
print(k[k.disagrees][cols].round(4).to_string())

# figures
fig, ax = plt.subplots(1, 4, figsize=(13, 3.2))
for a, (z, lab) in zip(ax, (('zP', 'period'), ('ze', 'eccentricity'), ('zw', 'argument of periastron'), ('zi', 'inclination'))):
    x = k[z].dropna().clip(-10, 10)
    a.hist(x, bins=np.arange(-10, 10.5, 1), color='#4c72b0', edgecolor='white')
    gx = np.linspace(-10, 10, 400); a.plot(gx, len(x) * np.exp(-gx ** 2 / 2) / np.sqrt(2 * np.pi), 'k-', lw=1)
    a.set_title(f'{lab} (n = {len(x)})', fontsize=9); a.set_xlabel('(DR4 − prediction) / combined error', fontsize=8)
    a.axvline(-5, color='#c44e52', lw=.7, ls=':'); a.axvline(5, color='#c44e52', lw=.7, ls=':')
ax[0].set_ylabel('systems'); fig.text(0.5, -0.02, 'Values beyond ±10 are shown in the end bins. Black curve: expected if all errors were right.', ha='center', fontsize=8)
plt.tight_layout(); plt.savefig(os.path.join(H, 'fig1_pulls.png'), dpi=150, bbox_inches='tight'); plt.close()

fig, ax = plt.subplots(1, 2, figsize=(10, 4.2))
ok = k[~k.disagrees]; bad = k[k.disagrees]
for a, (xc, xl) in zip(ax, (('e_joint', 'eccentricity, TESS + DR3 joint fit (prediction)'), ('e_dr3', 'eccentricity, Gaia DR3'))):
    a.errorbar(ok[xc], ok.e_dr4, yerr=ok.ee_dr4, fmt='o', ms=3, color='#4c72b0', alpha=.7, elinewidth=.6, label='agree (all |z| ≤ 5)')
    a.errorbar(bad[xc], bad.e_dr4, yerr=bad.ee_dr4, fmt='s', ms=4, color='#c44e52', elinewidth=.6, label='disagree (some |z| > 5)')
    a.plot([0, 1], [0, 1], 'k-', lw=.6); a.set_xlim(-.02, 1); a.set_ylim(-.02, 1); a.set_xlabel(xl, fontsize=9); a.set_ylabel('eccentricity, Gaia DR4', fontsize=9)
    for _, r in bad.iterrows():
        if abs(r.e_joint - r.e_dr4) > 0.15: a.annotate(str(r.TIC), (r[xc], r.e_dr4), fontsize=6.5, xytext=(3, -8), textcoords='offset points')
ax[0].legend(fontsize=7.5, loc='upper left')
plt.tight_layout(); plt.savefig(os.path.join(H, 'fig2_eccentricity.png'), dpi=150); plt.close()
