import json,pandas as pd,numpy as np
from turn import *
o={}
for nm,k in(('','cor'),('_raw','raw')):
    D=pd.read_csv(f'times_g{nm}.csv');d=D[D.aperture==2.6];m=d[d.which==1];s=d[d.which==2];e=np.hypot(m.err_min,.03);c=np.polyfit(m.n,m.late_min,1,w=1/e) if k=='cor' else c
    o[k+'_m']=[[round(yr(t),3),round(float(y-np.polyval(c,n)),2)] for t,n,y in zip(m.t,m.n,m.late_min)];y2=s.late_min-np.polyval(c,s.n);o[k+'_s']=[[round(yr(t),3),round(float(y),2)] for t,y in zip(s.t,y2)]
S=o['cor_s'];g=einstein()*-294.14;x=np.linspace(2018.9,2027,12);b=np.mean([y-g*t for t,y in S]);o['ein']=[[round(float(a),2),round(float(b+g*a),3)] for a in x];json.dump(o,open('plot.json','w'));print(o)
