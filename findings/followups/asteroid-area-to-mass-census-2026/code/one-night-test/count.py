"""Recounts the sample numbers of the page from pushes.csv (one row per asteroid of the random sample), third_fit.csv and start.csv. Python standard library only."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(H, 'pushes.csv')))); f = lambda r, k: float(r[k])
def share(k, n): return '%d of %d = %.0f%% +- %.0f%%' % (k, n, 100*k/n, 100*math.sqrt(k*(n-k)/n**3))
G = [r for r in R if r['reproduced'] == '1' and f(r, 'snr') >= 3]; W = [r for r in G if f(r, 'snr_without') < 3]
print('asteroids fitted: %d; JPL value reproduced: %d; of those at 3 sigma or more: %d' % (len(R), sum(r['reproduced'] == '1' for r in R), len(G)))
print('FIRST FIT, below 3 sigma without the most influential night:', share(len(W), len(G)))
S = [r for r in R if r['fit2_reproduced'] == '1' and f(r, 'fit2_snr') >= 3]; print('SECOND FIT (refit.py):', share(sum(f(r, 'fit2_snr_without') < 3 for r in S), len(S)))
T = [r for r in csv.DictReader(open(os.path.join(H, 'third_fit.csv')))]; T3 = [r for r in T if f(r, 'snr') >= 3]; print('THIRD FIT, own random sample of %d:' % len(T), share(sum(f(r, 'snr_without') < 3 for r in T3), len(T3)))
D = {r['des'] for r in csv.DictReader(open(os.path.join(H, 'start.csv'))) if r['in_sample'] == '1'}; O = [r for r in T3 if r['asteroid'] not in D]
print('   of its %d asteroids %d are also in the first random sample of %d; of the other %d, %d reach 3 sigma and %d of these fall below it' % (len(T), sum(r['asteroid'] in D for r in T), len(D), sum(r['asteroid'] not in D for r in T), len(O), sum(f(r, 'snr_without') < 3 for r in O)))
print('below 3 sigma without one night in both the first and the second fit: %d' % sum(r in S and f(r, 'fit2_snr_without') < 3 for r in W))
print('by significance with all data:', '; '.join('%g to %g sigma: %d of %d' % (a, b, sum(a <= f(r, 'snr') < b for r in W), sum(a <= f(r, 'snr') < b for r in G)) for a, b in ((3, 5), (5, 7), (7, 10), (10, 999))))
print('5 sigma or more with all data, below 3 without one night:', share(sum(f(r, 'snr') >= 5 for r in W), sum(f(r, 'snr') >= 5 for r in G)))
print('expected if every night is good: %.1f (noise as large as the errors), %.1f (noise as large as the real scatter)' % (sum(f(r, 'chance_good_nights') for r in G), sum(f(r, 'chance_good_nights_scatter') for r in G)))
print('disagreement of the critical night with all others, largest chi2 of two numbers among the %d: %.1f (13.8 = 1 in 1,000)' % (len(W), max(f(r, 'night_chi2') for r in W)))
g = lambda r: f(r, 'night_chi2')/f(r, 'scatter')**2 > 13.8
print('   with errors scaled to the scatter, beyond 13.8: %d of %d; the most influential nights of the other asteroids: %d of %d' % (sum(map(g, W)), len(W), sum(g(r) for r in G if r not in W), len(G)-len(W)))
print('median error, ours over JPL\'s: %.2f' % sorted(f(r, 'sA2')/f(r, 'jpl_sA2') for r in R)[len(R)//2])
print('all nights of the %d: %d beyond 13.8 out of %d, %.0f expected' % (len(G), sum(int(r['nights_beyond_13p8']) for r in G), sum(int(r['nights_tested']) for r in G), sum(int(r['nights_tested']) for r in G)/1000))
print('of the %d, the other nights could not see the push even at 1 sigma: %d' % (len(W), sum(f(r, 'push_snr_in_other_nights') < 1 for r in W)))
print('of the %d, the larger error without the night is enough (A2 with all nights / error without the night is below 3): %d' % (len(W), sum(abs(f(r, 'A2'))/f(r, 'sA2_without') < 3 for r in W)))
print('of the %d, the critical night is the first of all: %d; the last: %d' % (len(W), sum(r['gap_before_d'] == '' for r in W), sum(r['gap_after_d'] == '' for r in W)))
Q = [r for r in R if r['reproduced'] == '1' and f(r, 'snr')/f(r, 'scatter') >= 3]; print('errors scaled to each asteroid\'s own scatter (median %.2f of the errors):' % sorted(f(r, 'scatter') for r in G)[len(G)//2], share(sum(f(r, 'snr_without')/f(r, 'scatter') < 3 for r in Q), len(Q)))
print('\nsame night in Table B.4 of Fenucci et al. 2024 (their sigma without it, ours):', '; '.join('%s %s, %.1f' % (r['name'], r['esa2023_snr_without'], f(r, 'snr_without')) for r in W if r['esa2023_snr_without']))
print('\nthe %d, largest relative loss first:\n%-26s %6s %8s  %-10s %-8s %14s' % (len(W), 'asteroid', 'all', 'without', 'night', 'station', 'second fit'))
for r in W: print('%-26s %6.1f %8.1f  %-10s %-8s %6.1f > %4.1f' % (r['name'], f(r, 'snr'), f(r, 'snr_without'), r['night'], r['station'], f(r, 'fit2_snr'), f(r, 'fit2_snr_without')))
