"""Speed test of TIC 189644408 with every line pattern, control summary, plot data"""
import json,numpy as np,pandas as pd
from orbfit import *;from run import A
from datetime import datetime,timedelta
r=pd.read_pickle('res.pkl');c=r[(r.set=='control')&(r.gain>100)];sg=np.where(c.plus>c.minus,1,-1);e=1.25*c.sd;w=(c.Kp/e)**2;x=c.mu*sg/c.Kp;print('controls',len(c),'ratio %.3f +- %.3f'%(np.average(x,weights=w),w.sum()**-.5),'orbit beats no motion by >6:',((np.maximum(c.plus,c.minus)-c.zero)>6).sum(),'agree within 2 errors',(abs(x-1)*c.Kp/e<2).sum())
for s in('5657994653655153408','6338423851089642752'):
    q=A[A.id==s].iloc[0]
    for t in('HD69830','HD192310','HD189733','HD32147','HD219134'):
        for b in(0,15):
            z=S(s,t,b);f=fit(z,kep(z.T,q.period,q.eccentricity,q.t_periastron,q.arg_periastron));p=f['prof'];ok=KG[p>-1];ok2=KG[p>-4];print(s,t,b,'best %.1f'%f['K'],'1s %.1f..%.1f'%(ok[0],ok[-1]),'2s %.1f..%.1f'%(ok2[0],ok2[-1]),'+ %.1f - %.1f 0 %.1f'%(at(p,q.Kp),at(p,-q.Kp),at(p,0)),'gain %.0f gam %.0f'%(f['gain'],f['gam']))
D=[[round(float(a.Kp),1),round(float(a.mu*g),1)] for a,g in zip(c.itertuples(),sg)];C={}
t=pd.read_csv('targ.csv',dtype={'source_id':str})
for q in t.itertuples():
    T=np.arange(4400,6050,25);C[q.source_id]=[[round(2014+(341.5+a)/365.25+0.0,2),round(float(v),1)] for a,v in zip(T,kep(T.astype(float),q.period,q.eccentricity,q.t_periastron,q.arg_periastron)*q.Kp)]
json.dump(dict(D=D,C=C),open('plot.json','w'))
