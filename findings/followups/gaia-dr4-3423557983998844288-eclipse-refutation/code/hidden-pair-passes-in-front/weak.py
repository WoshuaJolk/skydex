"""Do the weak dips come from the target? Image of the lost light, background and quality; same for the strong dip"""
from look import *
import json;LC=json.load(open('lc.json'))
np.set_printoptions(linewidth=200,suppress=True,precision=1)
for s,tc,hw in((43,2485.88,1.2),(43,2498.51,1.5),(71,3240.80,2.),(71,3253.05,1.5),(72,3276.93,1.2)):
    t,F,b,q,x,y,pc=load(s);k=(t-tc)*24;i=abs(k)<hw;o=(abs(k)>hw+1.5)&(abs(k)<9);X=np.c_[np.ones(len(t)),k,k*k,pc-pc[o].mean(0),b-b[o].mean()];c=np.linalg.lstsq(X[o],F[o].reshape(o.sum(),-1),rcond=None)[0];D=(X[i]@c-F[i].reshape(i.sum(),-1)).mean(0).reshape(15,15);nz=(X[o]@c-F[o].reshape(o.sum(),-1)).std(0).reshape(15,15)/i.sum()**.5
    j=NB.sep.argmin();print('\nsector',s,tc,'in',i.sum(),'out',o.sum(),'target px (%.1f,%.1f)'%(x[j],y[j]),'bkg in %.0f out %.0f sd %.0f'%(b[i].mean(),b[o].mean(),b[o].std()),'flags',np.unique(q[i]),'jit in-out',(pc[i].mean(0)-pc[o].mean(0)).round(4),'peak',np.unravel_index(D.argmax(),D.shape));print(D[4:12,4:12]);
    z=np.array(LC[str(s)]);u=(z[0]-tc)*24;w=abs(u)<8;bins=np.arange(-8,8.1,1);print('light curve per hour (%):',[round(100*(z[1][w][(u[w]>=a)&(u[w]<a+1)].mean()-1),2) if ((u[w]>=a)&(u[w]<a+1)).sum()>1 else None for a in bins])
