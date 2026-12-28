"""Rebuild the measured subset directly from query receipts and verify the FITS bytes."""
from pathlib import Path
import requests,json,hashlib,gzip
from concurrent.futures import ThreadPoolExecutor
entries=[json.loads(x) for file in ['retrieved.jsonl','science.jsonl'] for x in Path(file).read_text().splitlines()]
Path('ztf').mkdir(exist_ok=True)
def work(e):
 path=Path('ztf')/(e['key']+'.fits')
 if not path.exists():
  resp=requests.get(e['uri'],timeout=90);resp.raise_for_status()
  data=resp.content
  if data[:2]==b'\x1f\x8b':data=gzip.decompress(data)
  if hashlib.sha256(data).hexdigest()!=e['sha256']:raise ValueError(e['key'])
  path.write_bytes(data)
 assert hashlib.sha256(path.read_bytes()).hexdigest()==e['sha256']
with ThreadPoolExecutor(2) as pool:list(pool.map(work,entries))
print('Verified',len(entries),'IRSA image cutouts')
