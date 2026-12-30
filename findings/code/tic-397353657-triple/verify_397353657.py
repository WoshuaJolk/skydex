"""Verify the release offline without repeating MCMC."""
import sys,os,json,hashlib,re
from pathlib import Path
sys.dont_write_bytecode=True
if not __debug__:raise RuntimeError('Run without optimization')
root=Path(__file__).resolve().parent
base=root/'zenodo' if (root/'zenodo').is_dir() else root
os.chdir(base)
sys.path.insert(0,str(base))
import numpy as np,pandas as pd
from PIL import Image
from audit import audit,f
slug='tic-397353657-triple'
sky=base.name==slug
assets=base.parents[1]/'assets'/slug if sky else base
summary=base.parents[1]/(slug+'.md') if sky else base/'summary.md'
def check(a,b):
 if isinstance(a,dict):
  assert a.keys()==b.keys()
  for k in a:check(a[k],b[k])
 elif isinstance(a,(list,tuple)):
  assert len(a)==len(b)
  for x,y in zip(a,b):check(x,y)
 else:np.testing.assert_allclose(a,b,atol=2e-5,rtol=2e-6)
def hygiene(p):
 if p.suffix in ('.npz','.webp'):return
 assert b'\r' not in p.read_bytes(),p.name
 s=p.read_text(encoding='utf-8-sig')
 for pattern in [r'[\w.+-]+@[\w.-]+\.[a-z]{2,}',r'(?<![a-z])[a-z]:[\\/]',r'/(?:Users|home|content|mnt)/']:
  assert not re.search(pattern,s,re.I|re.ASCII),p.name
manifest=json.loads(Path('checksums.json').read_text())
for k,digest in manifest.items():
 p=assets/k if k.endswith('.webp') else summary if k=='summary.md' else base/k
 assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,k
 hygiene(p)
for p in base.iterdir():
 if p.is_file():
  assert p.name in manifest or p.name in ('checksums.json',Path(__file__).name)
  hygiene(p)
s=summary.read_text(encoding='utf-8-sig')
if root!=base:
 for k in ['summary.md','notes.md','metadata.json',Path(__file__).name]:assert (root/k).read_bytes()==(base/k).read_bytes()
for name in ['clock','evidence','chain']:
 p=assets/(name+'.webp')
 assert p.stat().st_size<150000 and p.name in s.split('---',2)[2]
 with Image.open(p) as im:
  assert im.format=='WEBP'
  im.verify()
out,tables=audit()
check(out,json.loads(Path('results.json').read_text()))
for k,t in tables.items():
 pd.testing.assert_frame_equal(t,pd.read_csv(k+'.csv'),atol=1.e-6,rtol=1.e-9,check_dtype=False)
d=json.loads(Path('diagnostics.json').read_text())
assert not d['converged'] and len(f.obs)==63 and len(f.tg)==67 and len(tables['velocities'])==29
check(f.leverage(),d['gaia_template_leave_sector_out'])
for i,m in d['modes'].items():
 t=pd.read_csv('draws'+i+'.csv')
 check(t.lp.max(),m['MAP_logp'])
 assert not m['converged']
 for value in [f"{m['MAP_logp']:.2f}",f"{m['quantiles']['50']['P_out']:.0f}",f"{out['mode'+i]['logL']:.2f}",f"{out['rv'+i][2]:.2f}"]:
  assert value in s,value
 if not sky:
  with np.load('chain.npz') as a:
   c=a['chain'][int(i)];l=a['logp'][int(i)]
   assert c.shape==(2300,48,20) and int(a['thin'])==5
   if i=='1':assert round(100*np.mean(c[766:,:,4]>=5400),1)==2.2
   z=f.summarize(c,l,m['acceptance'],5)
   for k in ['MAP','MAP_logp','quantiles','split_rhat','tau_steps','converged']:check(z[k],m[k])
   b=np.c_[c[766:].reshape(-1,20),l[766:].ravel()]
   check(t.values,b[np.unique(np.r_[np.arange(0,len(b),79),b[:,-1].argmax()])])
 print('Mode',i,'lnL %.2f posterior %.2f period %.0f RV chi2 %.2f'%(out['mode'+i]['logL'],m['MAP_logp'],m['quantiles']['50']['P_out'],out['rv'+i][2]))
for row in tables['forecast'].iloc[[0,133,265]].itertuples():
 for x in [row.linear,row.mode0,row.mode1]:assert f'{x:.6f}' in s
for x in [out['holdout']['delta_chi2_train'],out['holdout']['linear_test_rms_min'],out['holdout']['delay_test_rms_min'],d['gaia_template_leave_sector_out']['43']['delta_chi2_train']]:
 assert f'{x:.2f}' in s
print('PASS', 'compact' if sky else 'full',len(tables['forecast']),'primary forecasts')
