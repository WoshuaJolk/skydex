"""Rebuild everything in an output directory. Optional web download of public data."""
import argparse, os, json, time, re, hashlib
from pathlib import Path
from urllib.parse import urlencode,urljoin
from concurrent.futures import ThreadPoolExecutor
from catalog import build
from radio import process
from images import build as make_images
import requests
here=Path(__file__).resolve().parent
def hms(t):
    t=round(abs(t)*3600)
    return '%02d %02d %02d'%(t//3600,t//60%60,t%60)
def acquire(item):
    target,ra,dec=item
    if target.exists(): return
    args=dict(ra=ra,dec=dec,datasource='hipass',xaxis='Velo',lo='-1281',hi='12741',plotstyle='curve',smooth='off')
    url='https://www.atnf.csiro.au/cgi-bin/multi/release/plotspectrum.cgi?'+urlencode(args)
    r=requests.get(url,timeout=60)
    r.raise_for_status()
    links=[urljoin(r.url,f) for f in re.findall('href="([^"]*download.cgi[^"]*type=fits)"',r.text)]
    assert len(links)==1 and links[0].startswith('https://www.atnf.csiro.au/')
    r=requests.get(links[0],timeout=60)
    r.raise_for_status()
    assert r.content.startswith(b'SIMPLE') and len(r.content)<120000
    target.write_bytes(r.content)
    time.sleep(1)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('cache',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--fetch',action='store_true',help='Download missing public files')
    a=parser.parse_args()
    path=a.cache; out=a.output
    assert out.resolve()!=here and out.resolve()!=path.resolve()
    (path/'radio').mkdir(exist_ok=True,parents=True)
    out.mkdir(exist_ok=True,parents=True)
    for name,details in json.loads((here/'sources.json').read_text()).items():
        p=path/name
        if a.fetch and not p.exists():
            reply=requests.get(details['url'],timeout=120)
            reply.raise_for_status()
            p.write_bytes(reply.content)
            time.sleep(1)
        if hashlib.sha256(p.read_bytes()).hexdigest()!=details['sha256']:
            print(name,'source bytes changed. Check dynamic headers, ordering and archive revisions.')
    sample=build(path,out)
    assert len(sample)==36
    if a.fetch:
        jobs=[(path/'radio'/(r['name'].split()[1]+str(k)+'.fits'),hms(float(r['ra'])/15),'-'+hms(float(r['dec'])+k*.75)) for k in [0,1,-1] for r in sample]
        with ThreadPoolExecutor(2) as pool:list(pool.map(acquire,jobs))
    process(path,out,sample)
    make_images(path,out/'images')
    diff=[p.name for p in here.glob('*.csv') if not (out/p.name).exists() or p.read_bytes()!=(out/p.name).read_bytes()]
    if diff:raise SystemExit('Check differences in '+str(diff))
    print('All published CSV tables reproduced.')
if __name__=='__main__':main()
