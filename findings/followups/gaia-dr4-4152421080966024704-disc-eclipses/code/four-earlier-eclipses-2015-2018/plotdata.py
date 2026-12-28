import pandas as pd,json,numpy as np
n=pd.read_csv('nights.csv');n=n[abs(n.dt)<16];J={}
for k,c in(('2015',[-4]),('2016',[-3]),('2017',[-2]),('2018',[-1]),('late',[0,1,2,3])):
    x=n[n.cyc.isin(c)&(n.e<.13)];J[k]=[[round(a,2),round(b,3)] for a,b in zip(x.dt,x.rel)]
    if k!='late':print(k,[(round(a,1),b,round(r,2),round(e,2)) for a,b,r,e in zip(x.dt,x.band,x.rel,x.e)])
json.dump(J,open('plot.json','w'));l=n[n.cyc.between(0,3)]
for a,b in((-7,-6),(-6,-4.5),(-4,-2),(-2,1),(1,2.2),(3,4.8),(5.5,7.5)):
    x=l[(l.dt>=a)&(l.dt<b)];print(a,b,'2019-2022 light',round(np.average(x.rel,weights=1/x.e**2),2),len(x))
