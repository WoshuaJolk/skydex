"""Star and field stars in ZTF images, by year (all measured the same way, no alerts used)"""
import json,numpy as np
O=[o for o in json.load(open('two_oph.json')) if o['b']=='zr'];ids=[k for k in {k for x in O for k in x['ref']} if sum(k in x['ref'] for x in O)>.6*len(O)];med={k:np.median([x['ref'][k] for x in O if k in x['ref']]) for k in ids}
for x in O:x['s']=np.median([x['ref'][k]/med[k] for k in ids if k in x['ref']]);x['y']=2000+(x['mjd']-51544.5)/365.25
N=np.median([x['one']/x['s'] for x in O if 2021<x['y']<2023]);Y=sorted({int(x['y']) for x in O});print(len(O),'r images')
C={}
for x in O:
    for k,v in x['ref'].items():C.setdefault(k,[]).append((int(x['y']),v/x['s']))
C={k:v for k,v in C.items() if len(v)>.7*len(O)}
for y in Y:
    q=[x['one']/x['s']/N for x in O if int(x['y'])==y];c=[np.median([a[1] for a in v if a[0]==y])/np.median([a[1] for a in v]) for v in C.values() if any(a[0]==y for a in v)];print(y,'images',len(q),'star %.3f +- %.3f'%(np.median(q),1.25*np.std(q)/len(q)**.5),'| %d field stars: median %.3f, 16-84%% %.3f to %.3f'%(len(c),np.median(c),*np.percentile(c,[16,84])))
for x in sorted(O,key=lambda x:x['mjd']):
    if x['y']<2021:print('  %.1f %.3f %.3f'%(x['mjd'],x['y'],x['one']/x['s']/N),end=';')
json.dump([[round(x['y'],3),round(x['one']/x['s']/N,3)] for x in O],open('img.json','w'))
