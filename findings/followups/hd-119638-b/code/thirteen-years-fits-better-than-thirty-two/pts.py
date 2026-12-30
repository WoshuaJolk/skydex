import csv,json,numpy as np, like as K, prof as F
O={(r[0],r[1]):r for r in json.load(open('like_clean.json'))}; 
qa,qb=[np.array(O[k][3]) for k in((13,.75),(32,.75))]; z=lambda q:F.vel(q,np.array([2012.5,2013.2])-2017.5).mean()
def off(q,m,v): r=v[m]-F.vel(q,F.tv[m]); w=1/F.e[m]**2; return (w*r).sum()/w.sum()+z(q)
h=F.ins=='H'; w=lambda n,R:csv.writer(open(n,'w'),lineterminator='\n').writerows(R)
c=off(qa,h,F.v); w('pts_h.csv',[['year','ms','err']]+[[round(t+2017.5,4),round(v-c,2),round(e,2)] for t,v,e in zip(F.tv[h],F.v[h],F.e[h])])
R=[]
for k in('COR98','COR07'):
    m=F.ins==k; c=off(qa,m,F.v); R+=[[round(t+2017.5,4),round(v-c,2),round(e,2)] for t,v,e in zip(F.tv[m],F.v[m],F.e[m])]
w('pts_c.csv',[['year','ms','err']]+R)
for q,n in((qa,'pts_13.csv'),(qb,'pts_32.csv')): t=np.arange(1999,2031.01,.1); w(n,[['year','ms']]+[[round(a,2),round(b,2)] for a,b in zip(t,F.vel(q,t-2017.5)-z(q))])
