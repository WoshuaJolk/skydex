"""Reproduce the 2026-12-26 NGC 0857 independent plate and morphology checks.
Public FITS files are fetched on demand; frozen catalog responses are archived separately.
"""
import argparse,csv,hashlib,json,subprocess,sys,urllib.request
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--cache-dir',type=Path,required=True);a=p.parse_args()
work=a.cache_dir.resolve();work.mkdir(parents=True,exist_ok=True)
with (HERE/'morphology-inputs.tsv').open() as f:
 for row in csv.DictReader(f,delimiter='\t'):
  target=work/row['filename']
  if not target.exists():
   with urllib.request.urlopen(row['url'],timeout=90) as r:data=r.read()
   target.write_bytes(data)
  if hashlib.sha256(target.read_bytes()).hexdigest()!=row['sha256']:
   raise RuntimeError('Input hash mismatch: '+target.name)
for script in ['dss_check.py','morphology.py']:
 subprocess.run([sys.executable,str(HERE/script)],cwd=work,check=True)
# Compare numerical reported metrics with finite tolerance, not image bytes.
orig=json.loads((HERE/'dss-results.json').read_text());new=json.loads((work/'dss-results.json').read_text())
assert len(orig)==len(new)==2
for a,b in zip(orig,new):
 assert a['star_mask_arcsec']==b['star_mask_arcsec']
 for k in a['regions']:
  for metric in ['ratio','median','mean']:
   assert np.isclose(a['regions'][k][metric],b['regions'][k][metric],rtol=1e-8,atol=1e-8),(k,metric)
orig=json.loads((HERE/'morphology-results.json').read_text());new=json.loads((work/'morphology-results.json').read_text())
assert len(orig)==len(new)==3
for a,b in zip(orig,new):
 assert a['file']==b['file'];assert a['valid_bins']==b['valid_bins']
 for bg in a['fits']:
  for m in a['fits'][bg]:
   assert np.isclose(a['fits'][bg][m]['heldout_rmse_norm'],b['fits'][bg][m]['heldout_rmse_norm'],rtol=.001,atol=1e-5),(a['file'],bg,m)
print('PASS: independent plate and blocked model comparison match frozen metrics.')
