"""Recompute colour amplitudes and phases. Python 3, NumPy, Astropy, SciPy."""
import json,csv,numpy as np
from pathlib import Path
from astropy.timeseries import LombScargle
from scipy.optimize import minimize_scalar
def run(d):
 settings=json.loads((d/'input.json').read_text(encoding='utf8'))
 f=settings['fold_cpd']
 rows=list(csv.DictReader(open(d/'ztf.csv')))
 def fit(b,start=0,stop=1e7,omit=(),search=True):
  a=[r for r in rows if r['band'] in b and start<=float(r['mjd'])<stop and int(float(r['mjd'])) not in omit]
  t,y,e=np.array([[r['hjd_minus_2458500'],r['mag'],r['err']] for r in a],float).T
  ids=np.array([r['oid'] for r in a])
  z=np.stack([ids==j for j in np.unique(ids)],axis=1)
  p=2*np.pi*f*t
  x=np.column_stack([z,np.cos(p),np.sin(p)])
  w=np.linalg.lstsq(x/e[:,None],-y/e,rcond=None)[0]
  v=-y-z@w[:-2]
  out=dict(n=len(t),peak_to_peak_mag=float(2*np.hypot(*w[-2:])),phase=float(np.arctan2(w[-1],w[-2])/(2*np.pi)%1))
  if b == 'g':
   keep=np.argsort(v)[6:]
   coeff=np.linalg.lstsq(x[keep]/e[keep,None],-y[keep]/e[keep],rcond=None)[0]
   out['dim_phases']=((t[np.argsort(v)[:6]]*f)%1).tolist()
   out['omit_six_dim_pp']=float(2*np.hypot(*coeff[-2:]))
   out['omit_six_dim_phase']=float(np.arctan2(coeff[-1],coeff[-2])/(2*np.pi)%1)
  if search and not start:
   de=-y-z@np.linalg.lstsq(z/e[:,None],-y/e,rcond=None)[0]
   ls=LombScargle(t,de,e);freq=np.arange(8.,24.,1/(np.ptp(t)*10))
   pow=ls.power(freq,method='fast',assume_regular_frequency=True)
   j=np.argmax(pow);step=freq[1]-freq[0]
   r=minimize_scalar(lambda h:-ls.power(freq[j]+h),bounds=(-step,step),method='bounded',options={'xatol':1e-11})
   out.update(blind_min=1440/(freq[j]+r.x),at_trial=float(ls.power(f)),blind_power=-r.fun)
  return out
 rc={b:fit(b)for b in sorted(set(x['band'] for x in rows))};rc['combined']=fit('gr')
 rc['phase_r_minus_g']=(rc['r']['phase']-rc['g']['phase']+.5)%1-.5
 rc['ratio']=rc['r']['peak_to_peak_mag']/rc['g']['peak_to_peak_mag']
 # All measurements on the busiest MJD are in r. Keep the same green reference.
 red_days={int(float(r['mjd'])) for r in rows if r['band']=='r'}
 assert not any(int(float(r['mjd']))==60496 and r['band']=='g' for r in rows)
 trimmed=fit('r',omit=(60496,))
 rc['exclude_mjd60496']=trimmed
 green=rc['g']['peak_to_peak_mag']
 trimmed['ratio_to_g']=trimmed['peak_to_peak_mag']/green
 sparse_days=sorted(red_days-{60496})
 assert len(sparse_days)==44 and trimmed['n']==52
 rc['sparse_red_split']=[]
 for days in (sparse_days[:22],sparse_days[22:]):
  part=fit('r',omit=red_days-set(days),search=False)
  part['ratio_to_full_g']=part['peak_to_peak_mag']/green
  rc['sparse_red_split'].append(part)
 assert [x['n'] for x in rc['sparse_red_split']]==[27,25]
 assert [round(x['ratio_to_full_g'],2) for x in rc['sparse_red_split']]==[2.15,1.83]
 # Check whether another day dominates the remaining measurements.
 ratios=[fit('r',omit=(60496,day),search=False)['peak_to_peak_mag']/green
         for day in sorted(red_days-{60496})]
 rc['red_leave_one_more_day_out_at_gaia_period']=dict(
  n_trials=len(ratios),min_ratio=min(ratios),max_ratio=max(ratios))

 t,y,e=np.loadtxt(d/'primary.csv',delimiter=',',skiprows=1).T
 l=LombScargle(t,y,e)
 rc['Gaia']=dict(n=len(t),power=float(l.power(f)),trial_min=1440/f)
 return rc
if __name__=='__main__': print(json.dumps(run(Path(__file__).resolve().parent),indent=2))

