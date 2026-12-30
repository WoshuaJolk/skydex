import json,requests,sys,collections
from load import cat
from concurrent.futures import ThreadPoolExecutor
C=cat(); sel=['TIC 141160020.01','TIC 148835042.01','TIC 15853568.01','TIC 241175657.01','TIC 331459722.01','TIC 464308305.01','TOI-7070.01']
sel+=[c['object_name'] for c in C if c['object_name'].endswith(('.91','.92'))]
def q(c):
    r={'service':'Mast.Caom.Filtered','format':'json','pagesize':2000,'params':{'columns':'obs_id,provenance_name,sequence_number,dataURL,t_exptime,t_min','filters':[{'paramName':'target_name','values':[c['tic']]},{'paramName':'dataproduct_type','values':['timeseries']},{'paramName':'project','values':['TESS']}]}}
    for _ in range(3):
        try: return c,requests.post('https://mast.stsci.edu/api/v0/invoke',data={'request':json.dumps(r)},timeout=40).json()['data']
        except Exception as e: x=[]
    return c,x
S=list({c['tic']:c for c in C}.values())
with ThreadPoolExecutor(8) as p: R=list(p.map(q,S))
json.dump({c['object_name']:d for c,d in R},open('obsall.json','w'))
print(len(R),sum(x['provenance_name']=='QLP' for c,d in R for x in d),'no QLP:',[c['object_name'] for c,d in R if not any(x['provenance_name']=='QLP' for x in d)])
