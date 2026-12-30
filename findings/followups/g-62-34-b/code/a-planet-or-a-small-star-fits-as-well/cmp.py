# our speeds against the speeds in the entry
import json,csv,numpy as np
R=json.load(open('rvs.json')); E=list(csv.DictReader(open('entry_rv.csv'))); d=np.array([r['rv']-float(e['rv_ms']) for r,e in zip(R,E)]); d-=np.median(d)
for r,e,x in zip(R,E,d): print('%.4f signal %.0f ours %.1f +- %.1f entry %.1f +- %.1f difference %.1f'%(float(e['yr']),r['snr'],float(e['rv_ms'])+x,r['err'],float(e['rv_ms']),float(e['err_ms']),x))
k=abs(d)<30; print('typical difference without the bad one (rms) %.1f m/s, %d speeds'%(d[k].std(),k.sum()))
