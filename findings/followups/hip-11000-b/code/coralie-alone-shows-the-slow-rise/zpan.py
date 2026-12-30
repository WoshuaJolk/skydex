# usual jumps between the three CORALIE periods, from quiet K stars; also a slow change inside the newest period
import csv,sys,numpy as np
D={}
for r in csv.reader(open('zp.csv')): D.setdefault(r[0],[]).append([float(x) for x in r[1:7]])
mad=lambda x:1.4826*np.median(abs(x-np.median(x)))
def jumps(cut=20,nm=3,widthlim=None):
    O={'98-07':[],'07-14':[],'98-14':[]}
    for n,v in D.items():
        a=np.array(v); k=np.digitize(a[:,0],[2454272,2456975]); g=[a[k==i] for i in range(3)]
        q=[len(x)>=nm and mad(x[:,2])<cut for x in g]; m=[np.median(x[:,2]) if len(x) else 0 for x in g]; e=[max(mad(x[:,2]),4)*1.25/len(x)**.5 if len(x) else 0 for x in g]; y=[np.median(x[:,0])/365.25 if len(x) else 0 for x in g]
        if widthlim and not widthlim[0]<np.median(a[:,4])<widthlim[1]: continue
        for name,i,j in(('98-07',0,1),('07-14',1,2),('98-14',0,2)):
            if q[i] and q[j]: O[name].append((n,m[j]-m[i],np.hypot(e[i],e[j]),y[j]-y[i]))
    return O
if __name__=='__main__':
    for cut in(10,15,20,30):
        for k,x in jumps(cut).items(): j=np.array([z[1] for z in x]); print('scatter<%d %s: %d stars median %.1f spread %.1f error of median %.1f; 16-84%% %.0f to %.0f'%(cut,k,len(j),np.median(j),mad(j),1.25*mad(j)/len(j)**.5,*np.percentile(j,[16,84])))
    for lo,hi in((7.5,8.4),(8.4,8.8),(8.8,9.6)):
        for k,x in jumps(20,3,(lo,hi)).items(): j=np.array([z[1] for z in x]); print('width %.1f-%.1f %s: %d median %.1f spread %.1f'%(lo,hi,k,len(j),np.median(j),mad(j)))
    # year by year in the newest period
    Y=[]
    for n,v in D.items():
        a=np.array(v); a=a[a[:,0]>2456975]; y=2000+(a[:,0]-2451545)/365.25
        if len(a)<6 or mad(a[:,2])>12: continue
        r=a[:,2]-np.median(a[:,2]); Y+=[(p,q) for p,q in zip(y,r)]
    Y=np.array(Y)
    for y in range(2015,2025): m=(Y[:,0]>=y)&(Y[:,0]<y+1); print(y,m.sum(),'median %.1f +- %.1f'%(np.median(Y[m,1]),1.25*mad(Y[m,1])/m.sum()**.5))
