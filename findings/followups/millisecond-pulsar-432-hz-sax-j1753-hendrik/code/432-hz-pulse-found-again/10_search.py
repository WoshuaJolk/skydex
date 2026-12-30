"""Step A, blind search 50-2000 Hz. Usage: 10_search.py RAW OUTDIR source [chan_lo chan_hi tag] [thin=fraction] [dwells=0,3,...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import json, numpy as np, rx
kv = [a for a in sys.argv[1:] if '=' in a]; a = [x for x in sys.argv[1:] if '=' not in x]
raw, out, src = a[:3]; ch = (int(a[3]), int(a[4])) if len(a) > 4 else (5, 37); tag = a[5] if len(a) > 5 else ''
ev = rx.load(raw, src, ch)
kv = dict(x.split('=') for x in kv)
rx.pick(ev, float(kv['thin']) if 'thin' in kv else None, list(map(int, kv['dwells'].split(','))) if 'dwells' in kv else None)
print(src, tag, 'channels', ch, 'events', len(ev['t']), 'dwells', ev['dw'].max()+1, 'bursts cut', len(ev['bursts']))
fw, W, L, D = rx.stepA(ev); j = rx.judge(fw, W); print(json.dumps({k: float(v) for k, v in j.items()}))
o = np.argsort(-W)[:8]; print('top windows', [(float(fw[i]), round(float(W[i]), 1)) for i in o])
np.savez_compressed(f'{out}/stepA_{src}{tag}.npz', fw=fw, W=W.astype(np.float32), L=L.astype(np.float32))
json.dump(dict(src=src, tag=tag, chan=ch, events=len(ev['t']), dwells=[dict(nseg=d['nseg'], ntracks=d['ntracks'], events=d['n']) for d in D], bursts=ev['bursts'], **{k: float(v) for k, v in j.items()}, top=[(float(fw[i]), float(W[i])) for i in o]), open(f'{out}/stepA_{src}{tag}.json', 'w'), indent=1)
