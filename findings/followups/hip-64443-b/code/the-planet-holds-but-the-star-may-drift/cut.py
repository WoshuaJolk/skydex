# K2 stars: does the limit for "quiet" matter?
import csv,numpy as np
D={}
for r in csv.reader(open('k2.csv')): D.setdefault(r[0],[]).append([float(r[1]),float(r[3])])
mad=lambda x:1.4826*np.median(abs(x-np.median(x))); X=[]
for n,v in D.items():
    a=np.array(v); i=a[:,0]<2454272
    if '64443' in n or n=='HD128621' or min(i.sum(),(~i).sum())<3: continue
    X.append((np.median(a[~i,1])-np.median(a[i,1]),max(mad(a[i,1]),mad(a[~i,1])),n))
for c in(10,15,20,25,30,40):
    s=[x for x in X if x[1]<c]; j=np.array([x[0] for x in s]); print('scatter below %d: %d stars, median %.1f, spread %.1f, 62 or more: %s'%(c,len(j),np.median(j),mad(j),' '.join('%s %.0f'%(x[2],x[0]) for x in sorted(s) if x[0]>=62)))
