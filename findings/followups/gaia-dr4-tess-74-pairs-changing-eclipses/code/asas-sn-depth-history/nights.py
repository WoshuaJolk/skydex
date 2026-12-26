"""Mean depth of every single visit near mid-eclipse, for the pairs named in the report."""
from windows import *
O=[]
for n in('1','46','51','54','56'):
    r,m,s=prep(n);d=load(n);P,t0=r.period_d,r.mid_eclipse_btjd;t=d.t.values
    for ec,p2 in(('main',0.),('second',r.phase_of_second_eclipse)):
        x=(((t-t0)/P-p2+.5)%1-.5)*P*24;c=np.round((t-t0)/P-p2).astype(int);k=abs(x)<4;q=pd.DataFrame(dict(c=c[k],h=x[k],hb=x[k].round(0),f=d.f.values[k],y=yr(t[k]),b=d.band.values[k]))
        for _,a in q.groupby(['c','hb']):O.append((n,ec,round(a.y.mean(),3),round(a.h.mean(),2),round(100*(1-a.f.mean()),1),len(a),a.b.iloc[0]))
pd.DataFrame(O,columns='n eclipse year hours_from_mid depth_pct images band'.split()).sort_values(['n','eclipse','year']).to_csv('nights.csv',index=False)
