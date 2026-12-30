"""Oscillations during the X-ray bursts that were cut out. Usage: 80_bursts.py RAW OUTDIR source spin_Hz
Windows of 1, 2 and 4 s stepping by a quarter window, 5 s before to 40 s after the start; plus or minus 5 Hz around the spin (the usual range of burst drifts)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import glob, json, numpy as np, rx
raw, out, src, f0 = sys.argv[1:5]; f0 = float(f0); ev = rx.load(raw, src); R = []
for o, t0, peak, med in ev['bursts']:
    for p in glob.glob(f'{raw}/{o}/SE*'):
        e = rx.read(p)
        if not (e['t'][0] <= t0 <= e['t'][-1]): continue
        m = (e['lo'] >= 5) & (e['hi'] <= 60); t = e['t'][m]; c = np.bincount((t[(t > t0-20) & (t < t0+60)]-t0+20).astype(int)); row = dict(obs=o, start=t0, before=float(np.median(c[:15])), peak=int(c.max()), seconds_above_half=int((c-np.median(c[:15]) > (c.max()-np.median(c[:15]))/2).sum())); n = 0; best = (0,)
        for w in (1., 2., 4.):
            for a in np.arange(t0-5, t0+40, w/4):
                x = t[(t >= a) & (t < a+w)]
                if len(x) < 200: continue
                fr = np.arange(f0-5, f0+5, .5/w); Z = 2*abs(np.exp(-2j*np.pi*np.outer(fr, x-a)).sum(1))**2/len(x); n += len(fr); i = Z.argmax()
                if Z[i] > best[0]: best = (float(Z[i]), float(fr[i]), w, float(a-t0), len(x), float(np.sqrt(max(Z[i]-2, 0)/len(x)*1.0)))
        row.update(best_power=best[0], freq=best[1], window=best[2], after=best[3], counts=best[4], rms_percent=round(100*best[5], 1), trials=n, chance=float(min(1, n*np.exp(-best[0]/2)))); R.append(row); print(row)
json.dump(R, open(f'{out}/bursts_{src}.json', 'w'), indent=1, default=float)
