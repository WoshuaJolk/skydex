"""ASAS-SN brightness relative to its own local level; one value per visit (frames within 30 min), deep dips kept"""
import numpy as np,pandas as pd
def visits(f='as.csv'):
    d=pd.read_csv(f,comment='#');d=d[(d.aperture==d.aperture.min())&(d.flux_err>0)].dropna(subset=['flux']).copy();d['t']=d.bjd-2457000
    d=d[d.flux_err<2*d.groupby('band').flux_err.transform('median')];o=[]
    for (b,c),q in d.groupby(['band','camera']):
        q=q.sort_values('t');m=np.array([np.median(q.flux[(abs(q.t-a)<12)]) for a in q.t]);k=np.array([(abs(q.t-a)<12).sum() for a in q.t])
        o.append(pd.DataFrame(dict(t=q.t,r=q.flux/m-1,e=q.flux_err/m,cam=c,band=b))[k>=8])
    x=pd.concat(o).sort_values('t');x['g']=(x.t.diff()>.02).cumsum()
    return x.groupby('g').agg(t=('t','mean'),r=('r','median'),n=('r','size'),lo=('r','min'),hi=('r','max'),e=('e','median')).reset_index(drop=True)
if __name__=='__main__':
    v=visits();v.to_csv('visits.csv',index=False);s=1.48*np.median(abs(v.r));print(len(v),'visits, scatter',round(s,4));print(v.n.value_counts().to_dict())
    print(v[(v.n>=2)].sort_values('r').head(25).round(3).to_string())
