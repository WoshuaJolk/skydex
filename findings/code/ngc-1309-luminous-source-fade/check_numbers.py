"""Works out the numbers on the page from the tables in this folder: python check_numbers.py (needs numpy and pandas)"""
import json, os
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
H = pd.read_csv(f'{HERE}/hubble_visits.csv'); G = pd.read_csv(f'{HERE}/ground.csv'); N = pd.read_csv(f'{HERE}/neighbours.csv'); B = pd.read_csv(f'{HERE}/leftover_2025.csv')
Y10 = pd.read_csv(f'{HERE}/hubble_2010.csv'); S10 = pd.read_csv(f'{HERE}/stars_2010.csv')
mag = lambda f: 23.9 - 2.5 * np.log10(f)                      # AB magnitude of a flux in microjansky
EPOCHS = {'2005': (2005, 2006), '2016': (2016, 2016.5), 'Feb 2019': (2019, 2019.5), 'Oct 2025': (2025, 2026)}
VEGA = {'F435W': -.102, 'F555W': -.005, 'F814W': .425}        # AB minus Vega, ACS/WFC


def epoch(filt, name, m):
    a, b = EPOCHS[name]; q = H[(H['filter'] == filt) & H.year.between(a, b)][f'flux{m}_microJy'].dropna(); return q.mean()


def ground(band, date, ref, m):
    q = G[(G.band == band) & (G.date == date) & (G.compared_with == ref) & (G.measurement == m)].iloc[0]; return q.change_microJy, q.error_microJy


DECAM_R = [2014.82, 2014.84, 2015.85, 2016.03, 2016.86, 2016.93, 2018.10, 2018.85]   # dates of the r images of 2014-18


def level_r(m, dates=DECAM_R):
    """Light of the star in r (6400 angstrom) on given dates: Hubble F555W and F814W, straight lines in time and wavelength"""
    out = []
    for f in ('F555W', 'F814W'):
        q = H[(H['filter'] == f)].dropna(subset=[f'flux{m}_microJy']); q = q.groupby(q.year.round(1))[f'flux{m}_microJy'].mean(); out.append(np.interp(dates, q.index, q.values))
    return float(np.mean(.61 * out[0] + .39 * out[1]))


def level_z(m):
    """The same near 9200 angstrom, taken equal to F814W (true within about 5 per cent for a star of this colour)"""
    q = H[H['filter'] == 'F814W'].dropna(subset=[f'flux{m}_microJy']); q = q.groupby(q.year.round(1))[f'flux{m}_microJy'].mean(); return float(np.mean(np.interp(DECAM_R, q.index, q.values)))


def later(band, m):
    """Light in i or z between December 2022 and October 2023: Hubble level of 2014-18 (F814W) plus the change seen from the ground"""
    if m == 1: d, e = ground(band, '2014-18', '2022-12 to 2023-10', 1); d = -d
    else: d, e = ground(band, {2: {'i': '2023-02 to 2023-10', 'z': '2022-12 to 2023-10'}[band], 3: '2023-08 to 2023-10'}[m], '2014-18', m)
    return level_z(m) + d, e


def aug2021(m):
    """Total r light on 5 August 2021: change against 2014-18 plus the Hubble level of 2014-18"""
    if m == 1:
        a, b = ground('r', '2021-08-05', '2022-12 to 2023-10', 1), ground('r', '2014-18', '2022-12 to 2023-10', 1); d, e = a[0] - b[0], np.hypot(a[1], b[1])
    else: d, e = ground('r', '2021-08-05', '2014-18', m)
    return level_r(m) + d, e



GD = pd.read_csv(f'{HERE}/ground_direct.csv'); GC = json.load(open(f'{HERE}/ground_controls.json')); mad = lambda v: 1.48 * np.nanmedian(np.abs(v - np.nanmedian(v)))
SPANS = {'2005': ('2005', '2006'), '2014-18': ('2014', '2019'), '2021-08-05': ('2021', '2022'), '2022-08-29': ('2022-08', '2022-09'), '2022-12-16': ('2022-12', '2023'), '2023': ('2023', '2024'), '2023-08': ('2023-08', '2023-09'), '2023-10': ('2023-10', '2023-11'), 'after 2022-08': ('2022-08', '2024'), 'after 2022-12': ('2022-12', '2024')}


def direct(band, span):
    """Measurement 4: mean light of the source on the images of one time span, and the same mean at 300 other stars and 300 empty places; the error is the larger scatter of the two"""
    a, b = SPANS[span]; q = GD[(GD.band == band) & (GD.date >= a) & (GD.date < b)]
    if not len(q): return None
    w = 1 / (q.scatter_at_300_stars + q.scatter_at_300_empty_places).values ** 2; w /= w.sum(); f = lambda k: w @ np.array([[np.nan if v is None else v for v in GC[n][k]] for n in q.archive_file])
    s, e = f('stars'), f('empty'); return float(w @ q.light_microJy.values), max(mad(s), mad(e)), s, e, len(q)


if __name__ == '__main__':
    print('HUBBLE, total AB magnitudes, measurements 1, 2, 3')
    for f in ('F435W', 'F555W', 'F814W'):
        for e in EPOCHS: print(f'  {f} {e:9s}', *[f'{mag(epoch(f, e, m)):.2f}' for m in (1, 2, 3)])
    print('change in magnitudes (positive = fainter later)')
    for f in ('F435W', 'F555W', 'F814W'):
        for a, b in (('2005', 'Feb 2019'), ('Feb 2019', 'Oct 2025'), ('2005', 'Oct 2025')): print(f'  {f} {a} to {b}:', *[f'{mag(epoch(f, b, m)) - mag(epoch(f, a, m)):+.2f}' for m in (1, 2, 3)])
    print('colour F555W-F814W, Vega')
    for e in EPOCHS: print(f'  {e}:', *[f"{mag(epoch('F555W', e, m)) - mag(epoch('F814W', e, m)) + VEGA['F814W'] - VEGA['F555W']:.2f}" for m in (1, 2, 3)])
    print('brightening from 8 to 12 February 2019, magnitudes')
    for f in ('F435W', 'F555W', 'F814W'):
        q = H[(H['filter'] == f) & H.visit.isin(['15205_01', '15205_04'])].sort_values('visit'); print(f'  {f}:', *[f"{mag(q[f'flux{m}_microJy'].iloc[0]) - mag(q[f'flux{m}_microJy'].iloc[1]):.2f}" for m in (1, 2, 3)])
    print('absolute magnitude in F555W (Vega), February 2019, distance modulus 32.54, dust of the Milky Way 0.12 mag:', *[f"{mag(epoch('F555W', 'Feb 2019', m)) + .005 - 32.54 - .12:.2f}" for m in (1, 2, 3)])

    print('\nOCTOBER 2025, light against blank places (measurement 3)')
    for r in B.itertuples():
        f, part = r[3], r[7]; lim = mag((f + 1.64 * r[5]) / part); print(f'  {r[1]}: AB {mag(f / part):.2f}, {f / r[5]:.1f} sigma, 95% limit {lim:.2f}; fainter than February 2019 by at least {lim - mag(epoch(r[1], "Feb 2019", 3)):.2f} mag')
    print('  if the source of 2025 had been there in 2005, the rest of the light of 2005 would have (Vega) F435W-F555W and F555W-F814W =')
    for m in (1, 2, 3):
        d = {f: mag(epoch(f, '2005', m) - epoch(f, 'Oct 2025', m)) - VEGA[f] for f in VEGA}; print(f"    measurement {m}: {d['F435W'] - d['F555W']:.2f} and {d['F555W'] - d['F814W']:.2f}")

    f = B[B['filter'] == 'F555W'].iloc[0]; print(f"  colour F555W-F814W (Vega) with the limit in F555W: redder than {mag((f.iloc[2] + 1.64 * f.iloc[4]) / f.iloc[6]) - mag(epoch('F814W', 'Oct 2025', 3)) + VEGA['F814W'] - VEGA['F555W']:.2f}")
    print('  absolute magnitude in F814W (Vega), dust of the Milky Way 0.07 mag:', *[f"{mag(epoch('F814W', 'Oct 2025', m)) - VEGA['F814W'] - 32.54 - .07:.2f}" for m in (1, 2, 3)])
    print('  the same subtraction for 2005 if the red source was fainter then by 0.5 and by 1 mag:')
    for m in (1, 2, 3):
        for dm in (.5, 1): d = {f: mag(epoch(f, '2005', m) - 10 ** (-.4 * dm) * epoch(f, 'Oct 2025', m)) - VEGA[f] for f in VEGA}; print(f"    measurement {m}, {dm} mag: {d['F435W'] - d['F555W']:.2f} and {d['F555W'] - d['F814W']:.2f}")

    print('\nJULY 2010')
    v10, i10 = [Y10[Y10['filter'] == f].iloc[0] for f in ('F555W', 'F814W')]; print(f"  F555W {mag(v10.flux_microJy):.2f} +- {1.0857 * v10.error_microJy / v10.flux_microJy:.2f}, F814W {mag(i10.flux_microJy):.2f} +- {1.0857 * i10.error_microJy / i10.flux_microJy:.2f} AB; colour (Vega) {mag(v10.flux_microJy) - mag(i10.flux_microJy) + VEGA['F814W'] - VEGA['F555W']:.2f}")
    h = Y10[Y10['filter'] == 'F160W'].flux_microJy; print(f'  F160W {h.min():.2f} to {h.max():.2f} microJy')
    c, e = S10.iloc[1:].dropna(), S10[['east_arcsec', 'north_arcsec']].values; f8, f5 = (c.F814W_2005_microJy + c.F814W_2019_microJy) / 2, (c.F555W_2005_microJy + c.F555W_2019_microJy) / 2
    alone = np.array([np.sort(np.where(S10.F160W_2010_microJy > .3 * S10.F160W_2010_microJy[k], np.hypot(*(e - e[k]).T), 9))[1] > .22 if S10.F160W_2010_microJy[k] > 0 else False for k in c.index])
    ok = alone & (f8 > .35) & (np.abs(2.5 * np.log10(c.F814W_2005_microJy / c.F814W_2019_microJy)) < .25) & (c.east_arcsec.abs() < 11.3) & (c.north_arcsec.abs() < 11.3); vi = mag(f5.clip(lower=1e-3)) - mag(f8) + VEGA['F814W'] - VEGA['F555W']; r = c.F160W_2010_microJy / f8
    red, yel = r[ok & (vi > 2)], r[ok & vi.between(.45, .8)]; i25, i10b = epoch('F814W', 'Oct 2025', 2), i10.flux_microJy * epoch('F814W', '2005', 2) / epoch('F814W', '2005', 1)
    print(f'  light at 1.6 micron over light in F814W: {len(red)} neighbours redder than 2.0: middle {red.median():.2f}, range {red.min():.2f} to {red.max():.2f}; {len(yel)} yellow neighbours (0.45 to 0.8): middle {yel.median():.2f}, range {yel.min():.2f} to {yel.max():.2f}; the source {h.min() / i10b:.2f} to {h.max() / i10b:.2f}')
    print(f'  a red star as bright in F814W as the point of 2025 ({i25:.2f} microJy) would alone give {i25 * red.median():.2f} microJy ({i25 * red.min():.2f} to {i25 * red.max():.2f}); the yellow light of 2010 ({i10b:.2f} minus {i25:.2f} in F814W) adds {(i10b - i25) * yel.median():.2f} ({(i10b - i25) * yel.min():.2f} to {(i10b - i25) * yel.max():.2f})')

    print('\nNEIGHBOURS')
    d = {f: mag(N[f'{f}_2025_microJy']) - mag(N[f'{f}_2019_microJy']) for f in ('F555W', 'F814W')}; s = {f: mag(epoch(f, 'Oct 2025', 2)) - mag(epoch(f, 'Feb 2019', 2)) for f in d}
    print(f"  {len(N)} stars within {np.hypot(N.x_arcsec, N.y_arcsec).max():.0f} arcsec; largest change 2019 to 2025: F555W {d['F555W'].abs().max():.2f}, F814W {d['F814W'].abs().max():.2f} mag; median {d['F555W'].median():.3f}, {d['F814W'].median():.3f}")
    print(f"  faded by half as much as the star in both filters: {((d['F555W'] > s['F555W'] / 2) & (d['F814W'] > s['F814W'] / 2)).sum()}")

    q = N[N.F555W_2019_microJy.between(1.2, 4)]; print(f"  of similar brightness in F555W (1.2 to 4 microJy): {len(q)}, largest change {np.abs(mag(q.F555W_2025_microJy) - mag(q.F555W_2019_microJy)).max():.2f} mag")

    print('\nGROUND, r on 5 August 2021')
    for m in (1, 2, 3):
        f, e = aug2021(m); r19 = .61 * epoch('F555W', 'Feb 2019', m) + .39 * epoch('F814W', 'Feb 2019', m); print(f'  measurement {m}: level of 2014-18 {level_r(m):.2f}, August 2021 {f:.2f} +- {e:.2f} microJy = AB {mag(f):.2f}, {f / r19:.2f} times February 2019')
    a, e = ground('r', '2021-08-05', '2005-12-01 (CFHT)', 2); print(f'  measurement 2 against CFHT 2005: AB {mag(a + level_r(2, [2005.9])):.2f}')
    print('r on 16 December 2022, light left')
    for m in (1, 2, 3):
        if m == 1: a, b = ground('r', '2022-12-16', '2022-12 to 2023-10', 1), ground('r', '2014-18', '2022-12 to 2023-10', 1); d_, e = a[0] - b[0], np.hypot(a[1], b[1])
        else: d_, e = ground('r', '2022-12-16', '2014-18', m)
        f = level_r(m) + d_; t = aug2021(m)[0]; print(f'  measurement {m}: {f:.2f} +- {e:.2f} microJy, {100 * f / t:.0f} per cent of August 2021 (2 sigma: under {100 * (f + 2 * e) / t:.0f})')
    print('z, light left; expected in August 2021 if the colour had not changed')
    for m in (1, 2, 3):
        up = level_z(m) * aug2021(m)[0] / level_r(m)
        for day in ('2022-08-29', '2022-12-16'):
            if m == 1: a, b = ground('z', day, '2022-12 to 2023-10', 1), ground('z', '2014-18', '2022-12 to 2023-10', 1); d_, e = a[0] - b[0], np.hypot(a[1], b[1])
            else: d_, e = ground('z', day, '2014-18', m)
            f = level_z(m) + d_; print(f'  measurement {m}, {day}: {f:.2f} +- {e:.2f} of {up:.2f} microJy = {100 * f / up:.0f} per cent (2 sigma: under {100 * (f + 2 * e) / up:.0f}); level of 2014-18 {level_z(m):.2f}')
    print('i and z from the ground after the drop in r, against F814W of October 2025')
    for b in 'iz':
        for m in (1, 2, 3): f, e = later(b, m); print(f"  {b}, measurement {m}: {f:.2f} +- {e:.2f} microJy; 2014-18 {level_z(m):.2f}; October 2025 {epoch('F814W', 'Oct 2025', m):.2f}")

    print('\nMEASUREMENT 4: ground-based images minus the Hubble image of October 2025, light of the source in microJy')
    for b in 'riz':
        for k in SPANS:
            v = direct(b, k)
            if v: print(f'  {b} {k:13s} {v[4]:2d} images {v[0]:5.2f} +- {v[1]:.2f} (AB {mag(max(v[0], 1e-3)):.2f}); empty places as bright: {100 * np.mean(v[3] >= v[0]):.1f} per cent')
    a, b = direct('r', '2021-08-05'), direct('r', '2022-12-16'); d_ = a[0] - b[0]; e = max(mad(a[2] - b[2]), mad(a[3] - b[3])); print(f'  r lost from August 2021 to December 2022: {d_:.2f} +- {e:.2f} microJy = {100 * d_ / a[0]:.0f} per cent (2 sigma: at least {100 * (d_ - 2 * e) / a[0]:.0f})')
    r19 = .61 * epoch('F555W', 'Feb 2019', 1) + .39 * epoch('F814W', 'Feb 2019', 1); print(f'  r of August 2021 over February 2019: {a[0] / r19:.2f}; Hubble level of 2014-18 in r, measurements 1, 2, 3:', *[f'{level_r(m):.2f}' for m in (1, 2, 3)], '; of December 2005:', *[f'{level_r(m, [2005.9]):.2f}' for m in (1, 2, 3)])
    for b in 'iz':
        a, c = direct(b, 'after 2022-08'), direct(b, '2014-18'); print(f'  {b} after August 2022 minus 2014-18: {a[0] - c[0]:+.2f} +- {max(mad(a[2] - c[2]), mad(a[3] - c[3])):.2f}')
    q = GD[GD.band.isin(['g', 'M464', 'M490', 'M517'])]; [print(f'  {r.band} {r.date[:10]}: {r.light_microJy:.2f} +- {r.scatter_at_300_stars:.2f}') for r in q.itertuples()]
