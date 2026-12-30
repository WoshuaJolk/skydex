"""Close asteroid pairs beyond 2.5 au. pip install numpy scipy rebound jplephem skyfield-data
python3 search.py WORKDIR   (downloads about 320 MB from the JPL small-body database, about 10 minutes on 2 cores)"""
import json, multiprocessing as mp, os, sys, urllib.parse, urllib.request
import numpy as np
from scipy.spatial import cKDTree
import orbits as ap
W = sys.argv[1] if len(sys.argv) > 1 else '.'
F = 'spkid,full_name,epoch,e,a,i,om,w,ma,H,condition_code,data_arc,sigma_a'

def catalog():
    f = W+'/catalog.npz'
    if not os.path.exists(f):
        rows = []
        for c in ('MBA', 'OMB', 'IMB', 'MCA'):
            u = 'https://ssd-api.jpl.nasa.gov/sbdb_query.api?'+urllib.parse.urlencode({'fields': F, 'full-prec': '1', 'sb-kind': 'a', 'sb-class': c})
            rows += json.load(urllib.request.urlopen(u, timeout=900))['data']
        g = lambda v: float(v) if v not in (None, '') else np.nan
        E = np.array([[g(v) for v in r[2:]] for r in rows]); n = np.array([r[1].strip() for r in rows])
        ok = (E[:, 0] == ap.JD) & (E[:, 2] > 2.5) & (E[:, 2] < 3.6) & (E[:, 8] <= 3) & (E[:, 10] < 3e-5) & (E[:, 9] > 700) & (E[:, 1] < .6)
        np.savez(f, E=E[ok, :8], name=n[ok])
    z = np.load(f); return z['E'], z['name']

E, NAME = catalog()
CH = np.array_split(np.arange(len(E)), 200)
def job(k): return ap.track(E[CH[k]], 120)[0]

def coords(T, vp, Om):
    a, k, h, q, p = T.T; v = 29784.7/np.sqrt(a); C = 1.5*180/np.pi       # 1.5 m/s per degree of node or perihelion
    return np.stack([-np.sqrt(5)*29784.7/np.sqrt(a), np.sqrt(2)*v*np.hypot(k, h), np.sqrt(2)*v*np.hypot(q, p),
                     C*np.cos(vp), C*np.sin(vp), C*np.cos(Om), C*np.sin(Om)], 1)

def pairs(Y):
    """mutual nearest neighbours; chance number = 29 (d1/d30)^5, the larger of the two views"""
    d, j = cKDTree(Y).query(Y, k=31, workers=-1); i = np.arange(len(Y)); lam = 29*(d[:, 1]/d[:, 30])**5
    m = (j[j[:, 1], 1] == i) & (i < j[:, 1]); return i[m], j[m, 1], d[m, 1], np.maximum(lam, lam[j[:, 1]])[m]

if __name__ == '__main__':
    print(len(E), 'asteroids')
    with mp.get_context('fork').Pool() as P: T = np.vstack(P.map(job, range(200), chunksize=1))
    vp, Om = np.arctan2(T[:, 2], T[:, 1]), np.arctan2(T[:, 4], T[:, 3])
    x, y, d, lam = pairs(coords(T, vp, Om)); cuts = [1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10]
    print('real catalog', {c: int((lam < c).sum()) for c in cuts})
    r = np.random.default_rng(1); S = []                                 # scrambled: node and perihelion shifted by up to 10 deg
    for _ in range(3):
        s = lambda: np.deg2rad(r.uniform(-10, 10, len(T))); S.append(pairs(coords(T, vp+s(), Om+s()))[3])
    print('scrambled mean', {c: float(np.mean([(l < c).sum() for l in S])) for c in cuts})
    with open(W+'/pairs-found.csv', 'w') as f:
        f.write('a,b,distance_m_s,chance_number\n')
        for k in np.argsort(lam)[:300]: f.write(f'"{NAME[x[k]]}","{NAME[y[k]]}",{d[k]:.2f},{lam[k]:.1e}\n')
