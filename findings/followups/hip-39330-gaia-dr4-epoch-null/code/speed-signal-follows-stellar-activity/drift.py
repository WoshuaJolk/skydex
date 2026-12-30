# early drift of CORALIE from quiet stars (early.csv: archive header speeds, at least 3 per star in each interval, scatter below 20 m/s)
import csv,numpy as np
d=np.array([float(r['change_ms']) for r in csv.DictReader(open('early.csv'))]); print('stars',len(d),'median change %.1f, robust sd %.1f, error of median %.1f, largest %.1f m/s'%(np.median(d),1.4826*np.median(abs(d-np.median(d))),1.25*d.std()/len(d)**.5,d.max()))
