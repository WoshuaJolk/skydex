"""Free period scan of the DR4 positions alone, 2.5 to 1500 days, no velocity used. Writes scan.csv (best chi2 in each of 400 period bins). About ten minutes."""
from model import *
def scan(G, Pmin=2.5, Pmax=1500.):
    t, s, c, f, err, y = G.T; err = np.hypot(err, .05); tau = (t - REF)/365.25; B = np.stack([s, c, tau*s, tau*c, f], 1)/err[:, None]; z = y/err
    Q, _ = np.linalg.qr(B); z = z - Q@(Q.T@z); fr = np.arange(1/Pmax, 1/Pmin, 1/(t.max() - t.min())/8); out = []
    grid = [(0., 0.)] + [(e, m) for e in (.2, .4) for m in np.arange(0, 2*np.pi, np.pi/4)]
    for q in fr:
        b = np.inf
        for e, m in grid:
            E = kepler(2*np.pi*q*(t - REF) + m, e); X = np.cos(E) - e; Y = np.sqrt(1 - e*e)*np.sin(E)
            D = np.stack([X*c, X*s, Y*c, Y*s], 1)/err[:, None]; D = D - Q@(Q.T@D); u = np.linalg.lstsq(D, z, rcond=None)[0]; b = min(b, float(np.sum((z - D@u)**2)))
        out.append((1/q, b))
    return np.array(out)
if __name__ == '__main__':
    R = []
    for h, listed, new in ((40479, 58.206, 43.68), (43004, 70.69, 117.68), (1063, 11.2153, 15.977), (113770, 5.2146, 3.2297)):
        G = table('transits.csv', h); S = scan(G); o = S[np.argsort(S[:, 1])]; P, x = o[0]; far = o[abs(1/o[:, 0] - 1/P) > 3/(G[-1, 0] - G[0, 0])][0]
        r = positions_only(G, P); print(h, 'trials', len(S), 'best P %.4f chi2 %.1f (refined %.4f, %.1f); next separate period %.4f chi2 %.1f; %d transits' % (P, x, r[1], r[0], *far, len(G)), flush=True)
        k = np.floor(np.log(S[:, 0]/2.5)/np.log(600)*400)
        R += [[h, round(S[k == i][S[k == i][:, 1].argmin(), 0], 4), round(S[k == i][:, 1].min(), 1)] for i in np.unique(k)]
    with open(H/'scan.csv', 'w', newline='') as fo: w = csv.writer(fo, lineterminator='\n'); w.writerow(['hip', 'period_d', 'best_chi2']); w.writerows(R)
