"""GstLAL's network SNR against the root-sum-square of its detectors, in the candidate tables and in the injection file.
usage: gstlal_snr_check.py <O4a table> <O4b table> <O4c table> <injections.parquet>"""
import sys
import numpy as np, pandas as pd
from combine import RUNS, PIPES, read_table
I = pd.read_parquet(sys.argv[4])
for r, path in zip(RUNS, sys.argv[1:4]):
    c = read_table(path)
    for p in PIPES:
        for label, d, col in (('table', c, p + '_'), ('injections', I[I.run == r], p + '_snr')):
            q = np.sqrt(sum(d[col + x].astype(float).fillna(0)**2 for x in 'HLV')); k = (d[p + '_snr'].astype(float) / q).replace(np.inf, np.nan).dropna()
            print(f'{r} {p:7s} {label:10s} n={len(k):6d}  network / root-sum-square: median {k.median():.4f}, 5th to 95th percentile {k.quantile(.05):.4f} to {k.quantile(.95):.4f}')
