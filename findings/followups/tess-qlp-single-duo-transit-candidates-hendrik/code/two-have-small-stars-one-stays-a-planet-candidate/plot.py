import json,numpy as np
from rvfit import rv
o={}
d=rv('2813440493572665088');d=d[d.rv_validity_flag];P=36.27487;o['v4']=sorted([[round(((a-2825.6207)/P)%1,3),round(b+11.3,1)] for a,b in zip(d.t,d.v)])
d=rv('1768638601593132032');P=20.37054;o['v6']=sorted([[round(((a-2799.6257)/P)%1,3),round(b+19.9,1)] for a,b in zip(d.t,d.v)])
json.dump(o,open('plot.json','w'))
