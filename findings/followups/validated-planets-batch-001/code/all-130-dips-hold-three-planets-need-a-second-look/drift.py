# how far the ExoFOP times are off on 1 Jan 2027 for the seven conflicts
from conf import *
for n in N: c=C[n]; P,t0=float(c['period_days']),float(c['transit_bjd_tdb']); e0,P2=X[c['tic']+n[-3:]]; T=2461406.5; a=t0+np.round((T-t0)/P)*P; b=e0+np.round((a-e0)/P2)*P2; print('%-18s entry %.5f ExoFOP %.5f, off by %.1f h around 1 Jan 2027'%(n,P,P2,24*abs(a-b)))
