"""Points for the plot."""
import json;from a3test import *
tc,y,d,f=fc(q,-9000,3200);s=f&(y>1999)&(y<2031);yy,dd=y[s],d[s];e=np.arange(1999,2031,.35);D0=6.45
J={'model':[[round(a,2),round(float(dd[abs(yy-a)<.06].mean()),2)] for a in e[1:-1]],'tess':[[a,b,c] for a,b,c in zip(D.year,D.main_depth_percent,D.error_percent)]}
import re;L=[l.split() for l in open('hiptest.txt') if 'share of the 2020' in l]
J['asas']=[]
for l,c in zip(L,(2001.6,2003.9,2008.)):
    v,er=l[l.index('seen')+1].strip(',').split('+-');J['asas'].append([c,round(float(v)*D0,2),round(float(er)*D0,2)])
json.dump(J,open('plot.json','w'));print(J['asas'],J['tess'])
