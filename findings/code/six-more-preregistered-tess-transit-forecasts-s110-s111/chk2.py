import sys, os, csv
import numpy as np
W = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score4.py'), encoding='utf8').read().split('results = {}')[0]
sys.argv = ['x', W + '/pflc2', W + '/pf2', W + '/pfout2']; exec(src)
t, f, e = cutout(W + '/pflc2/tic50099421_s110_cut.zip', 1.5)
tcs = [4354.4482, 4365.5231]
rows, d, de, k = sector_depth(t, f, tcs, 2.6 / 24)
nul = null(t, f, tcs, 2.6 / 24, 5.537492)
print('without the bad window:', round(d, 1), round(de, 1), 'null rsd', round(rsd(nul), 1), 'snr', round(d / rsd(nul), 2), 'expected snr', round(889 / rsd(nul), 2))
for r in (1.0, 2.0, 2.5):
    t, f, e = cutout(W + '/pflc2/tic50099421_s110_cut.zip', r)
    rows, d, de, k = sector_depth(t, f, tcs, 2.6 / 24); nul = null(t, f, tcs, 2.6 / 24, 5.537492)
    print('r', r, round(d, 1), 'snr', round(d / rsd(nul), 2))
