"""rules.py: which signals of fine.py look like a planet (written before any real signal was seen, 31 Dec 2026).  import rules; rules.read(C, TAG); rules.why(d)"""
import pandas as pd, numpy as np, glob, os
F = './'; THR = np.array([.5, 1., 1.5]) / .24517
def read(C, tag):
    f = sorted(x for x in glob.glob(F + f'c{C}_{tag}.csv') + glob.glob(F + f'c{C}_{tag}_[0-9]*.csv')); L = [pd.read_csv(x) for x in f if os.path.getsize(x) > 5]; d = pd.concat(L) if L else pd.DataFrame()
    if len(d): d['Cs'] = d.S * np.minimum(1, 2.6 / d.med); d['why'] = why(d)
    return d
def there(C, tag): return os.path.exists(F + f'c{C}_{tag}.csv') or all(os.path.exists(F + f'c{C}_{tag}_{k}.csv') for k in (0, 1))      # an empty file is a finished pass without a place left
def why(d):
    """'' = passes everything; else the first rule that fails"""
    S2 = d.S ** 2; w = pd.Series('', index=d.index); both = d.SA.notna() & d.SB.notna()
    for name, bad in (('weak', d.S < 7), ('thruster', np.min(np.abs((1 / d.P.values)[:, None] - THR), 1) < .02), ('wave', (d.dsin < np.maximum(9, .1 * S2)) | (d.dcon < np.maximum(9, .1 * S2))), ('other bumps', d.rb > np.maximum(4, .25 * d.S)), ('other dips', d.rd > np.maximum(4, .25 * d.S)), ('odd-even', d.oe.abs() > 3.5),
                      ('unequal', d['mul'] < -4), ('not lasting', ((d.part < -4) & (d.pmin < .75)) | (d.pmin < .3)), ('few dips', d.trim < .5), ('one light only', both & (d[['SA', 'SB']].min(axis=1) < .5 * d.S)), ('too long', d.dl > 1.6), ('large', d.Rp > 4)):
        w[(w == '') & np.asarray(bad)] = name
    return w
