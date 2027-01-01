"""The one test: listed orbit against longer orbit, velocity elements fixed. Rule in RULE.md, inputs in orbits.json."""
import json
from orbit import *

def run():
    G = load('transits.csv'); orb = json.load(open(H/'orbits.json')); R = json.load(open(H/'rules.json'))
    res = {k: Fit(G, orb[k]['x']).best(G[:, 6]) for k in ('listed', 'long')}
    N = len(G); cs, cl = res['listed'][0], res['long'][0]
    v = 'NO ANSWER'
    if cs - cl >= R['D'] and cs >= 2*cl and cl/N <= R['X']: v = 'LONG'
    if cl - cs >= R['D'] and cl >= 2*cs and cs/N <= R['X']: v = 'LISTED'
    return N, res, v

if __name__ == '__main__':
    N, res, v = run()
    for k, (chi, p, x) in res.items():
        print('%-6s chi2 %.1f for %d points, node %.1f incl %.1f parallax %.3f' % (k, chi, N, np.degrees(p[0]) % 360, np.degrees(p[1]), x[4]))
    print('verdict:', v)
