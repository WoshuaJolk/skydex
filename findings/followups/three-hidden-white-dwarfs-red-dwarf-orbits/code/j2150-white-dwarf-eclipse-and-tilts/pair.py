# light of one normal star, or two equal ones, in place of the companion (star table of the entry)
import csv,numpy as np
R=sorted((float(r['mass']),float(r['abs_g'])) for r in csv.DictReader(open('src/main_sequence.csv'))); M,G=np.array(R).T
for n,m,g,p in(('J0925 middle',.648,13.88,26.28),('J0925 low end',.557,13.88,26.28),('J2150',.628,12.80,25.84),('J0037',.585,12.91,40.53)): a=g+5*np.log10(p/100); print('%s, companion %.2f: one star %.1f times the light of the system, a pair %.2f times'%(n,m,10**(-.4*(np.interp(m,M,G)-a)),2*10**(-.4*(np.interp(m/2,M,G)-a))))
