"""Recomputes every number of the entry from stars.csv and control.csv. Needs numpy and pandas. Runs offline in a second."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent
s, c = (pd.read_csv(H / f, dtype={'gaia_dr4': str}) for f in ('stars.csv', 'control.csv'))
bad = []
def ck(n, got, want, tol=0):
    ok = abs(got - want) <= tol; print('ok  ' if ok else 'BAD ', n, '%.5g' % got, '(text: %g)' % want); bad.append(n) if not ok else None
def below(t):
    """Magnitudes fainter than the classical and the type II relation. W = M_G - 1.90 (BP - RP), from the raw DR4 parallax."""
    x = np.log10(t.period_d); w = t.g_mag + 5 * np.log10(t.parallax) - 10 - 1.90 * t.bp_rp
    return w + 3.216 + 3.153 * (x + np.where(t.vsx_type == 'DCEPS', .127, 0)), w + 1.491 + 2.592 * x
S1, S2 = .271, .294                                  # scatter of the two relations
dc, dt = below(s); cc, ct = below(c)
A = (dc > 8 * S1) & (dt > 8 * S2); B = (dc > 4 * S1) & (dt > 4 * S2)
ck('stars in the main list', A.sum(), 252); ck('  graded A', (s.grade == 'A').sum(), 252); ck('weaker list', (B & ~A).sum(), 64)
ck('  every star passes the looser cut', B.sum(), len(s)); ck('smallest gap (mag)', np.minimum(dc, dt)[A].min(), 2.35, .01); ck('median gap (mag)', np.minimum(dc, dt)[A].median(), 4, .05)
ck('control stars', len(c), 1053); ck('  failing the main cut', ((cc > 8 * S1) & (ct > 8 * S2)).sum(), 10); ck('  failing the looser cut', ((cc > 4 * S1) & (ct > 4 * S2)).sum(), 12)
ck('parallax over error, smallest', (s.parallax / s.parallax_error).min(), 10.4, .05); ck('ruwe below 1.4', (s.ruwe < 1.4).all(), 1)
ck('radius, median, main list (Suns)', s.radius_dr4[A].median(), 3.1, .05); ck('  95 per cent below', s.radius_dr4[A].quantile(.95), 9.6, .05); ck('  control median', c.radius_dr4.median(), 46, .5)
v = s[A]; a = v.class_asassn.fillna(''); o = v.other_class.value_counts()
ck('with another class', (v.other_class != 'no other class').sum(), 176); ck('  spotted or rotating', o['spotted or rotating'], 140); ck('  eclipsing or ellipsoidal', o['eclipsing or ellipsoidal'], 9); ck('  long period', o['long period'], 8)
ck('  delta Scuti', o['delta Scuti'], 3); ck('  young star', o['young star'], 3); ck('  two different classes', o[o.index.str.startswith('mixed')].sum(), 13); ck('no other class', o['no other class'], 76)
ck('ASAS-SN catalogue: rotation', a.isin(['ROT', 'ROT:']).sum(), 130); ck('  still a Cepheid', a.isin(['CWA', 'CWB', 'DCEP', 'DCEPS']).sum(), 33); ck('SIMBAD: some Cepheid type', v.class_simbad.isin(['WV*', 'cC*', 'Ce*', 'Ce?']).sum(), 81)
ck('VSX type CEP', (v.vsx_type == 'CEP').sum(), 98); ck('  classical', v.vsx_type.isin(['DCEP', 'DCEPS']).sum(), 69); ck('  type II', v.vsx_type.isin(['CWA', 'CWB']).sum(), 85); ck('  anomalous', (v.vsx_type == 'ACEP').sum(), 0)
p = v.name.str.extract('^([A-Za-z]+)')[0]; ck('WISE names', (p == 'WISE').sum(), 93); ck('ASAS-SN names', (p == 'ASASSN').sum(), 76); ck('control stars in the 2026 list', c.in_list_2026.sum(), 869)
ck('  range of periods, lowest', v.period_d.min(), 0.81, .01); ck('  highest', v.period_d.max(), 45, .5); ck('smaller than 4 Suns', (v.radius_dr4 < 4).sum(), 179)
O = pd.read_csv(H / 'ogle_control.csv'); f = (O.parallax / O.parallax_error > 10) & (O.ruwe < 1.4) & O.bp_rp.notna(); ck('OGLE Cepheids of the Magellanic Clouds with a false parallax', f.sum(), 4); ck('  share of 9660 (per cent)', 100 * f.sum() / 9660, .04, .002)
w = lambda t: t.g_mag + 5 * np.log10(t.parallax) - 10 - 1.9 * t.bp_rp
z = pd.read_csv(H / 'chart.csv'); ck('chart rows', np.abs(np.sort(z.w_mag[z.group.str.startswith('In VSX')]) - np.sort(w(s[A]))).max(), 0, .0011)
L = pd.read_csv(H / 'lightcurves.csv', dtype={'gaia_dr4': str}, keep_default_na=False); k = (L.explained >= .9) & (L.half_ratio >= .7); m = (L.list == 'A') & (L.why_removed == ''); q = L.list == 'control'
ck('light curves, main list', m.sum(), 252); ck('  one steady smooth curve', (k & m).sum(), 24); ck('  hardly varying', (L.g_scatter[m] < .01).sum(), 16); ck('light curves, control', q.sum(), 40); ck('  one steady smooth curve', (k & q).sum(), 34)
ck('  blue over red below 1.4, list', (k & m & (L.bp_over_rp < 1.4)).sum(), 24); ck('  blue over red 1.4 or more, control', (k & q & (L.bp_over_rp >= 1.4)).sum(), 31)
ck('removed after the light curves', (L.why_removed != '').sum(), 16); ck('  none of them left in the list', s.gaia_dr4.isin(L.gaia_dr4[L.why_removed != '']).sum(), 0)
print('FAILED: ' + ', '.join(bad) if bad else 'ALL OK'); sys.exit(bool(bad))
