# TESS light curves (SPOC 2 min, else TESS-SPOC) for the 21 stars
import requests,json,re,csv,os
from concurrent.futures import ThreadPoolExecutor
L=re.findall(r'^(\d{17,19}) ',open('entry.txt').read(),re.M); G={r['source_id']:r for r in csv.DictReader(open('gs.csv'))}
def tic(s):
    g=G[s]
    for _ in range(3):
        try:
            r=requests.get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',params={'-source':'IV/39/tic82','-c':f"{float(g['ra'])-float(g['pmra'])*17.5/3.6e6:.6f} {float(g['dec'])-float(g['pmdec'])*17.5/3.6e6:+.6f}",'-c.rs':6,'-out':'TIC,Tmag,GAIA'},timeout=50).text
            X=[l.split('\t') for l in r.splitlines() if l and l[0]!='#'][3:]; X=[x for x in X if x[1].strip()]; return s,min(X,key=lambda x:float(x[1]))[0].strip()
        except Exception as e: pass
    return s,None
def ls(a):
    s,t=a
    if not t: return []
    q={'service':'Mast.Caom.Filtered','format':'json','params':{'columns':'obs_id,target_name,sequence_number,t_exptime,provenance_name,dataURL,dataproduct_type','filters':[{'paramName':'target_name','values':[t]},{'paramName':'obs_collection','values':['TESS','HLSP']}]}}
    D=requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(q)},timeout=60).json()['data']; o={}
    for d in D:
        u=d['dataURL'] or ''; r=0 if d['provenance_name']=='SPOC' and u.endswith('s_lc.fits') else 1 if d['provenance_name']=='TESS-SPOC' else 2 if d['provenance_name']=='QLP' else 9
        if r<9 and u.endswith('.fits') and (d['sequence_number'] not in o or r<o[d['sequence_number']][0]): o[d['sequence_number']]=(r,u)
    return [(s,k,*v) for k,v in o.items()]
def get(a):
    s,k,r,u=a; f=f'tess/{s}_{k}_{r}.fits'
    if not os.path.exists(f):
        x=requests.get('https://mast.stsci.edu/api/v0.1/Download/file',params={'uri':u},timeout=80)
        if x.status_code==200: open(f,'wb').write(x.content)
    return os.path.exists(f)
with ThreadPoolExecutor(12) as p:
    T=list(p.map(tic,L)); print(T); F=[y for x in p.map(ls,T) for y in x]; print(len(F),'sectors',sum(p.map(get,F)),'ok'); print({s:[(k,r) for q,k,r,_ in F if q==s] for s in L})
