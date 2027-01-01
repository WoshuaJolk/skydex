"""Control run made before the positions were opened: made-up positions at the real times, scan angles and errors,
with each orbit in turn as the truth and random node and inclination. The measured positions are not used.
usage: control.py first last noise_factor     (the entry used 0 to 200, with factors 1 and 3)"""
import json, sys
from orbit import *

def control(lo, hi, jit_truth_factor=1.0):
    G = load('transits.csv')[:, :6]; N = len(G)
    orb = json.load(open(H/'orbits.json'))
    means = {k: np.array(v['x']) for k, v in orb.items()}
    F = {k: Fit(G, means[k]) for k in ('long', 'listed')}
    out = []
    for n in range(lo, hi):
        rng = np.random.default_rng(1000+n)
        for truth in ('long', 'listed'):
            while True:
                o = rng.multivariate_normal(means[truth], np.array(orb[truth]['cov']))
                if 0 < o[2] < 0.97 and o[0] > 0 and o[4] > 0: break
            tf = Fit(G, o)
            O = rng.uniform(0, 2*np.pi); i = np.arccos(rng.uniform(-1, 1)); i = min(max(i, 0.05), np.pi-0.05)
            lin = np.array([rng.normal(0, 5), rng.normal(0, 5), -241.9+rng.normal(0, 2), -60.1+rng.normal(0, 2)])
            y = lin@tf.base + 17.41*(tf.f + tf.orbit_al(np.array(O), np.array(i))) + rng.normal(0, 1, N)*G[:, 4]*jit_truth_factor
            cl = F['long'].best(y)[0]; cs = F['listed'].best(y)[0]
            out.append(dict(n=n, truth=truth, i=float(np.degrees(i)), cl=cl, cs=cs, N=N))
    return out

if __name__ == '__main__':
    R = json.load(open(H/'rules.json')); lo, hi = int(sys.argv[1]), int(sys.argv[2])
    out = control(lo, hi, float(sys.argv[3]))
    for truth, other in (('long', 'listed'), ('listed', 'long')):
        n = {'long': 0, 'listed': 0, 'none': 0}
        for r in (r for r in out if r['truth'] == truth):
            cl, cs, N, D, X = r['cl'], r['cs'], r['N'], R['D'], R['X']
            n['long' if cs-cl >= D and cs >= 2*cl and cl/N <= X else 'listed' if cl-cs >= D and cl >= 2*cs and cs/N <= X else 'none'] += 1
        print('truth %s: answered long %d, listed %d, no answer %d' % (truth, n['long'], n['listed'], n['none']))
