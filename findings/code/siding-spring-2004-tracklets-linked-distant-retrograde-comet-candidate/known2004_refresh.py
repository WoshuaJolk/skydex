"""Same-day known-object refresh for the 2004 object: every catalogued comet and asteroid whose orbital plane matches (tilt within 3 deg, node within 6 deg).
  python known2004_refresh.py data/mpc/20261227 data/mpc      Any orbit of the same body must share the plane, so no propagation is needed; known.py did the full check on 2026-12-26."""
import sys, gzip, json
NEW, OLD = sys.argv[1], sys.argv[2]; Q, I, NODE, PERI = 7.680, 144.541, 165.556, 293.72; wrap = lambda d: (d + 180) % 360 - 180; out = {}
def comets(p):
    R = {}
    for l in open(p, errors='replace'):
        try: R[l[102:158].strip()] = (float(l[30:39]), float(l[41:49]), float(l[51:59]), float(l[61:69]), float(l[71:79]), l[14:29].strip())
        except ValueError: pass
    return R
def rocks(p):
    R = {}; go = False
    for l in gzip.open(p, 'rt', errors='replace'):
        if l.startswith('-----'): go = True; continue
        if not go or len(l) < 194: continue
        try: a, e = float(l[92:103]), float(l[70:79]); R[l[166:194].strip()] = (a * (1 - e), e, float(l[37:46]), float(l[48:57]), float(l[59:68]), l[127:136].strip())
        except ValueError: pass
    return R
for name, new, old in (('comets (AllCometEls)', comets(NEW + '/AllCometEls.txt'), comets(OLD + '/AllCometEls.txt')), ('comets (CometEls)', comets(NEW + '/CometEls.txt'), comets(OLD + '/CometEls.txt')), ('asteroids (MPCORB)', rocks(NEW + '/MPCORB.DAT.gz'), rocks(OLD + '/MPCORB.DAT.gz'))):
    hit = [(k, v) for k, v in new.items() if abs(v[4] - I) < 3 and abs(wrap(v[3] - NODE)) < 6]; add = sorted(set(new) - set(old)); chg = [k for k in new if k in old and new[k][:5] != old[k][:5]]
    retro = [k for k in add if new[k][4] > 90]; print('%s: %d orbits today, %d names new since 2026-12-26 (%d of them retrograde), %d with changed elements; same orbital plane as ours: %d' % (name, len(new), len(add), len(retro), len(chg), len(hit)))
    for k, v in hit: print('    %-40s q %.3f e %.4f peri %.2f node %.2f tilt %.2f  %s | ours: q %.3f peri %.2f node %.2f tilt %.2f' % (k, *v, Q, PERI, NODE, I))
    near = sorted(new.items(), key=lambda kv: abs(kv[1][4] - I) / 3 + abs(wrap(kv[1][3] - NODE)) / 6)[:2]; print('    nearest planes:', [(k, round(v[0], 2), round(v[3], 1), round(v[4], 1)) for k, v in near])
    out[name] = dict(n=len(new), new_names=len(add), same_plane=[(k, v) for k, v in hit], nearest=[(k, v) for k, v in near])
json.dump(out, open('results/known2004_refresh.json', 'w'), indent=1)
