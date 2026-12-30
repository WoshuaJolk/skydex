# the 2016 spectrum, which the entry did not use, against the entry's own orbits
import math,json,numpy as np, gp as G
S,t,v,e,b=G.rows('entry',True); k=np.arange(len(t))<len(t)-1; H=np.array([math.log(12.9),math.log(14),math.log(2),9.43]); C=G.cov(t[k],e[k],H); Ci=np.linalg.inv(C); O=np.column_stack([np.ones(k.sum()),b[k]])
D=G.pd.read_csv('zen/HD200143/data/posterior_all.csv',header=None).apply(G.pd.to_numeric,errors='coerce').dropna().values[:,:11]; p=[]
for q in D[::2]:
    vr=G.F.signal(q[:7],dict(S,tv=t))[2]; g=np.linalg.solve(O.T@Ci@O,O.T@Ci@(v[k]-vr[k])); p.append(g[0]+vr[-1])
sig=np.hypot(12.9,e[-1]); print('2016.38 measured %.1f (on the old scale, +- %.0f from the fibres, its own error and spots)'%(v[-1],sig)); print('forecast of the entry orbits: %.1f, 95%% %.1f to %.1f'%(np.median(p),*np.percentile(p,[2.5,97.5])))
for d,n in((0,'constant speed'),(1,'trend')):
    X=G.poly(t,b,d); g=np.linalg.solve(X[k].T@Ci@X[k],X[k].T@Ci@v[k]); print('forecast of a %s: %.1f'%(n,X[-1]@g))
