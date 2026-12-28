from joint import *
o={}
D=data(1.6)
for s,w,t,v,e,x in D:
    c=(TM if w==1 else TS)+round((t.mean()-(TM if w==1 else TS))/P)*P;h=(t-c)*24;k=abs(h)<8;st=2 if x<.012 else 1
    o[f'{w}_{s}']=[[round(float(a),2),round(float(b),4)] for a,b in zip(h[k][::st],v[k][::st])]
import json;json.dump(o,open('plot.json','w'));print({k:len(v) for k,v in o.items()})
