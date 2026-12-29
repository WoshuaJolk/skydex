"""A local timing check with no giant-star orbital harmonics."""
import pandas as pd
import numpy as np
from pixels import Field, sectors, EB, E0, wrap
def local(d):
    ap=d.aperture()
    t=d.t-d.mid
    # Simple 3 x 3 sum minus the plane implied by symmetric outer pixels,
    # then learn trends only from data on the two shoulders.
    x,y=d.xy
    core=d.aperture(size=1)
    ring=d.aperture(size=3)&~d.aperture(size=2)
    flux=d.im[:,core].sum(1)-9*d.im[:,ring].mean(1)
    ok=abs(wrap(d.t-E0,EB))>.20
    for width in (2.,2.5,3.):
        shoulder=ok&(abs(t)>.75)&(abs(t)<=width)
        center=ok&(abs(t)<.3)
        for n in (3,5):
            X=np.column_stack([np.ones(len(t)),t,t*t,d.pc[:,:n]])
            fit=np.linalg.lstsq(X[shoulder],flux[shoulder],rcond=None)[0]
            res=flux-X@fit
            yield [d.s,width,n,(shoulder&(t<0)).sum(),(shoulder&(t>0)).sum(),center.sum(),-np.median(res[center]),np.std(res[shoulder])]
if __name__=='__main__':
    df=pd.DataFrame([row for s in sectors for row in local(Field(s))],columns='s days pc before after n loss scatter'.split())
    df.to_csv('local.csv',index=False,float_format='%.6g')
    print(df.pivot(index='s',columns=['days','pc'],values='loss').round(1))
    print(df[(df.days==2.5)&(df.pc==5)].round(1))
