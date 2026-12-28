"""TIC 298165601: do its eclipses really shift?"""
import numpy as np,pandas as pd
d=pd.read_csv('times_e.csv')
for ap in(1.6,2.6):
    q=d[d.aperture==ap].copy()
    for fl in(0,.5):
        e=np.hypot(q.err_min.values,fl);n=q.n.values;w=(q.which==2).values*1.;t=(q.t.values-2600)/365.25;y=q.late_min.values
        for nm,M in(('steady',np.c_[np.ones(len(n)),n,w]),('+gap drift',np.c_[np.ones(len(n)),n,w,w*t]),('+bend',np.c_[np.ones(len(n)),n,w,t*t])):
            A=M/e[:,None];c=np.linalg.lstsq(A,y/e,rcond=None)[0];x=(((y-M@c)/e)**2).sum();s=np.sqrt(np.diag(np.linalg.inv(A.T@A)));print(ap,'extra error %.1f'%fl,nm,'chi2 %.0f of %d'%(x,len(y)-M.shape[1]),'last %.2f+-%.2f'%(c[-1],s[-1]),'P %.6f'%(8.1443231+c[1]/1440))
        M=np.c_[np.ones(len(n)),n,w];c=np.linalg.lstsq(M/e[:,None],y/e,rcond=None)[0];q['left']=y-M@c
    print(q.groupby(['sector','which']).left.agg(['mean','std','size']).round(2).T.to_string())
