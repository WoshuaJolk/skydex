import sys, json, os, csv
import numpy as np
W = sys.argv[1]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score4.py'), encoding='utf8').read().split('results = {}')[0]
sys.argv = ['x', W + '/pflc', W + '/pf', W + '/pfout']
exec(src)
ex = {}
pre = json.load(open(W + '/pf/24304534/prereg_S111.json'))
P = pre['ephemeris']['period_d']; T0 = pre['ephemeris']['t0_bjd'] - 2457000; T14 = pre['ephemeris']['duration_h'] / 24
for r_ap in (1.5, 2.5, 3.5):
    for sec in (110, 111):
        t, f, e = cutout(f'{W}/pflc/tic143901397_s{sec}_cut.zip', r_ap)
        n0, n1 = int(np.ceil((t.min() - T0) / P)), int(np.floor((t.max() - T0) / P))
        tcs = [T0 + n * P for n in range(n0, n1 + 1)]
        rows, d, de, k = sector_depth(t, f, tcs, T14)
        nul = null(t, f, tcs, T14, P)
        ps = peak_shift(t, f, tcs, T14)
        ex[f'TIC 143901397 S{sec} r<={r_ap}'] = dict(n=k, depth=round(d, 1), err=round(de, 1), null_rsd=round(rsd(nul), 1), snr_null=round(d / rsd(nul), 2), peak_shift_min=[round(v, 1) if v is not None else None for v in ps])
for rec, tic in (('24182428', 152439533), ('24182150', 97797589)):
    row = [r for r in csv.DictReader(open(f'{W}/pf/{rec}/ephemerides.csv')) if int(r['tic']) == tic][0]
    P, T0, T14 = float(row['period_d']), float(row['t0_bjd_tdb']) - 2457000, float(row['t14_h']) / 24
    for r_ap in (1.0, 1.5, 2.0, 2.5):
        t, f, e = cutout(f'{W}/pflc/tic{tic}_s110_cut.zip', r_ap)
        n0, n1 = int(np.ceil((t.min() - T0) / P)), int(np.floor((t.max() - T0) / P))
        tcs = [T0 + n * P for n in range(n0, n1 + 1)]
        rows, d, de, k = sector_depth(t, f, tcs, T14)
        nul = null(t, f, tcs, T14, P)
        ex[f'TIC {tic} S110 r<={r_ap}'] = dict(n=k, depth=round(d, 1), err=round(de, 1), null_rsd=round(rsd(nul), 1), snr_null=round(d / rsd(nul), 2), expected=row['depth_ppm'])
json.dump(ex, open(W + '/pfout/extra.json', 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
for k, v in ex.items(): print(k, v)
