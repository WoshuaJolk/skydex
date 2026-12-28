"""Recompute the quoted numbers from the attached tables (standard Python only).

Run from the repository root:  python3 findings/code/uncatalogued-main-belt-asteroid-three-oppositions-ih18a02/recompute.py
The orbit fit itself (N-body, Sun and planets) is refit_all.py with linkfit.py; it needs numpy, scipy, astropy and JPL positions of the observatories.
"""
import csv, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
P = rd("positions.csv"); U = [p for p in P if p["used_in_fit"] == "1"]
night = lambda p: (p["station"], int(float(p["mjd_utc_mid"]) + (0.2 if p["station"] in ("W84", "X11") else 0.9 if p["station"] in ("568", "F51") else 0.5)))
mj = [float(p["mjd_utc_mid"]) for p in U]
print(f"positions used in the fit: {len(U)} on {len({night(p) for p in U})} nights, {U[0]['date_utc'][:10]} to {U[-1]['date_utc'][:10]} ({max(mj) - min(mj):.0f} days)")
for s in sorted({p["station"] for p in U}): print(f"   {s} {[p['telescope'] for p in U if p['station'] == s][0]}: {sum(p['station'] == s for p in U)} positions, years {sorted({p['date_utc'][:4] for p in U if p['station'] == s})}")
r = [float(p[k]) for p in U for k in ("res_east_arcsec", "res_north_arcsec")]
chi = sum((float(p["res_east_arcsec"]) / float(p["err_east_arcsec"])) ** 2 + (float(p["res_north_arcsec"]) / float(p["err_north_arcsec"])) ** 2 for p in U)
print(f"observed minus orbit: rms {math.sqrt(sum(x * x for x in r) / len(r)):.3f} arcsec, largest {max(abs(x) for x in r):.2f} arcsec, chi-square {chi:.1f} for {len(r)} numbers")
print(f"years with positions: {sorted({p['date_utc'][:4] for p in U})}; not used: {[(p['date_utc'][:10], p['note']) for p in P if p['used_in_fit'] == '0']}")
O = json.load(open(os.path.join(HERE, "orbit.json"))); e = O["elements"]; H = O["absolute_magnitude_H"]
print(f"orbit: a {e['a']:.4f} au, e {e['e']:.4f}, i {e['i']:.3f} deg; perihelion {e['a'] * (1 - e['e']):.3f} au, aphelion {e['a'] * (1 + e['e']):.3f} au, period {e['a'] ** 1.5:.2f} yr")
print(f"H about {H}: diameter {1329 / math.sqrt(0.25) * 10 ** (-H / 5):.1f} to {1329 / math.sqrt(0.05) * 10 ** (-H / 5):.1f} km for albedo 0.25 to 0.05")
print(f"TESS stack detections: {len(rd('tess_detections.csv'))}; chi-square against the orbit {O['fit']['tess_chi2']:.1f} for {O['fit']['tess_numbers']} numbers ({O['fit']['tess_chi2_alone']:.1f} for the TESS-only orbit)")
W = rd("wrong_motion_stacks.csv"); real = float([w for w in W if w["is_real_motion"] == "1"][0]["strongest_peak_sigma"]); wrong = [float(w["strongest_peak_sigma"]) for w in W if w["is_real_motion"] == "0"]
print(f"VST stack on the predicted motion: {real:.1f} sigma; {sum(x >= real for x in wrong)} of {len(wrong)} wrong-motion stacks reach that anywhere in the patch (their median {sorted(wrong)[len(wrong) // 2]:.1f})")
if os.path.exists(os.path.join(HERE, "tracklet_vs_blind_orbit.csv")):
    for t in rd("tracklet_vs_blind_orbit.csv"): print(f"   {t['tracklet']} MJD {t['mjd_utc']}: observed minus the orbit fitted WITHOUT it: east {t['observed_minus_predicted_east_arcsec']}, north {t['observed_minus_predicted_north_arcsec']} arcsec")
