from tri import *
import json;p=np.array(json.load(open('solutions.json'))[0]['p']);ref=None
for h in(.005,.01,.02,.03,.05,.06,.08):
    t=time.time();m=[x[:4] for x in[obs(p,t0=80.,t1=4400.,h=h)]][0];dt_=time.time()-t
    if ref is None:ref=m
    k=near(T.t.values,ref[0]);k2=near(T.t.values,m[0]);a=(m[0][k2]-ref[0][k])*1440;x=T.t.values;c=np.polyfit(x,a,1);k=near(T.t.values,ref[2]);k2=near(T.t.values,m[2]);b=(m[2][k2]-ref[2][k])*1440;d=np.polyfit(x,b,1)
    print(h,'%.3fs'%dt_,'max shift main %.2f min, second %.2f; after a straight line %.3f %.3f; differential %.3f; tilt %.4f'%(abs(a).max(),abs(b).max(),abs(a-np.polyval(c,x)).max(),abs(b-np.polyval(d,x)).max(),abs(a-b).max(),abs(m[1][:1000]-ref[1][:1000]).max()))
