"""Figure + timing table for the TIC 130157843 check.
Usage: python fig130.py <outdir with tim130_r2.0.json, ztf130.json, fit130.json> <author eclipse_times.csv> <figdir>"""
import sys, os, json, csv
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt

D, AUTH, FD = sys.argv[1:4]
os.makedirs(FD, exist_ok=True)
T = json.load(open(os.path.join(D, 'tim130_r2.0.json')))['rows']
Zall = json.load(open(os.path.join(D, 'ztf130.json')))
Z = [r for r in Zall if not r['edge'] and r['depth_scale'] > 0.3]
F = json.load(open(os.path.join(D, 'fit130.json')))['tess_ztf']
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fit130.py')).read().split('def model(')[0].split('D = sys.argv')[0])
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fit130.py')).read()
exec('def ltte(' + src.split('def ltte(')[1].split('def model(')[0])
q = [F[k] for k in ('P_d', 'e', 'w', 'tp', 'K_min', 'c0', 'c1')]
mod = lambda t: q[5] + q[6] * (np.asarray(t) - 3000) / 1000 + ltte(np.asarray(t, float), *q[:5])
A = list(csv.DictReader(open(AUTH)))
ta = np.array([float(r['time_btjd']) for r in A]); ya = np.array([float(r['minutes_late']) for r in A])
tt = np.array([r['t_mid'] for r in T]); yt = np.array([r['comb'] for r in T]); et = np.array([r['ecomb'] for r in T])
# author's times are against a clock with a different zero point/slope: match with a straight line
m = np.array([np.argmin(np.abs(tt - x)) for x in ta])
c = np.polyfit(ta, yt[m] - ya, 1); ya2 = ya + np.polyval(c, ta)
print('author vs mine after a straight line: rms', np.std(yt[m] - ya2).round(2), 'min, max', np.max(np.abs(yt[m] - ya2)).round(2))
yr = lambda b: 2014.0 + (np.asarray(b) + 2457000 - 2456658.5) / 365.25
fig, ax = plt.subplots(2, 1, figsize=(7.2, 4.6), sharex=True, gridspec_kw=dict(height_ratios=[3, 1.2], hspace=.06))
g = np.linspace(1300, 5300, 2000)
ax[0].plot(yr(g), mod(g), color='#555', lw=1.6, label='orbit fitted to TESS + ZTF (this note)')
cols = dict(zg='#1a7f4b', zr='#b5422a', zi='#6b4ca3')
for b in ('zg', 'zr', 'zi'):
    s = [r for r in Z if r['band'] == b]
    if s:
        ax[0].errorbar(yr([r['t_mid'] for r in s]), [r['shift'] for r in s], [r['err'] for r in s], fmt='s', ms=4.5,
                       color=cols[b], mfc='white', mew=1.3, lw=1, capsize=0, label=f'ZTF {b[1]} (one season, one field)')
        ax[1].errorbar(yr([r['t_mid'] for r in s]), [r['shift'] - mod(r['t_mid']) for r in s], [r['err'] for r in s],
                       fmt='s', ms=4.5, color=cols[b], mfc='white', mew=1.3, lw=1, capsize=0)
ax[0].errorbar(yr(tt), yt, et, fmt='o', ms=5, color='#1f4e9c', lw=1, capsize=0, label='TESS, our timings (one per orbit)')
ax[0].plot(yr(ta), ya2, 'x', color='k', ms=6, mew=1, label="TESS, author's timings (zero point matched)")
ax[1].errorbar(yr(tt), yt - mod(tt), et, fmt='o', ms=5, color='#1f4e9c', lw=1, capsize=0)
for b, lab in ((4405, 'Jan 2027'), (5060, 'Oct 2028')):
    ax[0].axvline(yr(b), color='#999', ls=':', lw=1); ax[0].text(yr(b) + .05, -21, lab, fontsize=7.5, color='#555')
ax[1].axhline(0, color='#555', lw=1)
ax[0].set_ylabel('eclipses late (min)'); ax[1].set_ylabel('minus orbit'); ax[1].set_xlabel('year')
ax[0].legend(fontsize=7, loc='upper left', ncol=2, frameon=False); ax[0].set_ylim(-24, 27)
for a in ax:
    a.spines[['top', 'right']].set_visible(False); a.grid(alpha=.25, lw=.5)
fig.savefig(os.path.join(FD, 'fig1.png'), dpi=200, bbox_inches='tight')
with open(os.path.join(FD, 'timings130.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['source', 'band_or_sector', 'field', 'time_btjd', 'minutes_late', 'error_min', 'n_points', 'used_in_fit'])
    for r in T:
        w.writerow(['TESS', r['sector'], '', round(r['t_mid'], 3), round(r['comb'], 2), round(r['ecomb'], 2), r['n_p'] + r['n_s'], 1])
    for r in Zall:
        ok = int(not r['edge'] and r['depth_scale'] > 0.3)
        w.writerow(['ZTF', r['band'], r['oid'], round(r['t_mid'], 3), round(r['shift'], 2), round(r['err'], 2), r['n'], ok])
print('saved')
