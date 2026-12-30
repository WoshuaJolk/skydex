"""Is the same frequency present in other sources? Usage: 60_elsewhere.py RAW OUTDIR freq source [source...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx
raw, out, f = sys.argv[1], sys.argv[2], float(sys.argv[3]); R = {}
for src in sys.argv[4:]:
    ev = rx.load(raw, src)
    for nm, e in (('barycenter', ev), ('spacecraft', dict(ev, t=ev['raw']-ev['raw'][0]))):
        c = rx.chunks(e, f); g = np.arange(-.2, .2, 1e-4); Z = np.array([rx.power(c, (f+x, 0., 1e5, 0.)) for x in g]); n = len(g)
        R[f'{src} {nm}'] = dict(best_dwell_power=float(Z.max()), chance=float(min(1, Z.size*np.exp(-Z.max()/2))), best_sum=float(Z.sum(1).max()), dwells=Z.shape[1])
    z = np.load(f'{out}/stepA_{src}.npz'); i = np.argmin(abs(z['fw']-f)); s = z['W'][i-1:i+2].max(); R[src+' blind score'] = dict(score=float(s), share_of_windows_above=float((z['W'] >= s).mean()))
print(json.dumps(R, indent=1)); json.dump(R, open(f'{out}/elsewhere_{f:.0f}.json', 'w'), indent=1)
