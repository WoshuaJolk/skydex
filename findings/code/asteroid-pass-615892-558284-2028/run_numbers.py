# Copyright (c) 2026 Mars Projects LLC.
"""Rebuild every number in the entry from the frozen inputs in in/.

Run from this folder:
    python -B run_numbers.py           # full rebuild (writes the JSON files, results.csv, later_positions.txt)
    python -B run_numbers.py --table   # only rewrite results.csv from the existing numerical.json
No network access. Python 3.11, NumPy, SciPy and PyERFA.
"""
import csv
import hashlib
import os
import sys
from contextlib import redirect_stdout
from datetime import datetime, timedelta
from pathlib import Path

sys.dont_write_bytecode = True
for k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'BLIS_NUM_THREADS',
          'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[k] = '1'

ROWS = (('JPL', 'JPL Horizons centre + SBDB covariance'),
        ('eq1', 'AstDyS (eq1), June 2026'),
        ('MPC', 'New fit to 405 MPC positions'))


def check_inputs():
    """Compare in/ with inputs.sha256 before computing anything."""
    n = 0
    for row in Path('inputs.sha256').read_text(encoding='utf8').splitlines():
        if not row or row.startswith('#'):
            continue
        h, name = row.split('  ', 1)
        if hashlib.sha256(Path(name).read_bytes().replace(b'\r\n', b'\n')).hexdigest() != h:
            raise SystemExit(f'Input changed: {name}')
        n += 1
    print('Input hashes match for', n, 'files.')


def table():
    """Write results.csv from numerical.json (the numbers quoted in the entry)."""
    import json
    d = json.loads(Path('numerical.json').read_text(encoding='utf8'))
    with open('results.csv', 'w', encoding='utf8', newline='\n') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['model', 'description', 'utc_closest', 'sigma_seconds', 'speed_km_s',
                    'nominal_km', 'median_km', 'p16_67_km', 'p83_33_km', 'p05_km', 'p95_km',
                    'fraction_below_100_km', 'clones', 'seed'])
        assert d['percentile_levels'][0] == 5 and d['percentile_levels'][6] == 95
        for key, label in ROWS:
            r = d[key]
            q = r['quantiles']
            t = datetime.fromisoformat(r['utc'].replace('Z', '')) + timedelta(seconds=.5)
            w.writerow([key, label, t.strftime('%Y-%m-%dT%H:%M:%S'), f"{r['sigma_seconds']:.0f}",
                        f"{r['speed']:.3f}", f"{r['miss']:.1f}", f"{q[3]:.1f}", f"{q[2]:.1f}",
                        f"{q[4]:.1f}", f"{q[0]:.1f}", f"{q[6]:.1f}", f"{r['p100']:.4f}",
                        d['clones'], d['seed']])
    print('Wrote results.csv')


def main():
    if '--table' in sys.argv:
        table()
        return
    check_inputs()
    from dynamics import Field, save, np
    from forecast import catalogues, SEED, N
    from photocentres import fit_all
    from diagnostics import diagnostic
    import reserve
    print('Building the force field and propagating both catalogues.', flush=True)
    F = Field(-8200)
    Z = np.random.default_rng(SEED).standard_normal((N, 12))
    results = catalogues(F, Z)
    print('Fitting the MPC directions.', flush=True)
    fit_all(F, Z, results)
    save('numerical.json', results)
    print('Force, epoch and integration tests.', flush=True)
    diagnostic(F, Z, results)
    with open('later_positions.txt', 'w', encoding='utf8', newline='\n') as f:
        with redirect_stdout(f):
            reserve.check()
    table()
    print('Done: numerical.json, fit_checks.json, tests.json, results.csv, later_positions.txt.')


if __name__ == '__main__':
    main()
