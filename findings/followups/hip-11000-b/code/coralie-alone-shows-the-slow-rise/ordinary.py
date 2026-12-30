# how often does an ordinary quiet K star show a CORALIE slope like HIP 11000? same fit (tied zero points, own free noise)
import csv,numpy as np, slope as SL, zpan
import pandas as pd
def one(v):
    a=np.array(v); a=a[np.argsort(a[:,0])]; k=np.digitize(a[:,0],[2454272,2456975]); y=2000+(a[:,0]-2451545)/365.25; T=(y,a[:,2]-np.median(a[:,2]),a[:,3],np.array(SL.I)[2+k],np.full(len(a),np.nan)); return SL.fit(T,1,True)
X=[]
for n,v in zpan.D.items():
    a=np.array(v); k=np.digitize(a[:,0],[2454272,2456975])
    if (k==0).sum()<5 or (k==2).sum()<3 or max(zpan.mad(a[k==i,2]) for i in(0,2))>20: continue
    L,q,c,nn,j=one(v); X.append((n,q[nn]/10,c[nn,nn]**.5/10,j[0]))
X.sort(key=lambda x:x[1]); s=np.array([x[1] for x in X]); e=np.array([x[2] for x in X]); print(len(X),'stars; median slope %.2f, robust spread %.2f m/s/yr, median error %.2f'%(np.median(s),zpan.mad(s),np.median(e)))
print('size 2.2 or more: %d (up %d, down %d)'%((abs(s)>=2.2).sum(),(s>=2.2).sum(),(s<=-2.2).sum())); print('steep:',' '.join('%s %.1f'%(x[0],x[1]) for x in X if abs(x[1])>=2.2))
w=np.array([x[3] for x in X]); print('extra noise: median %.1f, 13.7 or more: %d'%(np.median(w),(w>=13.7).sum()))
open('ordinary.csv','w').write('star,slope,err,noise\n'+''.join('%s,%.2f,%.2f,%.1f\n'%x for x in X))
