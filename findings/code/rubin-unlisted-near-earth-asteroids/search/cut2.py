# small picture check: 10 cutouts each for four objects, stacked on the object
import pandas as pd,numpy as np,requests,concurrent.futures as cf,json
from linkall import loadn
f=pd.read_pickle('fast4.pkl'); J=[]
for ob in (157,38,16,13):
    D=pd.concat([loadn(r.night).query('measurement_id in @r.ids') for _,r in f[f.obj==ob].iterrows()]).drop_duplicates('visit').sort_values('snr',ascending=False).head(60).sort_values('mjd'); D=D.iloc[np.linspace(0,len(D)-1,10).astype(int)]; J+=[(ob,m) for m in D.measurement_id]
def g(a):
    ob,m=a
    for k in range(2):
        try:
            r=requests.get('https://api.lsst.fink-portal.org/api/v1/cutouts',params={'diaSourceId':str(m),'kind':'All','output-format':'array'},timeout=50); j=r.json(); j=j[0] if isinstance(j,list) else j; return ob,m,{k:np.array(v,float) for k,v in j.items() if isinstance(v,list)}
        except Exception as e: err=str(e)[:80]
    return ob,m,err
with cf.ThreadPoolExecutor(2) as ex: R=list(ex.map(g,J))
import pickle; pickle.dump(R,open('cut/arr.pkl','wb')); print(len(R),[type(x[2]).__name__ for x in R].count('dict')); x=[x for x in R if isinstance(x[2],dict)][:1]; print([(k,v.shape) for k,v in x[0][2].items()] if x else R[0])
