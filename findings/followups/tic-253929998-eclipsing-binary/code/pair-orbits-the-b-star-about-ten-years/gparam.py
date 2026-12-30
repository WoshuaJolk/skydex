import csv,numpy as np, orbit as O
d=O.reduce_epochs(list(csv.DictReader(open('ea.csv')))); w=1/np.hypot(d['s'],.12)
A=O.base(d,2); p,c=O.lsq(A,d['y'],w); C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))
for a,b,e in zip('dra ddec plx pmra pmdec ara/2 adec/2'.split(),p,np.sqrt(np.diag(C))): print(a,'%.3f +- %.3f'%(b,e))
print(c)
