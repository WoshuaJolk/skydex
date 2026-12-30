"""Step B, spin and orbit. Usage: 20_orbit.py RAW OUTDIR source center_Hz [thin=fraction] [half=0.25]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx
kv = dict(x.split('=') for x in sys.argv[1:] if '=' in x); raw, out, src, fc = [x for x in sys.argv[1:] if '=' not in x][:4]; fc = float(fc)
ev = rx.load(raw, src)
rx.pick(ev, float(kv['thin']) if 'thin' in kv else None, list(map(int, kv['dwells'].split(','))) if 'dwells' in kv else None)
c = rx.chunks(ev, fc, float(kv.get('dt', 1))); r, (s, p, nseg) = rx.orbit_fit(c, half=float(kv.get('half', .25)), fd=float(kv.get('fd', rx.FD)), Pmin=float(kv.get('Pmin', 2000)))
print(src, 'pieces', nseg, 'orbit bank', len(s), 'best 128-s sum', s.max(), 'of dof', 2*nseg)
q = r[0][0]; c2 = rx.chunks(ev, q[0]); b, S = rx.refine(c2, q, stages=(None,)); pw = rx.power(c2, b)
print('BEST f0 %.7f ax %.5f P %.3f Tasc MJD(TDB) %.6f  power %.1f  per dwell' % (b[0], b[1], b[2], rx.tdb_mjd(ev, b[3]), S), np.round(pw, 1))
print('next orbital periods:'); seen = []
for x, S1 in r:
    if all(abs(x[2]/y-1) > 1e-4 for y in seen): seen.append(x[2]); print('  P %.2f ax %.5f f0 %.6f  power %.1f' % (x[2], x[1], x[0], S1))
    if len(seen) > 7: break
json.dump(dict(src=src, thin=kv.get('thin'), f0=b[0], ax=b[1], P=b[2], tasc_s=b[3], tasc_mjd=rx.tdb_mjd(ev, b[3]), power=S, per_dwell=list(pw), others=[(list(map(float, x)), S1) for x, S1 in r[:12]]), open(f"{out}/orbit_{src}{'_thin' if 'thin' in kv else ''}_{fc:.0f}.json", 'w'), indent=1, default=float)
