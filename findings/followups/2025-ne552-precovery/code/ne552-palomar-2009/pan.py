"""Night means, clipping and controls, including the entire footprint accounting."""
import numpy as np,pandas as pd
from pathlib import Path
d=pd.read_csv('scores.csv')
print('Archive outcomes',d.status.value_counts().to_dict())
d=d[d.status=='usable'].reset_index(drop=True)
def get(f):
 a=(pd.concat([pd.read_csv('map%d.csv'%i) for i in range(2)]) if f=='maps' and not Path('maps.csv').exists() else pd.read_csv(f+'.csv')).set_index('file').loc[d.shortname]
 a.index=d.date
 return a
spat=get('spatial'); im=get('maps')
spat.insert(0,'center',d.on.values)
dates=np.array(d.date)
def group(tag,mask):
 a=spat[mask].clip(-4,4).groupby(level=0).mean()
 b=a.mean().where(a.count()>=.90*len(a))
 w=im[mask].clip(-4,4).groupby(level=0).mean()
 m=w.mean().where(w.count()>=.90*len(w)).to_numpy().reshape(41,41)
 j,i=np.unravel_index(np.nanargmax(m),m.shape)
 vals=dict(test=tag,frames=int(mask.sum()),nights=len(a),night_positive=int((a.center>0).sum()),clipped_mean=b.center,controls=int(b.iloc[1:].count()),exceed=int((b.iloc[1:]>=b.center).sum()),max_control=b.iloc[1:].max(),east=(20-i)*.25,north=(20-j)*.25,ap_mean=d[mask].groupby('date').aperture.apply(lambda q:q.clip(-4,4).mean()).mean(),repeat=d[mask].groupby('date').all_fit.apply(lambda q:q.clip(-4,4).mean()).mean())
 return vals
def go():
 checks=[('all',dates!=''),('early',dates<'2013'),('late',dates>='2013')]
 for yr in sorted(set(d.date.str[:4])):
  checks+=[('omit '+yr,~d.date.str.startswith(yr)),(yr,d.date.str.startswith(yr))]
 for f in 'griz':
  checks.append((f,d['filter']==f))
 res=pd.DataFrame([group(k,np.asarray(m))for k,m in checks if np.any(m)])
 print(res.round(3).to_string(index=False))
 res.to_csv('summary.csv',index=False)
 print(d.nlargest(9,'on')[['date','mid','filter','on','aperture','all_fit']].round(3).to_string(index=False))
if __name__=='__main__':go()
