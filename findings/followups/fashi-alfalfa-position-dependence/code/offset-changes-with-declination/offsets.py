"""Where do galaxies lie relative to the FASHI DR2 position? Medians by declination, a radio-only check, how far away the nearest galaxy is, and controls.

usage: python offsets.py FASHI_DR2_TABLE2.csv ALFALFA_A100_TABLE2.csv 'REDSHIFTS*.csv' OUTDIR      (numpy and scipy; about 1.5 GB of memory)
REDSHIFTS: csv files (quote the pattern) with columns ra,dec,z: DESI DR1 zpix (GALAXY, zwarn=0) and SDSS DR17 specObj (GALAXY, zwarning=0), 0<z<0.09.
Match: galaxy within 50 km/s and 170 arcsec, nearest one used. Left out: FASHI positions within 1.5 arcsec of an ALFALFA hydrogen
position (copied) or within 1 arcsec of any galaxy in REDSHIFTS (probably taken from an optical catalogue)."""
import sys, glob, csv, numpy as np
from scipy.spatial import cKDTree
C = 299792.458
rng = np.random.default_rng(1)
BINS = [-15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 67]

def xyz(r, d):
    r, d = np.radians(r), np.radians(d)
    return np.c_[np.cos(d)*np.cos(r), np.cos(d)*np.sin(r), np.sin(d)]

def table(f, cols):
    with open(f) as h:
        R = csv.reader(h); H = [c.strip() for c in next(R)]; k = [H.index(c) for c in cols]
        return np.array([[float(r[i]) if r[i].strip() else np.nan for i in k] for r in R])

chord = lambda arcsec: 2*np.sin(np.radians(arcsec/3600)/2)
arc = lambda c: 2*np.degrees(np.arcsin(np.clip(c/2, 0, 1)))*3600

def pairs(P, v, Q, w, rad, dv):
    """all pairs: index in P, index in Q, east, north, distance (Q minus P, arcsec)"""
    I, J = [], []
    tree = cKDTree(xyz(Q[:, 0], Q[:, 1])); X = xyz(P[:, 0], P[:, 1])
    for a in range(0, len(P), 10000):
        for i, l in enumerate(tree.query_ball_point(X[a:a+10000], chord(rad))):
            if l:
                l = np.array(l); l = l[np.abs(w[l]-v[a+i]) <= dv]
                I.append(np.full(len(l), a+i)); J.append(l)
    I, J = np.concatenate(I), np.concatenate(J)
    n = (Q[J, 1]-P[I, 1])*3600
    e = ((Q[J, 0]-P[I, 0]+180) % 360-180)*np.cos(np.radians(P[I, 1]))*3600
    return I, J, e, n, np.hypot(e, n)

def nearest(I, s):
    k = np.lexsort((s, I)); return k[np.r_[True, np.diff(I[k]) > 0]]

def med(x):
    b = [np.median(x[rng.integers(0, len(x), len(x))]) for _ in range(200)]
    return round(float(np.median(x)), 1), round(float(np.std(b)), 1)

def write(f, head, rows):
    with open(f, 'w') as h: w = csv.writer(h, lineterminator='\n'); w.writerow(head.split(',')); w.writerows(rows)

def main(ff, fa, fg, out):
    F = table(ff, ['ra', 'dec', 'v_opt', 'snr']); A = table(fa, ['RAdeg_HI', 'DECdeg_HI', 'Vhelio']); A = A[np.isfinite(A).all(1)]
    G = np.concatenate([table(f, ['ra', 'dec', 'z']) for f in sorted(glob.glob(fg))]); G[:, 2] *= C
    G = G[(G[:, 2] > 0) & (G[:, 2] < .09*C)]
    X = xyz(F[:, 0], F[:, 1])
    copied = arc(cKDTree(xyz(A[:, 0], A[:, 1])).query(X)[0]) < 1.5
    optical = arc(cKDTree(xyz(G[:, 0], G[:, 1])).query(X)[0]) < 1
    own = ~copied & ~optical; O = F[own]
    I, J, e, n, s = pairs(O, O[:, 2], G, G[:, 2], 170, 300); dv = np.abs(G[J, 2]-O[I, 2])
    # sources with one galaxy only: every redshift within 300 km/s and 170 arcsec lies within 6 arcsec of the nearest one
    k = nearest(I, s); e0, n0 = np.full(len(O), np.nan), np.full(len(O), np.nan); e0[I[k]], n0[I[k]] = e[k], n[k]
    many = np.zeros(len(O), bool); many[I[np.hypot(e-e0[I], n-n0[I]) > 6]] = True
    q = dv <= 50; I, e, n, s = I[q], e[q], n[q], s[q]; k = nearest(I, s); I, e, n, s = I[k], e[k], n[k], s[k]
    Ia, Ja, ea, na, sa = pairs(O, O[:, 2], A, A[:, 2], 150, 60); k = nearest(Ia, sa); Ia, ea, na = Ia[k], ea[k], na[k]
    rows = []
    for a, b in zip(BINS, BINS[1:]):
        q = (O[I, 1] >= a) & (O[I, 1] < b); r = (O[Ia, 1] >= a) & (O[Ia, 1] < b); o = q & ~many[I]
        rows.append([a, b, q.sum(), *med(e[q]), *med(n[q])]+([r.sum(), *med(ea[r]), *med(na[r])] if r.sum() > 200 else ['']*5)+[o.sum(), med(e[o])[0], med(n[o])[0]])
    write(out+'/offsets_by_declination.csv', 'dec_from,dec_to,n_galaxies,galaxy_east,err,galaxy_north,err,n_alfalfa,alfalfa_east,err,alfalfa_north,err,n_single,single_east,single_north', rows)
    # how far away is the nearest galaxy? signal-to-noise 14 to 35 and Dec -15 to 15
    q = (O[I, 3] >= 14) & (O[I, 3] <= 35) & (O[I, 1] >= -15) & (O[I, 1] < 15); rows = []
    for a, b in ((0, 20), (20, 35), (35, 50), (50, 65), (65, 87), (87, 170)):
        k = q & (s >= a) & (s < b); so = (k & (n < -np.abs(e))).sum(); no = (k & (n > np.abs(e))).sum()
        rows.append([a, b, k.sum(), round(100*k.sum()/q.sum(), 1), so, no, k.sum()-so-no])
    write(out+'/galaxy_distances.csv', 'arcsec_from,arcsec_to,n_galaxies,percent,south_quarter,north_quarter,east_or_west', rows)
    moved = O.copy(); moved[:, 0] = (moved[:, 0]+.3/np.cos(np.radians(moved[:, 1]))) % 360
    m = pairs(moved, O[:, 2], G, G[:, 2], 170, 50)[0]
    write(out+'/counts.csv', 'what,number', [['FASHI DR2 sources', len(F)], ['galaxy redshifts below 0.09', len(G)], ['at an ALFALFA position (1.5 arcsec)', copied.sum()], ['at a galaxy (1 arcsec)', optical.sum()],
        ['left out (either)', (~own).sum()], ['own position', own.sum()], ['of these with a galaxy within 50 km/s and 170 arcsec', len(I)], ['of these with one galaxy only', (~many[I]).sum()],
        ['own position with an ALFALFA source within 60 km/s and 150 arcsec', len(Ia)], ['matches after moving the FASHI positions by 0.3 degrees', len(np.unique(m))], ['median distance to the galaxy (arcsec)', round(float(np.median(s)), 1)]])
    # chance level with clustering: galaxies within 100 km/s in rings, scaled to one 87 arcsec circle; two ways to choose fields with redshifts
    I, J, e, n, s = pairs(F, F[:, 2], G, G[:, 2], 600, 100); near = cKDTree(xyz(G[:, 0], G[:, 1])); rows = []
    for lab, rad, w in (('all sources', 1200, np.ones(len(F), bool)), ('own position', 600, own)):
        ok = w & (np.array(near.query_ball_point(X, chord(rad), return_length=True)) >= 3)
        for a, b in ((170, 300), (300, 450), (450, 600)):
            k = (s >= a) & (s < b) & ok[I]; u = set(); c = 0
            for i, x, y in zip(I[k], e[k], n[k]):   # two redshifts of one galaxy (within 6 arcsec) count once
                t = [(i, int(x//6)+p, int(y//6)+z) for p in (-1, 0, 1) for z in (-1, 0, 1)]
                if not any(z in u for z in t): c += 1; u.add((i, int(x//6), int(y//6)))
            rows.append([lab, rad, a, b, ok.sum(), round(c/ok.sum()*87**2/(b*b-a*a), 4)])
    write(out+'/chance_rings.csv', 'sources,three_redshifts_within,ring_from,ring_to,n_sources,galaxies_per_87_arcsec_circle', rows)

if __name__ == '__main__': main(*sys.argv[1:5])
