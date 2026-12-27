"""Recheck fits, positions and leave-one-group-out orbital solutions. Requires the JPL kernels."""
from replace import *
def check():
 entries=json.load(open('states.json'));x={o['name']:np.array(o['x']) for o in entries}
 for key,u in x.items():
  obs=fit.read(key);obj=fit.fit(u,obs)
  print(key,'used',obj['use'].sum(),'of',len(obs),'RMS',round(obj['rms'],5),flush=True)
 models=[];t=[];data=table('image-inputs.csv')
 for r in data:
  for q in [-1,0,1]:
   t.append((point(float(r['mjd'])+q*float(r['seconds'])/172800,r['site']),r,q))
 t.sort(key=lambda a:a[0]['t'])
 a,b,d=fit.sky(x['2025 PT25'],[o[0] for o in t])
 err=[]
 for j,(_,r,delta) in enumerate(t):
  if delta==0:err.append(np.hypot(a[0,j]-float(r['ra']),b[0,j]-float(r['dec']))*3600)
 print('Maximum archive prediction difference (arcsec)',max(err),flush=True)
 pair=['Alemran','2019 SR228']
 for s,k in zip(pair,['alemran','sr228']):
  j=json.load(open('jpl-'+k+'.json'))['orbit'];assert float(j['epoch'])==2461200.5
  e={v['name']:float(v['value']) for v in j['elements']}
  u=fit.el2state(*(e[t] for t in ['a','e','i','om','w','ma']))
  obs=fit.read(s);train=[o for o in obs if o['line'][15:19]<'2026'];hold=[o for o in obs if o['line'][15:19]=='2026']
  v=fit.fit(x[s],train)['x']
  print(s,'2026 test',len(hold),'RMS',rms(residual(v,hold)),flush=True)
  m=fit.fit(x[s],[o for o in obs if o['code']!='C57'])['x'] if k=='alemran' else x[s]
  models.append([x[s],u,v,m])
 for step in (4,2):
  Y=run(np.reshape(np.array(models).transpose(1,0,2),(8,6)),np.zeros(8),[(i,i+1) for i in range(0,8,2)],18000,dt=step,nb=720,outdt=1500)
  print('Alemran baseline, JPL, pre-2026, no C57',step,Y['t'],Y['d'],Y['v'],flush=True)
 for primary,name,yrs in [('Alemran','2019 SR228',35000),('2000 QV28','2025 PT25',15000)]:
  obs=fit.read(name);X=[x[primary]];keys=list(dict.fromkeys(o['night'] for o in obs))
  for key in keys:
   X.append(fit.fit(x[name],[o for o in obs if o['night']!=key],it=14)['x'])
  Y=run(X,np.zeros(len(X)),[(0,i) for i in range(1,len(X))],yrs,dt=4,nb=yrs//25,outdt=yrs/10)
  print(name,'omission passes',sum((Y['d']<7000)&(Y['v']<=.25)),len(keys),'encounters',Y['t'],flush=True)
if __name__=='__main__':
 os.chdir(Path(__file__).resolve().parent)
 check()
