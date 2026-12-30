# plot points: orbit fitted to the paper's speeds, HARPS run means, early CORALIE season means (placed at the level that suits the orbit best)
import csv,numpy as np
from fit import *
I,t,v,e,fw,S=load(PAP); ins=[i for i in ALL if i in set(I)]; L,b,cv,th=best(I,t,v-23180,e,design(I,t,wave(t,4650),ins),ins,tie=False); c=b[-2:]; f=lambda x:np.array(wave(x,4650)).T@c; yr=lambda x:2017.5+x/365.25
def out(n,R): w=csv.writer(open(n,'w'),lineterminator='\n'); w.writerow(('year','speed_ms')); w.writerows([(round(a,2),round(b,1)) for a,b in R])
g=np.arange(1998.5,2025.1,.5); out('p_orbit.csv',zip(g,f((g-2017.5)*365.25)))
def groups(t,v,gap): r=np.r_[0,np.cumsum(np.diff(t)>gap)]; return [(yr(t[r==i].mean()),v[r==i].mean()) for i in range(r.max()+1)]
R=[]
for i in('H03','H15'): m=I==i; R+=groups(t[m],v[m]-23180-b[ins.index(i)],20)
out('p_harps.csv',R)
I2,t2,v2,e2,_,_=load(('C98',)); r=np.r_[0,np.cumsum(np.diff(t2)>120)]; tt=np.array([t2[r==i].mean() for i in range(r.max()+1)]); vv=np.array([v2[r==i].mean() for i in range(r.max()+1)]); n=np.bincount(r); z=np.average(vv-f(tt),weights=n); out('p_early.csv',zip(yr(tt),vv-z)); print(list(zip(yr(tt).round(2),n,(vv-z).round(1),f(tt).round(1)))); print([(round(a,2),round(b,1)) for a,b in R])
