# spectral slope between RACS-mid (1.3675 GHz) and VLASS (3 GHz): with epoch 1 as the entries did, and with the VLASS epoch nearest in time
import json,numpy as np
R={r['n']:r for r in json.load(open('flux.json'))}; M={'j0142-3723':(2021.02,14.5,.9),'j0238-1549':(2021.01,15.5,1.0),'j0440-2314':(2021.00,14.5,.9),'j0550-1726':(2021.07,18.7,1.2),'j1512-1843':(2022.44,14.4,.9),'j2321-0342':(2020.99,17.8,1.2)}
for n,(y,s,e) in M.items():
    r=R[n]; c=np.array(r['cal']); q=np.array(r['yr']); d=np.hypot(3.1*np.array(r['rms']),c*.05); a=lambda i:(np.log(c[i]/s)/np.log(3/1.3675),np.hypot(d[i]/c[i],e/s)/np.log(3/1.3675)); i=abs(q-y).argmin(); print('%s epoch 1 (%.1f yr apart): slope %+.2f+-%.2f | nearest epoch %.1f (%.1f yr apart): %+.2f+-%.2f'%(n,abs(q[0]-y),*a(0),q[i],abs(q[i]-y),*a(i)))
F=np.concatenate([r['flux'] for r in R.values()]); K=np.concatenate([r['mod'] for r in R.values()]); Q=np.concatenate([r['ratios'] for r in R.values()]); k=F>10; print('comparison sources above 10 mJy',k.sum(),'median change %.3f, highest %.3f, highest max/min %.2f'%(np.median(K[k]),K[k].max(),Q[k].max()))
import csv
for n in('j0238-1549','j1512-1843','j0440-2314','j2321-0342','j0142-3723','j0550-1726'): w=csv.writer(open('p_%s.csv'%n[:5],'w'),lineterminator='\n'); w.writerow(('year','mjy')); w.writerows([(round(a,2),round(b,1)) for a,b in zip(R[n]['yr'],R[n]['cal'])])
