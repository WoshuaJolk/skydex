# the spectrum the entry left out; and the newer speeds from the older ones
import numpy as np, fitrv as F
def pred(train,test,name):
    v,e,o,t=F.v,F.e,F.old,F.t; best=None
    from scipy.optimize import least_squares
    for ec in(.05,.3):
        for ph in np.arange(0,1,.2):
            r=least_squares(lambda x:F.lin(np.exp(x[0]),x[1],x[2],v[train],e[train],o[train],t[train])[0],[np.log(4.33),ec,ph],bounds=([np.log(3),0,-9],[np.log(6),.6,9]),x_scale=[.03,.1,.1])
            if best is None or r.cost<best.cost: best=r
    x=best.x; q=F.lin(np.exp(x[0]),x[1],x[2],v[train],e[train],o[train],t[train])[1]
    E=F.kepler(2*np.pi*((t/np.exp(x[0])-x[2])%1),x[1]); nu=np.arctan2(np.sqrt(1-x[1]**2)*np.sin(E),np.cos(E)-x[1]); m=o*q[0]+(~o)*q[1]+np.cos(nu)*q[2]+np.sin(nu)*q[3]
    print(name,'P %.2f e %.2f'%(np.exp(x[0]),x[1])); [print('   %.2f measured %.1f forecast %.1f'%(t[i]+2017.5,v[i],m[i])) for i in np.where(test)[0]]
    c=v[test]-np.average(v[~o&train],weights=1/e[~o&train]**2); print('   chi2 forecast %.1f, constant speed %.1f, points %d'%((((v-m)/e)[test]**2).sum(),((c/e[test])**2).sum(),test.sum()))
a=np.arange(len(F.t))==0; pred(~a,a,'August 2004 left out'); n=F.t+2017.5>2022; pred(~n,n,'2022 to 2025 left out')
# the fit without August 2004
def sub(k):
    from scipy.optimize import least_squares
    b=min((least_squares(lambda x:F.lin(np.exp(x[0]),x[1],x[2],F.v[k],F.e[k],F.old[k],F.t[k])[0],[np.log(4.33),.1,p],bounds=([np.log(3),0,-9],[np.log(6),.6,9]),x_scale=[.03,.1,.1]) for p in np.arange(0,1,.2)),key=lambda r:r.cost); q=F.lin(np.exp(b.x[0]),b.x[1],b.x[2],F.v[k],F.e[k],F.old[k],F.t[k])[1]; print('without August 2004: P %.3f e %.2f K %.1f chi2 %.1f for %d'%(np.exp(b.x[0]),b.x[1],np.hypot(q[2],q[3]),2*b.cost,k.sum()))
sub(~a)
