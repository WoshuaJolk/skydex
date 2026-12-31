# download observations from the Minor Planet Center (one compact file per object); usage: p1_obs.py OUTDIR id id ...
import urllib.request,json,sys,os
from concurrent.futures import ThreadPoolExecutor as T
def one(k):
    out=f'{sys.argv[1]}/{k}.json'
    if os.path.exists(out): return k,'have'
    q=json.dumps({'desigs':[k],'output_format':['ADES_DF']}).encode()
    r=urllib.request.Request('https://data.minorplanetcenter.net/api/get-obs',data=q,headers={'Content-Type':'application/json','User-Agent':'python-research-script'},method='GET')
    try: d=json.loads(urllib.request.urlopen(r,timeout=100).read())[0]['ADES_DF']
    except Exception as x: return k,'ERR',str(x)
    F=('obstime','ra','dec','stn','astcat','mode','rmsra','rmsdec','precra','precdec','prectime','Obstype','pos1','pos2','pos3','sys','ctr','deprecated','delay','doppler','notes')
    json.dump([[o.get(f) for f in F] for o in d],open(out,'w'));return k,len(d)
if __name__=='__main__':
    os.makedirs(sys.argv[1],exist_ok=True)
    with T(4) as p:
        for r in p.map(one,sys.argv[2:]): print(*r,flush=True)
