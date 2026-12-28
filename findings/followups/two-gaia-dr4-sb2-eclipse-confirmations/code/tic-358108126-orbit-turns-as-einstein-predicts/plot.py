import json
from ctl import gaps
from apsid import *
from ctl import sl
o={}
for ap,k in((1.6,'small'),(2.6,'large')):
    s,t,y,e=gaps(D[(D.err_min<3)&(D.aperture==ap)]).T;b,_=sl(t,y,e);w=e**-2;y=y-((w*(y-b*t)).sum()/w.sum());T=t*365.25+2700;o[k]=[[round(yr(a),3),round(c,2)] for a,c in zip(T,y)];print(k,[(int(q),round(c,2),round(f,2)) for q,c,f in zip(s,y,e)])
x=np.linspace(2018.5,2026.1,20);o['ein']=[[round(float(a),2),round(float(-.232*(a-yr(2700))),3)] for a in x];json.dump(o,open('plot.json','w'))
