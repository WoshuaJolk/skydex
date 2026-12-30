# keep exposures with a sound calibration: lamp error < 15 m/s, blue and red lamp agree within 100 m/s, star pieces agree
import json,numpy as np
R=json.load(open('cal.json')); br=np.array([r['lampb']-r['lampr'] for r in R]); 
for r,b in zip(R,br): r['use']=bool(r['elamp']<15 and abs(b-np.median(br))<100 and r['estar']<8 and r['snr']>40)
json.dump(R,open('cal.json','w')); u=[r for r in R if r['use']]; d=np.array([r['star']-r['lamp'] for r in u]); t=np.array([r['t'] for r in u]); m=lambda x:1.4826*np.median(abs(x-np.median(x))); b=np.array([r['berv'] for r in u])/1e3
print(len(R),'exposures, used',len(u),'on',len(set(np.floor(t+.2))),'nights; spread star minus lamp %.1f, std %.1f'%(m(d),d.std())); print('correlation with Earth motion %.2f'%np.corrcoef(d,b)[0,1],'slope %.2f m/s per km/s'%np.polyfit(b,d,1)[0])
k=np.floor(t+.2); w=[d[k==x]-d[k==x].mean() for x in set(k) if (k==x).sum()>1]; n=sum(len(x) for x in w)-len(w); print('same-night scatter %.1f m/s from %d nights'%(np.sqrt(sum((x**2).sum() for x in w)/n),len(w)))
for a in np.unique((t//60).astype(int)): q=(t//60).astype(int)==a; print('  about BTJD %.0f: %d exposures, mean %.1f, std %.1f'%(t[q].mean(),q.sum(),d[q].mean()-np.median(d),d[q].std()))
