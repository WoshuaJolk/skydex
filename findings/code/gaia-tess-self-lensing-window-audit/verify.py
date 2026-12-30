"""Offline reconstruction of forecast classifications, uncertainty propagation and controls."""
import pandas as pd,numpy as np,glob
from scipy.special import ndtr
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
def sourcedata():
 d=pd.read_csv('orbits.csv')
 d['correlations']=d.correlations.apply(lambda x:np.fromstring(x,sep=' '))
 return pd.read_csv('forecasts.csv'),d

names=['period','eccentricity','arg_periastron','t_periastron']
def covariance(row):
 k=len(row.correlations)
 if row.solution_type=='SB1': idx=[1,3,4,5]; n=6
 elif row.solution_type=='AstroSpectroSB1': idx=[12,11,6,13]; n=14
 else:raise ValueError
 mat=np.eye(n);mat[np.tril_indices(n,-1)]=row.correlations
 mat=mat+mat.T-np.eye(n)
 std=np.array([row[x+'_error'] for x in names])
 return mat[np.ix_(idx,idx)]*np.outer(std,std)
def T(param,theta=90):
 p,e,w,tp=param
 nu=np.radians(theta-w)
 E=np.arctan2(np.sqrt(1-e*e)*np.sin(nu),e+np.cos(nu))
 m=(E-e*np.sin(E))/(2*np.pi)
 return 936.875+tp+p*(m%1)
def gradient(a,k):
 d=[]
 for i in range(4):
  step=np.eye(4)[i]*1e-6
  d.append((T(a+step)-T(a-step))/(2e-6))
 d[0]+=k;return np.array(d)
def details(rows,d):
 m=rows.merge(d,on=['source_id','solution_type'],how='left');assert len(m)==len(rows)
 out=[]
 for _,r in m.iterrows():
  a=r[names].to_numpy(float);p=a[0];tc=T(a,r.branch)
  k=round((r.btjd-tc)/p)
  pred=tc+k*p
  if r.solution_type!='Orbital':
   cov=np.nan_to_num(covariance(r))
   if r.subtype=='Circular':
    cov[[1,2],:]=0;cov[:,[1,2]]=0
   if r.branch==90:
    grad=gradient(a,k);sig=np.sqrt(grad@cov@grad)
    contrib=np.abs(grad)*np.sqrt(cov.diagonal())
    low=np.maximum(0,2*contrib.max()-contrib.sum()); high=contrib.sum()
   else:sig=low=high=np.nan
   label='front' if r.branch==90 else 'behind'
  else:sig=low=high=np.nan;label='unsigned'
  out.append([k,pred,(pred-r.btjd)*86400,label,24*sig,24*low,24*high])
 a=pd.DataFrame(out,columns=['cycle','pred','ds','label','sigma_hr','low_hr','high_hr'])
 df=pd.concat([rows,a],axis=1)
 df['ratio']=df.sigma_hr/df.duration_hr
 df['key']=df.source_id.astype(str)+'_'+df.cycle.astype(str)+'_'+df.branch.astype(str)
 return df
def nonlinear(row,cycles):
 # Contrast standard errors with sampling in the published coordinate system.
 seed=int(row.source_id)%2**32
 rng=np.random.default_rng(seed)
 a=row[names].to_numpy(float);q=np.nan_to_num(covariance(row))
 if row.subtype=='Circular':q[[1,2],:]=0;q[:,[1,2]]=0
 assert np.linalg.eigvalsh(q).min()>-1e-10
 draws=rng.multivariate_normal(a,q,16000)
 ok=(draws[:,1]>=0)&(draws[:,1]<1)&(draws[:,0]>0)
 draws=draws[ok].T
 times=T(draws);t0=T(a)
 # Unwrap crossings near mean anomaly zero using each draw's own period.
 times=times+np.round((t0-times)/draws[0])*draws[0]
 shifts=times[None,:]-t0+cycles[:,None]*(draws[0][None,:]-a[0])
 w=np.quantile(shifts,[.16,.84],axis=1)
 return 12*(w[1]-w[0]),ok.mean()
def projected(r,n=0):
 k=r.semi_amplitude_primary-n*r.semi_amplitude_primary_error
 e=r.eccentricity+n*r.eccentricity_error
 p=r.period-n*r.period_error
 tilt=max(0,abs(90-r.inclination)-n*r.inclination_error)
 return k*p*86400*np.sqrt(1-e*e)*(1-e)*np.tan(np.radians(tilt))/(2*np.pi*695700)
def analyze():
 a,d=sourcedata();df=details(a,d)
 assert abs(df.ds).max()<5
 assert df.label.value_counts().to_dict()=={'front':687,'behind':396,'unsigned':163}
 t=df.query('label=="front"').drop_duplicates('key').copy()
 assert len(t)==667
 for _,r in d.iterrows():
  m=(t.source_id==r.source_id)&(t.solution_type==r.solution_type)
  if m.any():
   sig,keep=nonlinear(r,t.loc[m,'cycle'].values)
   t.loc[m,'nonlinear_hr']=sig;t.loc[m,'fraction_kept']=keep
 print('Median sigma (hours)',t.sigma_hr.median(),'median width ratio',t.ratio.median())
 for x in ['sigma_hr','low_hr','nonlinear_hr']:
  print(x,'longer than a pulse',sum(t[x]>t.duration_hr),'minimum ratio',min(t[x]/t.duration_hr))
 print('Largest absolute fractional width difference in the nonlinear test',abs(t.nonlinear_hr/t.sigma_hr-1).max())
 print('Unique stars',t.tic.nunique(),'rows longer than a day',(t.sigma_hr>24).sum())
 assert len(t.query('ratio>1'))==657 and set(t.query('ratio<=1').tic)=={180625528}
 # Compute as a control the effect of keeping B for duplicate durations.
 print('Retaining B on duplicate events',sum(df.query("label=='front'").drop_duplicates('key',keep='last').ratio>1))
 r=d.query('source_id==1522897482203494784').iloc[0]
 print('Projected lower bound (solar radii)',projected(r),'3-error corner',projected(r,3))
 assert projected(r)/.68467>9.7 and projected(r,3)/(2*.68467)>4
 print('Pulse widths min and max', t.duration_hr.min(),t.duration_hr.max())
 ctrl=pd.read_csv('search.csv')
 for group,g in ctrl.groupby('group'):
  cand=(g.peak_snr>6)&(g.usable_cycles>=3)&(g.n_positive>.75*g.usable_cycles)&(g.odd_ppm>0)&(g.even_ppm>0)&(g.min_leaveone_ppm>0)&(g.peak_snr>-g.dip_snr)
  print(group,len(g),'files',g.n_files.sum(),'cadences',g.n_cadences.sum(),'covered',sum(g.n_cadences>0),'passing initial tests',g[cand].tic.tolist())
  if group=='long':
   for x in ['1000','5000']:print(x,'ppm recovery',g['rec'+x].sum(),'/',g['used'+x].sum())
 assert set(ctrl.tic).issuperset(set(a.tic))
 for tic in [382044802,272090787]:
  u=ctrl[ctrl.tic==tic].iloc[0]
  v=pd.read_csv('cycles.csv').query('tic==@tic')
  assert int(u.n_positive)==(v.contrast_ppm>0).sum() and len(v)==u.usable_cycles
  orbit=d.query('source_id==4763604543604790272') if tic==382044802 else d.query("source_id==5213080743808714112 and solution_type=='SB1'")
  z=orbit.iloc[0];p=u.period;t0=u.peak_time+round((2500-u.peak_time)/p)*p
  offsets=[((t0-T(z[names].to_numpy(float),ang)+z.period/2)%z.period-z.period/2) for ang in (90,270)]
  print(tic,'positive cycles',int(u.n_positive),'/',int(u.usable_cycles),'peak ppm',u.peak_ppm,'offsets d at BTJD near 2500',offsets)
  if tic==382044802:assert abs(offsets[0])<.06 and abs(offsets[1])>10
 # Matching via branch is essential for pairs sharing the same cycle.
 m=df.merge(t[['key','nonlinear_hr','fraction_kept']],on='key',how='left')
 m['duplicate']=m.duplicated('key');m.drop(columns=['key']).to_csv('tested.csv',index=False,float_format='%.12g')
 assert set(t.query('nonlinear_hr <= duration_hr').tic)=={180625528}
 chart=pd.DataFrame({'day':t.pred-4406.5,'tic':t.tic,'hip':t.ratio.where(t.tic.eq(180625528)),'other':t.ratio.where(t.tic.ne(180625528)),'duration':np.ones(len(t))})
 chart.to_csv('timing.csv',index=False,float_format='%.9g')
 manifest=pd.read_csv('qlp.csv')
 assert len(manifest)==616 and manifest['file'].nunique()==616
 assert set(ctrl.tic)==set(a.tic)|set(pd.read_csv('long.csv').tic)|{382044802,272090787}
 # A simple geometry lower bound for every joint spectroscopic-astrometric target.
 bright=pd.read_csv('radii.csv')
 results=[]
 for _,r in d.query('solution_type=="AstroSpectroSB1"').iterrows():
  match=bright[bright.source_id==r.source_id]
  if not len(match): continue
  row=match.iloc[0]
  results.append([int(row.tic_id),row.r_star_rsun,projected(r),projected(r,3),projected(r)/row.r_star_rsun])
 pd.DataFrame(results,columns=['tic','radius_B','min_Rsun','min_Rsun_3err','min_ratio']).to_csv('geometry.csv',index=False,float_format='%.8g')
 return t
if __name__=='__main__':analyze()
