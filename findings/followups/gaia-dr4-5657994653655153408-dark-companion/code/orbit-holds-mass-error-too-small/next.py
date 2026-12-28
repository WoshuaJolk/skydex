import pandas as pd,numpy as np
from datetime import datetime,timedelta
from orbfit import kep
t=pd.read_csv('targ.csv',dtype={'source_id':str})
D=lambda b:(datetime(2014,12,8,12)+timedelta(days=b)).strftime('%Y-%m-%d')
now=(datetime(2026,12,28)-datetime(2014,12,8,12)).days
R=np.random.default_rng(1)
for q in t.itertuples():
    T=np.arange(now,now+1100.);v=kep(T,q.period,q.eccentricity,q.t_periastron,q.arg_periastron)*q.Kp
    tp=936.875+q.t_periastron;n=np.ceil((now-tp)/q.period);print(q.source_id,'next periastron',D(tp+n*q.period),'+-%.0f d'%np.hypot(q.t_periastron_error,n*q.period_error),'v now %.1f'%v[0],'max %.1f %s min %.1f %s'%(v.max(),D(T[v.argmax()]),v.min(),D(T[v.argmin()])),'at half yr steps',[(D(T[i])[:7],round(v[i])) for i in range(0,1100,90)])
