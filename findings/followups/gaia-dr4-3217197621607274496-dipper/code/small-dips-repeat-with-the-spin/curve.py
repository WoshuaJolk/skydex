"""Match of each curve with itself, for every trial period: the star, middle of the neighbours more than 60 arcsec away, and the one of them with the best match near 4.75 d"""
import io,contextlib,json,numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    from stars import *
A={k:[st(q,p) for p in PP] for k,q in C.items()};d_=dict(zip(R.source_id,R.arcsec));N=np.array([v for k,v in A.items() if d_[k]>60]);f=lambda v:[[round(float(p),3),round(float(x),3)] for p,x in zip(PP,v) if np.isfinite(x)]
json.dump(dict(star=f(A[TID]),mid=f(np.nanmedian(N,0)),top=f(A[3217192639445227776])),open('plot.json','w'));near5=(abs(R[R.arcsec>60].best_period-4.85)<.4).sum();print(len(N),'neighbours beyond 60 arcsec; best period between 4.45 and 5.25 d:',near5)
