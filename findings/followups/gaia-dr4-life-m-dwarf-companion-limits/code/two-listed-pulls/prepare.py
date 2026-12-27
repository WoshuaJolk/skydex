"""prepare.py DIR : makes visits.csv from Gaia DR4 EPOCH_ASTROMETRY files (DIR/<source_id>.csv, one per star).
Files: https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_ASTROMETRY&RELEASE=Gaia+DR4&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=csv&ID=Gaia+DR4+<source_id>
visits.csv: one row per visit (field-of-view transit), the weighted mean over the CCDs that Gaia's own solution used, without the sky-mapper CCD.
readings.csv: the single CCD readings of DENIS J1048-3956 behind those means."""
import csv, os, sys
import numpy as np
csv.field_size_limit(10**9)
YEAR_NS = 365.25 * 86400e9
STARS = [r for r in csv.DictReader(open('stars.csv'))]

def numbers(text):
    out = []
    for x in text.strip().strip('()').split(','):
        x = x.strip().lower()
        out.append({'true': 1., 'false': 0.}.get(x, np.nan) if x in ('true', 'false', '', 'nan', 'null') else float(x))
    return np.array(out)

out = csv.writer(open('visits.csv', 'w'), lineterminator='\n')
out.writerow('star,year,telescope,sin_scan,cos_scan,parallax_factor,colour_factor,position_mas,error_mas,ccds,double_peak'.split(','))
ccd = csv.writer(open('readings.csv', 'w'), lineterminator='\n')
ccd.writerow('visit,year,sin_scan,cos_scan,parallax_factor,colour_factor,position_mas,error_mas'.split(','))
for star in STARS:
    rows, single = [], []
    for r in csv.DictReader(open(os.path.join(sys.argv[1], star['source_id'] + '.csv'))):
        w, e, t, a, c, u = (numbers(r[k]) for k in ('centroid_pos_al', 'centroid_pos_error_al', 'obs_time_tcb', 'scan_pos_angle', 'colour_factor_al', 'used_by_agis_al'))
        if not r['parallax_factor_al'] or not (len(w) == len(e) == len(t) == len(a) == len(u)) or len(w) < 2:
            continue
        ok = np.isfinite(w) & np.isfinite(e) & np.isfinite(t) & np.isfinite(a) & (e > 0) & (u == 1)
        ok[0] = False                                   # CCD 0 is the sky mapper
        if not ok.any():
            continue
        g = e[ok] ** -2.
        mean = lambda x: float((g * x[ok]).sum() / g.sum())
        year = 2010. + (mean(t) + float(r['obs_time_bary_corr'] or 0)) / YEAR_NS
        cf = mean(c) if len(c) == len(w) and np.isfinite(c[ok]).all() else 0.
        for j in np.flatnonzero(ok):
            single.append((year, 2010. + (t[j] + float(r['obs_time_bary_corr'] or 0)) / YEAR_NS, np.sin(np.radians(a[j])), np.cos(np.radians(a[j])), float(r['parallax_factor_al']), c[j], w[j], e[j]))
        rows.append((year, 1 + ((int(r['transit_id']) >> 15) & 3), mean(np.sin(np.radians(a))), mean(np.cos(np.radians(a))),
                     float(r['parallax_factor_al']), cf, mean(w), g.sum() ** -.5, int(ok.sum()), int(r['multipeak'].lower() == 'true')))
    for q in sorted(rows):
        out.writerow([star['name'], '%.6f' % q[0], q[1], '%.7f' % q[2], '%.7f' % q[3], '%.7f' % q[4], '%.4f' % q[5], '%.4f' % q[6], '%.4f' % q[7], q[8], q[9]])
    if star['name'] == 'DENIS J1048-3956':
        order = {y: k for k, y in enumerate(sorted({q[0] for q in single}))}
        for q in sorted(single):
            ccd.writerow([order[q[0]], '%.8f' % q[1], '%.7f' % q[2], '%.7f' % q[3], '%.7f' % q[4], '%.4f' % q[5], '%.4f' % q[6], '%.4f' % q[7]])
    print(star['name'], len(rows), 'visits')
