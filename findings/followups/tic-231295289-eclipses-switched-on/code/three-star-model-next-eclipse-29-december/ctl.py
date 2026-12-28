"""Same nights, neighbour stars; and how rare such deep visits are"""
from as2 import visits
import numpy as np
for k,n in((1,'target'),(2,'G 14.29'),(3,'G 14.38'),(4,'G 14.24')):
    v=visits(f'n{k}.csv');print(n,len(v),'visits, scatter %.1f%%'%(148*np.median(abs(v.r))),[(t,round(100*v.r[np.argmin(abs(v.t-t))],1)) for t in(4352.689,4369.693)],'visits (2+ frames) below -40%:',v.t[(v.r<-.4)&(v.n>1)].round(3).tolist())
