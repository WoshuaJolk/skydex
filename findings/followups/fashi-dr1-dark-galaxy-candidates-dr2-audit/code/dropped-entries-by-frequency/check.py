"""Every number on the page, from the tables beside this script (no downloads). python check.py"""
import json, os
import numpy as np, pandas as pd
from scipy.stats import poisson, fisher_exact
from lines import *
here = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: pd.read_csv(os.path.join(here, n)); q, H, ret, B = rd('dropped.csv'), rd('kept_by_frequency.csv'), rd('returned_candidates.csv'), json.load(open(os.path.join(here, 'build.json')))
cand, other = q[q.monaci == 1], q[q.monaci == 0]; strict = other[(other.strip == 0) & (other.dr2_within_6arcmin_300kms == 0)]; kept = H.kept.values
SEVEN = [1323.6, 1328.65, 1346.55, 1375.0, 1398.0, 1402.1, 1415.2]; CH = dict(all=H.chance_all.values, strict=H.chance_strict.values); near = lambda f, c, hw=.2: np.abs(np.asarray(f)-c) <= hw+1e-6
print('1. DR1 %d entries, DR2 %d; not found again %d, of them %d candidates of Monaci et al. (%d returned), %d others; strict sample %d' % (B['dr1'], B['dr2'], len(q), len(cand), len(ret), len(other), len(strict)))
for tag, s in (('all', other), ('strict', strict)): print('2. search,', tag, ' '.join('%.2f(%d/%.1f)' % w[:3] for w in find(hist(s.freq_mhz), CH[tag])))
print('   same search on sets that should have no pile-ups:'); [print('     ', k, v) for k, v in B['null'].items()]
print('3. MHz    cz    dropped expected | all DR1 entries there, share dropped, share 0.5-4 MHz beside | strict dropped expected | tracks | with a galaxy of those with redshift coverage')
tot = np.zeros(4); o, st = hist(other.freq_mhz), hist(strict.freq_mhz)
for c in SEVEN:
    k = edge(c); a = window(o, k, -.2, .2); n = window(kept, k, -.2, .2)+a; ex = expected(o, CH['all'], k); s = window(st, k, -.2, .2); es = expected(st, CH['strict'], k); w = other[near(other.freq_mhz, c)]; g = w[w.redshift_coverage == 1]; tot += a, ex, s, es
    print('  %.2f %6.0f  %3d %5.1f | %4d %.3f %.3f | %3d %5.1f | %2d | %d of %d' % (c, C*(F0/c-1), a, ex, n, a/n, beside(o, k)/(beside(o, k)+beside(kept, k)), s, es, len(set(track(w.dec))), g.galaxy_at_velocity.sum(), len(g)))
print('   1402.1: %d of %d north of Dec +52' % ((other[near(other.freq_mhz, 1402.1)].dec > 52).sum(), near(other.freq_mhz, 1402.1).sum()))
print('   sum: %d dropped, %.0f expected | strict %d, %.0f expected' % tuple(tot))
w = other[np.any([near(other.freq_mhz, c) for c in SEVEN], axis=0) & (other.redshift_coverage == 1)]; print('   sum with redshift coverage: %d, of them %d with a galaxy at their velocity' % (len(w), w.galaxy_at_velocity.sum()))
w = q[near(q.freq_mhz, 1415.2)]; print('   1415.2 with the candidates: %d, of them %d between Dec +42 and +49' % (len(w), w.dec.between(42, 49).sum()))
for c in (1360.15, 1369.75): k = edge(c); a, ex = window(o, k, -.2, .2), expected(o, CH['all'], k); print('   unlabelled peak %.2f: %d dropped, %.1f expected, Poisson p %.0e (limit 1e-05)' % (c, a, ex, poisson.sf(a-1, ex)))
# 4 held out: find the frequencies in 9 of 10 groups of scan tracks, count in the tenth
for tag, s in (('all', other), ('strict', strict)):
    fold = (track(s.dec)*7) % 10; seen = ex = 0
    for i in range(10):
        a, b = s[fold != i], s[fold == i]; L = [w[0] for w in find(hist(a.freq_mhz), CH[tag])]; seen += sum(near(b.freq_mhz, c).sum() for c in L); hb = hist(b.freq_mhz); ex += sum(window(hb, edge(c), -4, 4) and expected(hb, CH[tag], edge(c)) for c in L)
    print('4. held out, %s: %d of %d on frequencies found without them, %.0f expected' % (tag, seen, len(s), ex))
# 5 candidates
c = 1415.2; hc = hist(cand.freq_mhz); inside = cand[near(cand.freq_mhz, c)]; flat = beside(hc, edge(c))/7*.4
print('5. candidates within 0.2 MHz of the seven:', {x: int(near(cand.freq_mhz, x).sum()) for x in SEVEN}, 'returned', int(sum(near(ret.freq, x).sum() for x in SEVEN)), '| lowest frequency of a candidate %.2f' % min(cand.freq_mhz.min(), ret.freq.min()))
print('   1415.2: %d missing candidates, %.1f expected from 0.5-4 MHz beside, %.1f from the whole band 1404.0-1419.0' % (len(inside), flat, len(cand)*.4/15)); print(inside[['id', 'name', 'freq_mhz', 'cz']].to_string(index=False))
i = cand[cand.freq_mhz.between(1404, 1419)]; _, u = np.unique(track(i.dec), return_inverse=True); rng = np.random.default_rng(3); sh = np.array([(np.abs((i.freq_mhz.values-1404+rng.uniform(0, 15, u.max()+1)[u]) % 15+1404-c) <= .2).sum() for _ in range(20000)])
print('   whole scan tracks moved together by random amounts: mean %.2f, share with %d or more %.4f' % (sh.mean(), len(inside), (1+(sh >= len(inside)).sum())/20001))
print('   these %d candidates lie on %d scan tracks, the %d other dropped entries there on %d' % (len(inside), len(set(track(inside.dec))), near(other.freq_mhz, c).sum(), len(set(track(other[near(other.freq_mhz, c)].dec)))))
print('   entries on 1415.2 that are not candidates: %d, of them %d with a DR2 source within 6 arcmin and 300 km/s' % (near(other.freq_mhz, c).sum(), other[near(other.freq_mhz, c)].dr2_within_6arcmin_300kms.sum()))
x = 1411.9; hw = [near(cand.freq_mhz, x).sum(), near(strict.freq_mhz, x).sum()]; print('   1411.9: %d missing candidates, %.1f expected from beside; other strict %d, expected %.1f' % (hw[0], beside(hc, edge(x))/7*.4, hw[1], expected(st, CH['strict'], edge(x))))
g = np.arange(1404.2, 1418.9, .05); mx = lambda F: max(near(F, y).sum() for y in g); m0 = mx(i.freq_mhz); r = [mx((i.freq_mhz.values-1404+rng.uniform(0, 15, u.max()+1)[u]) % 15+1404) for _ in range(2000)]; print('   fullest 0.4 MHz anywhere: %d; tracks moved: mean %.1f, share as full %.4f' % (m0, np.mean(r), (1+sum(y >= m0 for y in r))/2001))
# 6 galaxies
z = strict[strict.redshift_coverage == 1]; on = lambda F, s=0.: np.any([near(F, y+s) for y in SEVEN], axis=0); ks = [edge(y) for y in SEVEN]; at = lambda h: sum(window(h, k, -.2, .2) for k in ks)
def ring(h):
    m = np.zeros(NB, bool)
    for k in ks: m[max(k-80, 0):k-10] = m[k+10:k+80] = True
    for k in ks: m[k-10:k+10] = False
    return h[m].sum()
hg, hn = hist(z[z.galaxy_at_velocity == 1].freq_mhz), hist(z[z.galaxy_at_velocity == 0].freq_mhz); kg, kn = H.kept_z_galaxy.values, H.kept_z_none.values
print('6. redshift coverage; at the seven: dropped with galaxy %d, without %d; kept with %d, without %d (%.0f%% with)' % (at(hg), at(hn), at(kg), at(kn), 100*at(kg)/(at(kg)+at(kn))))
print('   entries with a galaxy: dropped %d of %d at the seven, %d of %d beside: %.2f%% and %.2f%%, Fisher p %.1e' % (at(hg), at(hg)+at(kg), ring(hg), ring(hg)+ring(kg), 100*at(hg)/(at(hg)+at(kg)), 100*ring(hg)/(ring(hg)+ring(kg)), fisher_exact([[at(hg), at(kg)], [ring(hg), ring(kg)]])[1]))
print('   without one: dropped %d of %d at the seven, %d of %d beside: %.1f%% and %.1f%%' % (at(hn), at(hn)+at(kn), ring(hn), ring(hn)+ring(kn), 100*at(hn)/(at(hn)+at(kn)), 100*ring(hn)/(ring(hn)+ring(kn))))
print('   kept entries like them (signal, width, flux, frequency) with a galaxy: %.0f%%' % (100*B['with_galaxy']['share_of_similar_kept']))
print('   chance of a galaxy within 3 arcmin and 100 km/s at a place 0.5 deg away: %.4f' % B['chance_galaxy_at_moved_place'])
# 7 are DR2's own new entries at these frequencies short of galaxies? Expected number without a galaxy: number with one, times the ratio beside; compared with the whole list of seven moved by 0.6 to 6 MHz
a, b = H.dr2_new_galaxy.values, H.dr2_new_none.values; ra = lambda k: window(b, k, -.2, .2)/(window(a, k, -.2, .2)*beside(b, k)/np.maximum(beside(a, k), 1))
pool = lambda sh: sum(window(b, k+sh, -.2, .2) for k in ks)/sum(window(a, k+sh, -.2, .2)*beside(b, k+sh)/beside(a, k+sh) for k in ks)
mv = np.array([pool(sh) for sh in range(-120, 121) if abs(sh) >= 12]); al = np.arange(edge(1310), edge(1416)); every = ra(al)
print('7. new DR2 entries without a galaxy, seen over expected: the seven together %.2f; list moved %.2f +- %.2f, share as high %.3f' % (pool(0), mv.mean(), mv.std(), (mv >= pool(0)).mean()))
print('   each (share of all frequencies as high):', ' '.join('%.2f: %.2f (%.2f)' % (c, ra(k), (every >= ra(k)).mean()) for c, k in zip(SEVEN, ks)))
# 8 interference lines printed by Shu et al. 2026 (arXiv:2603.19777, section 4.5 and Fig. 10): 2022 data and March 2021 data
SHU = np.array([1317.00, 1323.70, 1333.23, 1336.21, 1348.10, 1353.60, 1357.66, 1360.00, 1367.87, 1374.11, 1381.05, 1384.51, 1392.69, 1401.97, 1404.53, 1405.75, 1407.27, 1415.90, 1417.17, 1303.91, 1320.11, 1324.20, 1336.40, 1368.60, 1372.49, 1375.02, 1388.13])
rng = np.random.default_rng(8); S7 = np.array(SEVEN); hit = lambda c: int((np.abs(c[:, None]-SHU).min(1) <= .2+1e-6).sum()); mv = np.array([hit(S7+rng.uniform(.6, 6, 7)*rng.choice([-1, 1], 7)) for _ in range(20000)])
print('8. of the seven within 0.2 MHz of a printed interference line: %d (%s); each moved by its own 0.6-6 MHz: mean %.2f, share as many %.3f' % (hit(S7), ', '.join('%.2f' % SHU[np.abs(SHU-c).argmin()] for c in SEVEN if np.abs(SHU-c).min() <= .2), mv.mean(), (mv >= hit(S7)).mean()))
def whole(L): kk = [edge(c) for c in L if 1306 < c < 1419]; return sum(window(o, k, -.2, .2) for k in kk)/sum(expected(o, CH['all'], k) for k in kk)
w0 = whole(SHU); mv = np.array([whole(SHU+rng.uniform(.6, 4, len(SHU))*rng.choice([-1, 1], len(SHU))) for _ in range(2000)]); print('   dropped entries near any printed line, seen over expected: %.2f; lines moved %.2f +- %.2f, share as high %.3f' % (w0, mv.mean(), mv.std(), (mv >= w0).mean()))
