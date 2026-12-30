"""LAMOST spectra: giants like the target (LAMOST temperature, gravity, metals) and F dwarfs"""
import csv,os,requests
from concurrent.futures import ThreadPoolExecutor
os.makedirs('lam',exist_ok=True)
def rd(f):return [[x.strip() for x in l.rstrip('\n').split('\t')] for l in open(f) if l[:1] in ' 0123456789' and l.split('\t')[0].strip().isdigit()]
g=sorted(rd('like.tsv'),key=lambda r:-float(r[5] or 0))[:80];f=sorted(rd('fstars.tsv'),key=lambda r:-float(r[5] or 0))[:12]
def get(o):
    p=f'lam/{o}.fits.gz'
    for _ in range(3):
        if os.path.exists(p) and open(p,'rb').read(2)==b'\x1f\x8b':return 1
        try:open(p,'wb').write(requests.get(f'https://www.lamost.org/dr7/v2.0/spectrum/fits/{o}',timeout=40).content)
        except Exception:pass
    return 0
for n,s in(('giants',g),('fdwarfs',f)):
    with ThreadPoolExecutor(6) as t:ok=list(t.map(get,[r[0] for r in s]))
    csv.writer(open(n+'.csv','w')).writerows([('obsid','teff','logg','feh','snrg','snru','rv')]+[r[:7] for r,k in zip(s,ok) if k]);print(n,len(s),sum(ok))
