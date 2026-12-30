# false positives by the reason in the ExoFOP comment
from pop import *
C={r['TOI']:r['Comments'].lower() for r in csv.DictReader(open('toi.csv'))}; m=(P<10)&(g>4.2)&(rp<6)&bad; near=np.array(['neb' in C[a[0]] or 'nearby' in C[a[0]] or 'neighbo' in C[a[0]] or 'off target' in C[a[0]] or 'off-target' in C[a[0]] or 'centroid' in C[a[0]] or 'offset' in C[a[0]] for a in A])
sel=(P<10)&(g>4.2)&(rp<6)
for nm,k in(('nearby star named',near),('no nearby star named',~near)): b=q[m&k]; print('false positives,',nm,len(b),'ratio > 1.3: %d (%.0f%%)'%((b>1.3).sum(),100*(b>1.3).mean()))
print([(A[i][0],round(q[i],2),C[A[i][0]][:80]) for i in np.where(m&~near&(q>1.3))[0]][:25])
