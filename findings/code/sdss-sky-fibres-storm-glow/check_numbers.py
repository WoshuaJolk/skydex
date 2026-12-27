"""Recomputes the numbers on the page from the tables in this folder. Needs numpy and pandas; no downloads. usage: python check_numbers.py"""
import os
import numpy as np, pandas as pd
os.chdir(os.path.dirname(os.path.abspath(__file__)))
N, S, F, T, H = (pd.read_csv(f + '.csv') for f in ('nights', 'shifted_dst', 'frozen_test_2000_2020', 'two_spectrographs', 'hydroxyl'))

def above(t, k, d='dst'):
    """storm nights (Dst <= -100 nT) above the 99th percentile of calm nights (Dst > -30 nT) of the same site and period"""
    t = t[np.isfinite(t[k])]; lim = t[t[d] > -30].groupby('period')[k].quantile(.99); s = t[t[d] <= -100]; return s[k] > s.period.map(lim), lim, s.period

def tell(t, k, d='dst'):
    hit, lim, per = above(t, k, d); return f'{hit.sum()} of {len(hit)} | ' + ', '.join(f'{p}: {g.sum()} of {len(g)} (limit {lim[p]:.1f} R)' for p, g in hit.groupby(per))

print('exposures', N.exposures.sum(), '| nights, counted per site', len(N), N.groupby('period').size().to_dict(), '|', N.date.min(), 'to', N.date.max())
st = N[N.dst <= -100]; d = np.sort(st.night.unique()); print('storm nights', len(st), '| dates', len(d), '| storms (dates at most 2 days apart count as one)', 1 + int((np.diff(d) > 2).sum()), '|', st.date.min(), 'to', st.date.max())
print('\nStorm nights above the calm limit'); print('N2+ 3914:', tell(N, 'R3914')); print('N2+ 4278:', tell(N, 'R4278'))
for k in ('R3992', 'R4115', 'R4212', 'R4310'): print('window without N2+ at', k[1:], 'A:', tell(N, k).split(' |')[0])
for k in ('R3914', 'R4278'): print(k[1:], 'line of sight unlit below 5,000 km:', tell(N, k + '_5000km', 'dst_5000km').split(' |')[0])
for k in ('R3914', 'R4278'): print(k[1:], f'median storm night {st[k].median():.1f} R, median calm night {N[N.dst > -30][k].median():.1f} R; brightest', ', '.join(f'{r.date} {r.period[:3]} {getattr(r, k):.0f} R' for r in st.nlargest(3, k).itertuples()))
a = S[(S.shift_days != 0) & (abs(S.shift_days) <= 400)]; y = S[abs(S.shift_days) > 400]
print('\nDst series moved by 10 to 400 days:', len(a), 'shifts; share of "storm nights" above the limit, mean and largest: 3914 %.1f%% and %.0f%%, 4278 %.1f%% and %.0f%%' % tuple(100 * x for x in (a.share_3914.mean(), a.share_3914.max(), a.share_4278.mean(), a.share_4278.max())))
print('moved by 2 to 13 years:', len(y), 'shifts from', y.shift_days.min(), 'to', y.shift_days.max(), 'days; largest share 3914 %.1f%%, 4278 %.1f%%' % (100 * y.share_3914.max(), 100 * y.share_4278.max()), '| unmoved: %.0f%% and %.0f%%' % tuple(100 * S[S.shift_days == 0][['share_3914', 'share_4278']].values[0]))
print('\nTwo spectrographs'); 
for p, g in T.groupby('period'): s = g[g.dst <= -100]; print(' ', p, len(g), 'nights, correlation at 3914 A %.2f;' % g.first_3914.corr(g.second_3914), len(s), 'storm nights, correlation %.2f' % s.first_3914.corr(s.second_3914))
hit = above(N, 'R3914')[0]; m = st.assign(hit=hit).merge(st.assign(hit=hit), on='night', suffixes=('_a', '_l')); m = m[m.period_a.str.startswith('APO') & m.period_l.str.startswith('LCO')]
print('\nStorm nights seen from both sites:', len(m), '| above the limit at both:', int((m.hit_a & m.hit_l).sum()), '| at one or both:', int((m.hit_a | m.hit_l).sum()))
for p, g in N.groupby('period'): print(p, 'slope at 4278 A %.1f R per 100 nT, at 3914 A %.1f' % tuple(np.polyfit(-g.dst / 100, g[k], 1)[0] for k in ('R4278', 'R3914')))
r = N[N.date == '2004-11-08'].iloc[0]; print('8 November 2004, Apache Point, %.1f to %.1f h UT: Dst %d nT, 3914 A %.0f R, 4278 A %.1f R' % (r.ut_first, r.ut_last, r.dst, r.R3914, r.R4278))
print('hydroxyl airglow on calm nights, relative to Apache Point 2000-2009:', dict(zip(H.period, (H.OH_R / H.OH_R[0]).round(2))))
s, c = F[F.kind == 'storm'].N2p4278_R, F[F.kind == 'calm'].N2p4278_R; print('\nEarlier test with rules fixed on 2021-2025, applied to 2000-2020: %d of %d storm nights above the calm limit of %.2f R at 4278 A' % ((s > c.quantile(.99)).sum(), len(s), c.quantile(.99)))
