"""Compare two fixed folds of Gaia DR4 5377345337161802880 in flux space."""
from pathlib import Path
import csv
import numpy as np
from astropy.time import Time

root = Path(__file__).resolve().parent
gid = '5377345337161802880'
short = 134.26642736897182  # minutes, TDB

def data():
    a = np.loadtxt(root / (gid + '.csv'), delimiter=',', skiprows=1)
    t, y, e = a[a[:, 0].argsort()].T
    t = Time(t + 2455197.5, format='jd', scale='tcb').tdb.jd - 2457000
    flux = 10**(y/2500)
    return t, flux, flux * (np.log(10)/2500) * e

def design(x, harmonics):
    return np.column_stack([np.ones(len(x))] +
        [fn(2*np.pi*k*x) for k in harmonics for fn in (np.cos, np.sin)])

def compare():
    t, y, e = data()
    x = (t-t[0])*1440/(2*short)
    blocks = np.cumsum(np.r_[True, np.diff(t)>1.0])
    def errors(harmonics):
        a = design(x, harmonics)/e[:, None]
        b = y/e
        def predict(test):
            beta = np.linalg.lstsq(a[~test], b[~test], rcond=None)[0]
            return np.sum((a[test] @ beta - b[test])**2)
        return np.array([predict(blocks==block) for block in np.unique(blocks)])
    const, p2, p4, full = [errors(h) for h in ([], [2,4], [2,4,6,8], [1,2,3,4])]
    scores = [1-r.sum()/const.sum() for r in (p2, p4, full)]
    print('Gaia visits, time blocks:', len(y), len(full))
    print('Held-out reductions at P (two and four harmonics), 2P (four):', scores)
    print('Blocks favouring 2P over P with two harmonics:', int((full<p2).sum()))
    np.testing.assert_allclose(scores, [0.53868, 0.48749, 0.90183], atol=0.0001)
    assert len(y)==101 and len(full)==42 and (full<p2).sum()==37
    phases = np.linspace(0,1,10001)
    beta = np.linalg.lstsq(design(x,[1,2,3,4])/e[:,None],y/e,rcond=None)[0]
    m = design(phases,[1,2,3,4]) @ beta
    print('2P peak-to-peak mag:', 2.5*np.log10(m.max()/m.min()))
    with (root/'5377_tess_peaks.csv').open() as fp:
        for r in csv.DictReader(fp):
            print('TESS summary',r['test'],r['N'],1440/float(r['f_top']))

if __name__ == '__main__':
    compare()
