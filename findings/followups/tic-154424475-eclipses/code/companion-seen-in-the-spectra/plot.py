import json,numpy as np
from orb import cuts,times
_,p=times(1.6,.2);o={};a=np.r_[1,p[5:9]]
for (s,n,d,v,e),t in zip(cuts(1.6,.2),p[:5]):
    b=np.round((d-t)/.2);o[str(s)]=[[round(float(i*.2),2),round(float(v[b==i].mean()),4)] for i in np.unique(b) if (b==i).sum()>1 and abs(i*.2)<4.1]
json.dump(o,open('plot.json','w'));print({k:len(v) for k,v in o.items()})
