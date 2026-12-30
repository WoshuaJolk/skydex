"""Makes the three tables of this follow-up from two public files, and prints the counts.

usage: python3 make_tables.py FOLDER      FOLDER holds
  mcxc2.tsv          MCXC-II, X-ray clusters below redshift 0.1 (Sadibekova and others 2024), from VizieR, J/A+A/688/A187:
                     asu-tsv?-source=J/A+A/688/A187&-out=MCXC&-out=OName&-out=AName&-out=RAJ2000&-out=DEJ2000&-out=z&-out=R500&-out=M500&z=<0.1&-out.max=unlimited
  6dFGSzDR3.txt.gz   6dF Galaxy Survey, release 3 (Jones and others 2009), http://www-wfau.roe.ac.uk/6dFGS/6dFGSzDR3.txt.gz
The list of 342 supernovae is the page's own supernovae.csv.
Writes where it is started: clusters.csv, galaxies_6dF.csv (only the galaxies that the counts need), neighbors.csv (one line per supernova).
Needs numpy and scipy. H0 = 70, matter 0.3."""
import csv, gzip, os, sys
from math import comb
import numpy as np
from scipy.spatial import cKDTree

EMPTY = ('2016itl', '2017iyk', '2021aaga', '2023grm')
C_KMS = 299792.458
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../code/euclid-type-ia-supernovae-without-a-galaxy')
S = list(csv.DictReader(open(os.path.join(PAGE, 'supernovae.csv'))))
NAME = np.array([s['name'] for s in S])
RA, DEC, Z = (np.array([float(s[k]) for s in S]) for k in ('ra_deg', 'dec_deg', 'redshift'))
IS_EMPTY = np.isin(NAME, EMPTY)


def unit(ra, dec):
    a, d = np.radians(ra), np.radians(dec)
    return np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], -1)


def mpc_per_radian(z):                                   # angular-diameter distance, good to 0.1 percent below redshift 0.1
    return C_KMS / 70 * z * (1 - .225 * z) / (1 + z)


# 1. X-ray clusters
CL = []
for line in open(os.path.join(sys.argv[1], 'mcxc2.tsv')):
    f = line.rstrip('\n').split('\t')
    if line[0] == '#' or len(f) < 8:
        continue
    try:
        CL.append((f[2].strip() or f[1].strip(), *(float(x) for x in f[3:8])))
    except ValueError:
        pass
CN = [c[0] for c in CL]
CA = np.array([c[1:] for c in CL])                       # ra, dec, z, R500 (Mpc), M500 (1e14 suns)
CU = unit(CA[:, 0], CA[:, 1])
with open('clusters.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['name', 'ra_deg', 'dec_deg', 'redshift', 'R500_mpc', 'M500_1e14_suns'])
    w.writerows((c[0], *c[1:]) for c in CL)


def nearest_cluster(ra, dec, z, dz):                     # smallest distance in units of R500 among clusters within dz of the redshift
    angle = np.arccos(np.clip(unit(ra, dec) @ CU.T, -1, 1))
    mpc = angle * mpc_per_radian(CA[:, 2])
    r = np.where(np.abs(CA[:, 2] - np.asarray(z)[:, None]) < dz, mpc / CA[:, 3], np.inf)
    i = r.argmin(1)
    return r[np.arange(len(r)), i], mpc[np.arange(len(r)), i], i


R, MPC, I = nearest_cluster(RA, DEC, Z, .012)
print(len(S), 'supernovae,', len(CL), 'X-ray clusters below redshift 0.1')
for i in np.where(IS_EMPTY)[0]:
    k = I[i]
    print(f'  SN {NAME[i]} (redshift {Z[i]}):', f'{CN[k]}, redshift {CA[k, 2]:.4f}, {MPC[i]:.2f} Mpc = {R[i]:.2f} R500 from the X-ray center' if R[i] < 5 else 'no X-ray cluster within 5 R500')
for dz in (.008, .012, .02):
    r = nearest_cluster(RA, DEC, Z, dz)[0]
    for lim in (1, 2, 3):
        a, b, n = int((r[IS_EMPTY] < lim).sum()), int((r[~IS_EMPTY] < lim).sum()), int((~IS_EMPTY).sum())
        p = sum(comb(a + b, j) * comb(n + 4 - a - b, 4 - j) for j in range(a, 5)) / comb(n + 4, 4)
        print(f'  redshift within {dz}: inside {lim} R500 {a} of 4 empty places, {b} of {n} others; chance of this or more {p:.3f}')
m = np.mean([(nearest_cluster((RA + s) % 360, DEC, Z, .012)[0] < 2).mean() for s in range(10, 360, 10)])
print(f'  the same 342 places turned around the sky by 10 to 350 degrees: {100 * m:.2f} in 100 lie inside 2 R500 of a cluster')

# 2. An independent look: galaxies with a measured redshift (6dF, south of the equator)
G = []
for line in gzip.open(os.path.join(sys.argv[1], '6dFGSzDR3.txt.gz'), 'rt'):
    f = line.split()
    if line[0] == '#' or len(f) < 18:
        continue
    try:
        sign = -1 if f[4].startswith('-') else 1
        G.append((15 * (float(f[1]) + float(f[2]) / 60 + float(f[3]) / 3600), sign * (abs(float(f[4])) + float(f[5]) / 60 + float(f[6]) / 3600), float(f[14]) / C_KMS))
    except ValueError:
        pass
G = np.array(G)
TREE = cKDTree(unit(G[:, 0], G[:, 1]))


def neighbors(ra, dec, z, mpc=1.5, dv=2500.):
    out = []
    for u, zz in zip(unit(ra, dec), z):
        k = TREE.query_ball_point(u, 2 * np.sin(mpc / mpc_per_radian(zz) / 2))
        out.append(int((np.abs(G[k, 2] - zz) * C_KMS < dv).sum()))
    return np.array(out)


def in_reach(ra, dec, z, mpc, dz):                       # galaxies near a place, within dz of a redshift
    k = np.array(TREE.query_ball_point(unit(ra, dec), 2 * np.sin(mpc / mpc_per_radian(z) / 2)), int)
    return k[np.abs(G[k, 2] - z) < dz]


SOUTH = DEC < -1
N = np.full(len(S), -1)
N[SOUTH] = neighbors(RA[SOUTH], DEC[SOUTH], Z[SOUTH])
print(len(G), 'galaxies of 6dF; neighbors within 1.5 Mpc and 2,500 km/s')
for i in np.where(IS_EMPTY & SOUTH)[0]:
    k = SOUTH & ~IS_EMPTY & (np.abs(Z - Z[i]) < .008)
    print(f'  SN {NAME[i]}: {N[i]}; {k.sum()} other supernovae within 0.008 of its redshift: middle {np.median(N[k]):.0f}, as many or more at {(N[k] >= N[i]).sum()}')
with open('neighbors.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['name', 'redshift', 'empty_place', 'nearest_xray_cluster', 'cluster_redshift', 'distance_mpc', 'distance_in_R500', 'galaxies_6dF_within_1.5_mpc'])
    for i in range(len(S)):
        near = R[i] < 5
        w.writerow([NAME[i], Z[i], 'yes' if IS_EMPTY[i] else 'no', CN[I[i]] if near else '', f'{CA[I[i], 2]:.4f}' if near else '', f'{MPC[i]:.2f}' if near else '', f'{R[i]:.2f}' if near else '', N[i] if N[i] >= 0 else ''])
keep = set()                                             # a little more than the counts need, so that the limits are set by the program that counts
for i in np.where(SOUTH)[0]:
    keep.update(in_reach(RA[i], DEC[i], Z[i], 1.55, 2600 / C_KMS))
    if IS_EMPTY[i]:
        keep.update(in_reach(RA[i], DEC[i], Z[i], 1.55, .0125))
with open('galaxies_6dF.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['ra_deg', 'dec_deg', 'redshift'])
    w.writerows((f'{G[k, 0]:.5f}', f'{G[k, 1]:.5f}', f'{G[k, 2]:.6f}') for k in sorted(keep))
print('written: clusters.csv, galaxies_6dF.csv with', len(keep), 'galaxies, neighbors.csv')
