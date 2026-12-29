"""Repeat all 15 field/sector searches and the conditional J0416 tests.
Optional first argument: directory of tessNN_S.fits files (NN=01,02,03).
"""
from pathlib import Path
import csv
import sys
import numpy as np
import alternation as alt

D = Path(__file__).resolve().parent
SECTORS = ((3, 4, 5, 30, 31, 32, 97), (22,), (4, 31, 42, 43, 44, 70, 71))
F = alt.F

def diagnostic(name, t, y, e, folds, fast=True):
    # All phases use brightness increasing upward. The Gaia ordinate
    # is minus delta magnitude, retaining the original error weights.
    a = alt.matrix(t, [F, 2*F] if fast else [F])
    x = alt.matrix(t, F*np.arange(1, 5 if fast else 3)/2)
    def fit(m, keep):
        return np.linalg.lstsq(m[keep]/e[keep,None], y[keep]/e[keep], rcond=None)[0]
    keep = np.ones(len(t), dtype=bool)
    c = fit(x, keep)
    def loss(m):
        tot = 0.
        for block in np.array_split(np.argsort(t), folds):
            train = keep.copy()
            train[block] = False
            tot += np.sum(((y[block]-m[block]@fit(m, train))/e[block])**2)
        return tot
    z = c[1:].reshape(2, -1)
    phase = np.degrees(np.arctan2(z[1], z[0]))
    return dict(dataset=name, folds=folds, model='full' if fast else 'reduced',
                delta_loss_pct=round(100*(loss(x)/loss(a)-1), 5),
                phase_mod180_deg=round((phase[0]-phase[1]/2)%180, 3),
                amplitude_ratio=round(np.linalg.norm(z[:,0])/np.linalg.norm(z[:,1]), 5))

def main():
    t,y,e = np.loadtxt(D/'j0416.csv', delimiter=',', skiprows=1).T
    results = [diagnostic('Gaia', t, -y, e, 10),
               diagnostic('Gaia_equal_weights', t, -y, np.ones_like(e), 10)]
    external = []
    with (D/'catalog.csv').open() as f:
        stars = list(csv.DictReader(f))
    for i, (row, sectors) in enumerate(zip(stars, SECTORS), 1):
        alt.POS = (float(row['ra_deg']), float(row['dec_deg']))
        alt.F = 1440/float(row['trial_min']) if i != 1 else F
        if len(sys.argv)>1:
            alt.source = lambda sec: Path(sys.argv[1])/f'tess{i:02}_{sec}.fits'
        for sec in sectors:
            t,y,e,hi,px,_ = alt.extract(sec)
            def search(j):
                fr = alt.peak(t[j],y[j],e[j],.5,hi)
                return 1440/fr,(fr-alt.F)*np.ptp(t[j])
            p,d = search(slice(None))
            (p1,d1),(p2,d2) = map(search,np.array_split(np.arange(len(t)),2))
            external.append(dict(source_id=row['source_id'],survey=f'TESS S{sec}',
                points=len(t),span_days=np.ptp(t),peak_min=p,dfT=d,
                first_min=p1,last_min=p2,dfT_first=d1,dfT_last=d2,peak_pixel_distance=px))
            if i == 1:
                results.append(diagnostic(f'S{sec}', t, y, e, 20, hi>2*F))
            print(i,sec,len(t),round(p,5),round(d,4),round(d1,4),round(d2,4),px)
    alt.write('external.csv',external)
    alt.write('prediction.csv',results)

if __name__ == '__main__':
    main()
