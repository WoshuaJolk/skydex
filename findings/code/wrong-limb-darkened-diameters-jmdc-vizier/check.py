"""Recompute every number in the text from rows.csv and totals.csv. Offline, standard library only. Writes chart.csv."""
import csv, os, statistics
D = os.path.dirname(os.path.abspath(__file__))
def read(f):
    with open(os.path.join(D, f), encoding='utf-8') as h: return list(csv.DictReader(h))
rows = [{k: (v if k == 'star' else float(v)) for k, v in r.items()} for r in read('rows.csv')]
print('rows', len(rows), ' stars', len({r['star'] for r in rows}))
assert all(abs(r['vizier_ld'] - r['vizier_mu_lambda']) < 0.0005 for r in rows)
assert all(abs(r['vizier_ld'] - r['paper_ratio']) < 0.0005 for r in rows)
assert all(abs(r['current_ld'] - r['paper_ld']) < 0.0025 and abs(r['vizier_ud'] - r['paper_ud']) < 0.0015 for r in rows)
assert all(abs(r['paper_ud'] * r['paper_ratio'] - r['paper_ld']) < 0.004 for r in rows)
print('served LD range', min(r['vizier_ld'] for r in rows), max(r['vizier_ld'] for r in rows))
print('paper LD range', min(r['paper_ld'] for r in rows), max(r['paper_ld'] for r in rows))
ratio = [r['paper_ld'] / r['vizier_ld'] for r in rows]
print('median factor %.2f' % statistics.median(ratio), ' largest %.2f' % max(ratio))
print('more than 10% low', sum(x > 1.10 for x in ratio), ' more than a factor 2', sum(x > 2 for x in ratio))
print('off by more than 3 paper errors', sum(abs(r['paper_ld'] - r['vizier_ld']) > 3 * r['paper_e_ld'] for r in rows))
with open(os.path.join(D, 'chart.csv'), 'w', newline='', encoding='utf-8') as h:
    w = csv.writer(h, lineterminator='\n'); w.writerow(['star', 'x', 'y', 'kind'])
    for r in rows:
        w.writerow([r['star'], '%.3f' % r['paper_ld'], '%.4f' % r['vizier_ld'], 'Served by VizieR II/345'])
        w.writerow([r['star'], '%.3f' % r['paper_ld'], '%.3f' % r['current_ld'], 'Current JMDC file'])
t = read('totals.csv')[0]
print(dict(t))

# Older copies of the JMDC page (older.csv): when did the source itself hold the factor?
served = {r['star'].replace(' ', ''): r for r in rows}
old = read('older.csv')
for day in ('2021-10-17', '2022-06-22', '2025-07-12'):
    print('JMDC on', day, ' rows', len(old), ' holding the factor', sum(abs(float(o['ld_' + day]) - served[o['star']]['vizier_ld']) < 0.0005 for o in old),
          ' holding the diameter', sum(abs(float(o['ld_' + day]) - served[o['star']]['paper_ld']) < 0.0025 for o in old))
# RS Puppis (rs_pup.csv): the column holds the sum of the two uncertainties of the paper's Table 2
p = [{k: float(v) for k, v in r.items()} for r in read('rs_pup.csv')]
fit = [abs(r['paper_stat'] + r['paper_syst'] - r['vizier_ld']) < 0.0005 for r in p]
print('RS Pup rows', len(p), ' equal to the sum of uncertainties', sum(fit), ' the other:', [(r['vizier_ld'], round(r['paper_stat'] + r['paper_syst'], 3)) for r, x in zip(p, fit) if not x])
