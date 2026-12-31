"""Are the 27 dips equally deep? Fits the planet model to every dip apart and compares the scatter of the depths with the same test at other moments of the orbit (nothing but noise there). Needs only numpy and light_c17.csv."""
import numpy as np
a=np.loadtxt('light_c17.csv',delimiter=',',skiprows=1); t=a[:,0]; P,T0=2.427677,2458218.20145; k,b,ar=.0757,.191,14.9
def model(tt,P,T0,off=0.):
    s=(np.arange(15)-7)/15*.02043; out=np.zeros(len(tt))
    for x in s:
        ph=(tt+x-T0-off+P/2)%P-P/2; z=np.where(abs(ph)<P/4,np.hypot(ar*np.sin(2*np.pi*ph/P),b*np.cos(2*np.pi*ph/P)),9.); r=np.where(z<=1-k,k*k,0.); p=(z>1-k)&(z<1+k); q=z[p]
        r[p]=(k*k*np.arccos((q*q+k*k-1)/(2*q*k))+np.arccos((q*q+1-k*k)/(2*q))-.5*np.sqrt(np.clip((-q+k+1)*(q+k-1)*(q-k+1)*(q+k+1),0,None)))/np.pi
        m=np.sqrt(np.clip(1-np.minimum(z,1)**2,0,1)); out+=r*(1-.3*(1-m)-.4*(1-m)**2)/(1-.1-.4/6)
    return out/15
def depths(y,off=0.,keep=None,base=True):
    ph=(t-T0-off+P/2)%P-P/2; n=np.round((t-T0-off)/P).astype(int); M=model(t,P,T0,off); W=(abs(ph)<.35)&(np.ones(len(t),bool) if keep is None else keep); A=[]
    for i in np.unique(n):
        w=W&(n==i); o=w&(abs(ph)>.045); d=w&(M>1e-4)
        if min((o&(ph<0)).sum(),(o&(ph>0)).sum())<5 or d.sum()<2: continue
        p=np.polyfit(ph[o],y[o],1) if base else [0,np.median(y[o])]; q=y-np.polyval(p,ph); s=1.4826*np.median(abs(q[o])); g=abs(q[o])<4*s; s=q[o][g].std(); mm=(M[d]**2).sum(); A.append((i,-(q[d]*M[d]).sum()/mm,s/mm**.5,d.sum(),((q[d]+M[d])**2).sum()/s**2))
    return np.array(A)
def summ(A): w=1/A[:,2]**2; m=(A[:,1]*w).sum()/w.sum(); return m,w.sum()**-.5,(((A[:,1]-m)/A[:,2])**2).sum(),len(A)-1
t0,y0=t.copy(),a[:,2]-1; M0=model(t0,P,T0); s0=1.4826*np.median(abs(y0[M0<1e-9])); res=(y0+M0-np.median(y0[M0<1e-9]))/s0
print('exposures more than 4 sigma too bright: %.2f%% outside the dips; %d of %d inside'%(100*(res[M0<1e-9]>4).mean(),(res[M0>1e-4]>4).sum(),(M0>1e-4).sum()))
def run(name,keep):
    global t; t=t0[keep]; y=y0[keep]; A=depths(y); S=summ(A); ph=(t-T0+P/2)%P-P/2; R=[]
    for off in np.arange(.07,.935,.01)*P:
        B=depths(y,off,keep=abs(ph)>.05)
        if len(B)>15: q=summ(B); R.append(q[2]/q[3])
    R=np.array(R); print('%s: mean depth / fit %.2f +- %.2f, chi2 %.1f for %d'%((name,)+S),'| same test at %d other moments: %d scatter as much, median chi2 per dip %.2f'%(len(R),(R>=S[2]/S[3]).sum(),np.median(R))); return A
A=run('all exposures',np.ones(len(t0),bool)); run('without exposures beyond 4 sigma, inside and outside the dips alike',abs(res)<4); t=t0
th=((A[:,0]*P+T0)%.24517)/.24517; w=1/A[:,2]**2; X=np.c_[np.ones(len(A)),np.sin(2*np.pi*th),np.cos(2*np.pi*th)]; c=np.linalg.solve((X.T*w)@X,(X.T*w)@A[:,1]); print('depth against the 5.9-hour thruster cycle: chi2 falls by %.1f for 2 numbers'%(summ(A)[2]-((A[:,1]-X@c)**2*w).sum()))
print('dip, depth / fit, error'); [print(int(x[0]),'%.2f %.2f'%(x[1],x[2])) for x in A]
