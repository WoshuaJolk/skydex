"""Repeat ZTF photometry fits for one panel. See README.md for dependencies and examples."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
import time
from urllib.request import urlopen

import numpy as np

import kern
from timing import bary, quad
from verify import read

ENDPOINT = 'https://db.ztf.snad.space/api/v3/data/dr24/circle/full/json'


def photometry(folder, sid, row, fetch):
    path = folder / (sid + '.json.gz')
    if path.exists():
        return json.loads(gzip.decompress(path.read_bytes()))
    if not fetch:
        raise FileNotFoundError(f'No cache for {sid}. Use --fetch to retrieve DR24.')
    ra,dec = float(row['ra']),float(row['dec'])
    url = f'{ENDPOINT}?ra={ra:.6f}&dec={dec:.6f}&radius_arcsec=1.5'
    for attempt in range(3):
        try:
            with urlopen(url,timeout=45) as response:
                raw = response.read()
            records = json.loads(raw)
            if not isinstance(records,dict):
                raise ValueError('Invalid response')
            temp = path.with_suffix('.part')
            temp.write_bytes(gzip.compress(raw,compresslevel=3,mtime=0))
            temp.replace(path)
            return records
        except (OSError,ValueError):
            if attempt==2:
                raise
            time.sleep(30 if attempt else 10)


def measure(t):
    j,group,info,objects = t
    P = float(info['period_d'])
    ra,de = np.radians([float(info['ra']),float(info['dec'])])
    S = kern.MAXSEG
    fits = []
    for obj in objects.values():
        band = obj['meta']['filter']
        if band not in ('zg','zr') or len(obj['lc'])<80:
            continue
        a = np.array([(x['mjd'],x['mag'],x['magerr']) for x in obj['lc']],float)
        a = a[np.argsort(a[:,0],kind='stable')]
        T,_ = bary(a[:,0],ra,de)
        n = len(T)
        ot,od,oe,sf,se = (np.zeros(S) for _ in range(5))
        on,osv = np.zeros(S,np.int64),np.zeros(S,np.int64)
        st = np.zeros(24)
        harmonics = min(8 if group=='U' else 5,max(3,n//20))
        k = kern.star(T,a[:,1].copy(),a[:,2].copy(),np.zeros(n,np.int64),n,P,
                      harmonics,10,ot,od,oe,on,osv,st,sf,se,False)
        if k<4 or not st[3]<.75*st[2]:
            continue
        good = np.isfinite(oe)&(oe>0)&(oe<.05)&(np.arange(S)<k)
        fits.append((j,band[1:],P,np.where(good,ot,5500.),np.where(good,od,0.),np.where(good,oe,0.)))
    return fits


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sample',choices=['first','second'])
    parser.add_argument('cache',type=Path)
    parser.add_argument('--fetch',action='store_true',help='Fetch missing responses from public SNAD DR24')
    parser.add_argument('--row',type=int,help='Optional row number from catalog.csv')
    args=parser.parse_args()
    panel = {int(t['row']):t for t in read('catalog.csv') if t['sample']==args.sample}
    info = {int(r['row']):r for r in read('ztf-'+args.sample+'-inputs.csv')}
    if args.row is not None:
        if args.row not in panel:
            parser.error('Row is outside selected sample')
        panel = {args.row:panel[args.row]}
    args.cache.mkdir(parents=True,exist_ok=True)
    # Read locally or query by position. Keep the same release, time system and aperture.
    def one(j):
        t=panel[j]
        return j,t['group'],info[j],photometry(args.cache,t['dr4_id'],info[j],args.fetch)
    series=[]
    seen=set()
    with ThreadPoolExecutor(max_workers=4) as pool:
        for i,a in enumerate(pool.map(one,panel),1):
            retained={oid for oid,obj in a[3].items() if len(obj['lc'])>=30}
            if seen & retained:
                raise ValueError('Repeated ZTF object ID')
            seen.update(retained)
            series.append(a)
            if i%500==0:
                print(i,'targets read',flush=True)
        fits=[y for x in pool.map(measure,series) for y in x]
    results=defaultdict(list)
    if fits:
        q=quad(*(np.array([f[j] for f in fits]) for j in (3,4,5)),2017.,2027.,3.4,4)
        unit=2*np.array([f[2] for f in fits])/365.25*1e8
        rates=q[:,0]*unit
        errors=q[:,1]*unit*np.sqrt(np.maximum(q[:,2],1))
        for f,x,e in zip(fits,rates,errors):
            if np.isfinite(x) and np.isfinite(e):
                results[(f[0],f[1])].append((x,e))
    expected=defaultdict(list)
    for r in read('ztf-'+args.sample+'-fits.csv'):
        j=int(r['row'])
        if j in panel:
            expected[(j,r['band'])].append((float(r['rate']),float(r['error'])))
    # SNAD object order can vary across queries.
    keys=set(results)|set(expected)
    mismatches=[]
    for key in sorted(keys):
        a,b=sorted(results[key]),sorted(expected[key])
        if len(a)!=len(b) or not np.allclose(a,b,rtol=1e-6,atol=1e-4):
            mismatches.append(key)
    print(len(panel),'targets,',sum(map(len,results.values())),'fitted curves,',len(mismatches),'discrepant target/band combinations')
    if mismatches:
        raise SystemExit('First discrepancies: '+repr(mismatches[:20]))

if __name__=='__main__':
    main()
