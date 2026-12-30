# do jumps larger than usual go with drifts that HARPS saw?
import csv,numpy as np
J={l.split()[0]:l.split() for l in open('jumpall.txt') if ' jump ' in l}; R=[(r[0],*map(float,r[1:])) for r in csv.reader(open('harps.csv'))]; X=[]
for n,k,T,sl,es,sc in R:
    if n in J and es<1.5 and sc<25: j=J[n]; X.append((n,float(j[3]),float(j[5]),sl,es,sc))
X.sort(key=lambda x:x[3])
for x in X: print('%-10s jump %.0f +- %.0f  HARPS slope %.2f +- %.2f m/s/yr scatter %.1f  drift expected over 12 yr %.0f'%(*x,12*x[3]))
j=np.array([x[1] for x in X]); s=np.array([x[3] for x in X]); f=(abs(s)<1.5)&(np.array([x[5] for x in X])<12); print('flat in HARPS:',f.sum(),'median jump %.1f, scatter %.1f'%(np.median(j[f]),1.4826*np.median(abs(j[f]-np.median(j[f])))),sorted(j[f])); print('correlation',np.corrcoef(j,s)[0,1])
