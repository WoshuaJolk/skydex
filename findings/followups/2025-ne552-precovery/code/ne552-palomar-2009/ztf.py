"""Summarize held-out photometry from the recorded archive retrieval."""
from pathlib import Path
import pandas as pd,numpy as np,sys
raw=pd.read_csv('values.csv.gz') if '--fresh' in sys.argv else pd.concat([pd.read_csv('ztf%d.csv'%k) for k in range(4)],ignore_index=True)
assert raw.date.is_unique and raw.filefracday.is_unique and list(raw.filefracday)==list(pd.read_csv('nights.csv').filefracday)
x=raw.query('status=="used"').set_index('date').filter(regex=r'^t[0-9]+$')
assert len(x.columns)==433 and x.t0.notna().all()
yr=x.index.str[:4].astype(int)
f=[]
for name,sub in [('full',x),('2018-21',x[yr<=2021]),('2022-25',x[yr>2021]),]+[(str(y),x[yr==y]) for y in np.unique(yr)]:
    if not len(sub):continue
    z=sub.loc[:,sub.notna().mean()>=.90].clip(-4,4)
    for metric,v in [('mean',z.mean()),('median',z.median())]:
        q=v.drop('t0');a=v['t0'];s=1.4826*np.median(abs(q-q.median()))
        f.append(dict(sample=name,statistic=metric,n=len(sub),pos=sum(sub.t0>0),on=a,center=q.median(),scale=s,robust=(a-q.median())/s,exceed=sum(q>=a),controls=len(q)))
a=pd.DataFrame(f)
print(a.round(3).to_string(index=False))
if '--write' in sys.argv:a.to_csv('ztf_summary.csv',index=False)
else:pd.testing.assert_frame_equal(a,pd.read_csv('ztf_summary.csv'),rtol=1e-5,atol=1e-6)
