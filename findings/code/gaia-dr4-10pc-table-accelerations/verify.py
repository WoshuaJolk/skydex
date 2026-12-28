"""Recomputes the numbers in the entry from the five CSV files.   uv run --with numpy,pandas python verify.py"""
import numpy as np, pandas as pd
A = 4.740470446 * 180 / np.pi * 3600e3                       # km/s per (mas/yr / mas), times mas per radian
d = pd.read_csv('stars.csv'); tan = np.tan(np.radians(d.dec)); R = 180 / np.pi * 3600e3
pm = np.hypot(d.pmra, d.pmdec); ux, uy = d.pmra / pm, d.pmdec / pm
per_kms = 2 * pm * d.parallax / A                            # an ignored speed of +1 km/s leaves -per_kms along the motion (mas/yr2)
sx, sy, c = d.accel_ra_error, d.accel_dec_error, d.accel_corr * d.accel_ra_error * d.accel_dec_error
d['along'] = d.accel_ra * ux + d.accel_dec * uy; d['across'] = d.accel_dec * ux - d.accel_ra * uy
d['e_along'] = np.sqrt((sx * ux) ** 2 + (sy * uy) ** 2 + 2 * c * ux * uy); d['e_across'] = np.sqrt((sx * uy) ** 2 + (sy * ux) ** 2 - 2 * c * ux * uy)
d['e_along0'] = np.hypot(sx * ux, sy * uy); d['e_across0'] = np.hypot(sx * uy, sy * ux)     # without the RA-Dec correlation
d['s_along'], d['s_across'] = d.along / d.e_along, d.across / d.e_across
d['speed'], d['e_speed'] = -d.along / per_kms, d.e_along / per_kms
w, L = d[d.name != 'L 788-34'], d[d.name == 'L 788-34'].iloc[0]

def persp(q, v):                                             # size of the table's perspective term for speed v
    k = -2 * q.parallax * v / A; t = np.tan(np.radians(q.dec)) / R
    return np.hypot(q.pmra * q.pmdec * t + k * q.pmra, -q.pmra ** 2 * t + k * q.pmdec)

if __name__ == '__main__':
    print(d[['name', 's_along', 's_across', 'speed', 'e_speed', 'rv_astrom', 'rv_astrom_error', 'accel_tan_snr', 'zenodo_accel_tan_snr']].round(2).to_string(index=False))
    print('\n1. archive copy: listed perspective term minus the formula for zero speed, 13 white dwarfs, largest difference %.6f mas/yr2' % abs(persp(w, 0) - np.hypot(w.persp_accel_ra, w.persp_accel_dec)).max())
    print('2. %d white dwarfs: chi-square along %.0f, across %.1f; without the RA-Dec correlation %.0f and %.1f' % (len(w), (w.s_along ** 2).sum(), (w.s_across ** 2).sum(), ((w.along / w.e_along0) ** 2).sum(), ((w.across / w.e_across0) ** 2).sum()))
    n9 = w[w.zenodo_rv_spect.isna()]; print('   the %d without a velocity in the Zenodo copy either: chi-square along %.0f, across %.1f' % (len(n9), (n9.s_along ** 2).sum(), (n9.s_across ** 2).sum()))
    b = w[w.accel_tan_snr > 4]; print('   listed S/N above 4: ' + ', '.join(f'{n} {s:.1f} (Zenodo copy {z:.1f})' for n, s, z in zip(b['name'], b.accel_tan_snr, b.zenodo_accel_tan_snr)) + '; largest across, any star: %.1f sigma' % w.s_across.abs().max())
    q = (w.speed - w.rv_astrom) / w.e_speed; print('   speed from the acceleration minus rv_astrom, in errors: rms %.1f, largest %.1f (same data, so only a consistency check)' % ((q ** 2).mean() ** .5, q.abs().max()))
    s = w[w.line_velocity.notna()]; pk = per_kms[s.index]; e = np.hypot(s.e_along, pk * s.line_velocity_error)
    print('3. four stars with a published line velocity; the Zenodo copy lists the same numbers: %s' % (s.zenodo_rv_spect == s.line_velocity).all())
    print('   Zenodo copy: listed perspective term minus the formula with that velocity as it is (redshift not taken off), largest difference %.5f; with the redshift taken off %.5f' % (abs(s.zenodo_persp_accel_tan - persp(s, s.line_velocity)).max(), abs(s.zenodo_persp_accel_tan - persp(s, s.line_velocity - s.grav_shift)).max()))
    for lab, v in (('no velocity', 0 * s.line_velocity), ('line velocity', s.line_velocity), ('line velocity minus redshift', s.line_velocity - s.grav_shift)):
        left = s.along + pk * v; a, b_ = left / s.e_along, left / e
        print(f'   along the motion after removing the term for {lab}: chi-square {(a ** 2).sum():.1f} with the table errors only, {(b_ ** 2).sum():.1f} with the velocity errors added; table errors only: ' + ', '.join(f'{n} {x:+.1f}' for n, x in zip(s['name'], a)))
    o = s['name'] != 'Wolf 489'; left = s.along + pk * (s.line_velocity - s.grav_shift); print('   without Wolf 489: chi-square %.0f falls to %.1f (table errors only)' % ((s.s_along[o] ** 2).sum(), ((left / s.e_along)[o] ** 2).sum()))
    q = w[w.name == 'Wolf 489'].iloc[0]; print('   Wolf 489, left along the motion for other line velocities, redshift taken off: ' + ', '.join('%.0f km/s %+.1f' % (v, (q.along + 2 * np.hypot(q.pmra, q.pmdec) * q.parallax / A * (v - q.grav_shift)) / q.e_along) for v in (156, 165, 176.2, 183.4, 204.3, 236)))
    print('   spectrum minus redshift against the speed the acceleration implies: ' + ', '.join('%s %+.0f and %+.0f +- %.0f' % (n, v - g, x, y) for n, v, g, x, y in zip(s['name'], s.line_velocity, s.grav_shift, s.speed, s.e_speed)))
    t = 2 * np.hypot(L.pmra, L.pmdec) * L.parallax / A
    print('4. L 788-34, archive copy: acceleration %.3f (S/N %.1f), along %+.3f, across %+.3f +- %.3f; effect of %.1f km/s: %.3f mas/yr2; rv_astrom %+.0f +- %.0f; Gaia spectrometer %.1f +- %.1f' % (L.accel_tan, L.accel_tan_snr, L.along, L.across, L.e_across, L.rv_spect, t * abs(L.rv_spect), L.rv_astrom, L.rv_astrom_error, L.gaia_rvs, L.gaia_rvs_error))
    print('   Zenodo copy: velocity %.3f, acceleration %.3f (S/N %.1f); archive velocity divided by: Zenodo %.0f, Gaia spectrometer %.0f, Reiners 2018 %.0f, Lafarga 2020 %.0f; speed the listed acceleration implies %+.0f +- %.0f' % (L.zenodo_rv_spect, L.zenodo_accel_tan, L.zenodo_accel_tan_snr, *(L.rv_spect / np.array([L.zenodo_rv_spect, L.gaia_rvs, -1.789, -2.564])), L.rv_spect + L.speed, L.e_speed))
    c = pd.read_csv('control_stars.csv'); g = c[c.across_sigma.abs() < 3]; z = (g.rv_astrom - g.rv_spect) / g.rv_astrom_error; o = z.abs() > 3
    print('5. control: %d single stars (%d more cut, acceleration across the motion above 3 sigma); robust width %.2f; off by more than 3 sigma: %d (%s)' % (len(g), len(c) - len(g), 1.4826 * (z - z.median()).abs().median(), o.sum(), ', '.join(g.common_name[o])))
    v = pd.read_csv('velocities.csv'); f = v[(v.rv_spect - v.gaia_rvs).abs() > 100]
    print('6. archive copy: %d stars with a listed velocity and a valid one from Gaia\'s spectrometer; more than 100 km/s apart: %s' % (len(v), '; '.join(f'{n} {x:.1f} against {y:.1f} +- {e:.1f}, acceleration S/N {q:.1f}' for n, x, y, e, q in zip(f.common_name, f.rv_spect, f.gaia_rvs, f.gaia_rvs_error, f.accel_tan_snr))))
    h = pd.read_csv('epoch_speeds.csv').set_index('name')
    print('7. Hipparcos and earlier Gaia data (Lindegren & Dravins 2021), the speed the listed acceleration implies, and our fit to DR4 positions alone (epoch_speeds.csv):')
    for n, m, v, u in (('LAWD 37', 'LAWD 37', 28.05, 4.91), ('van Maanen 2', "van Maanen's Star", -11.74, 7.11)):
        q = w[w.name == m].iloc[0]; r = h.loc[n]; print('   %s %+.0f +- %.0f, %+.0f +- %.0f, %+.0f +- %.0f; acceleration along the motion %.1f sigma in the table, %.1f from DR4 alone' % (n, v, u, q.speed, q.e_speed, r.speed, r.speed_error, q.s_along, r.accel_along / r.accel_along_error))
    o = pd.read_csv('other_no_velocity.csv'); g = o[o.multiplicity == 1]; pm2 = np.hypot(g.pmra, g.pmdec); u, v = g.pmra / pm2, g.pmdec / pm2; c = g.accel_corr * g.accel_ra_error * g.accel_dec_error
    al, ac = g.accel_ra * u + g.accel_dec * v, g.accel_dec * u - g.accel_ra * v; ea, ec = np.sqrt((g.accel_ra_error * u) ** 2 + (g.accel_dec_error * v) ** 2 + 2 * c * u * v), np.sqrt((g.accel_ra_error * v) ** 2 + (g.accel_dec_error * u) ** 2 - 2 * c * u * v); k = 2 * pm2 * g.parallax / A
    print('8. other stars without a velocity in the archive copy: %d, of them %d single; single and S/N above 4: ' % (len(o), len(g)) + '; '.join('%s (S/N %.1f, across %.1f sigma), would need %+.0f +- %.0f km/s, Gaia spectrometer %+.1f +- %.1f' % x for x in zip(g['name'], g.accel_tan_snr, (ac / ec).abs(), -al / k, ea / k, g.gaia_rvs, g.gaia_rvs_error) if x[1] > 4))
    b = w[w.accel_tan_snr > 4]; print('9. if the errors are 30% too small, S/N: ' + ', '.join(f'{n} {x / 1.3:.1f}' for n, x in zip(b['name'], b.accel_tan_snr)))
