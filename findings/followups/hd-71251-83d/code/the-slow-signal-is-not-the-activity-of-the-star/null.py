# Orbit fixed by the speeds alone; only the direction on the sky and the tilt are free. How much better is the sky path, and how often by chance?
import numpy as np, outer as U
from scipy.optimize import least_squares
def rvorb():
    b=None; u=U.np.random.default_rng(1)
    for k in range(12):
        f=lambda p:(lambda q:U.res(q,1.45,part=True)[1])(np.r_[p[:4],0,np.arcsin(np.clip(p[4],.01,1))]); r=least_squares(f,[np.log(11.6),.1,u.uniform(0,1),u.uniform(0,6.28),.95],bounds=([np.log(8),0,-9,-40,.3],[np.log(20),.6,9,40,1]),x_scale=[.05,.05,.1,.3,.1])
        if b is None or r.cost<b.cost: b=r
    return b.x
p=rvorb(); ms=1.45*p[4]; print('orbit from the speeds alone: P %.1f yr, e %.2f, least mass %.2f Jupiters'%(np.exp(p[0]),p[1],ms))
inc=np.radians(np.r_[np.arange(12,169,4)]); Om=np.radians(np.arange(0,360,5))
def grid(p,rows=None,hg=True):
    T=[];L=[]
    for i in inc:
        m=ms/np.sin(i); a0=(np.exp(2*p[0])*(U.MS+m*U.MJ))**(1/3)*m*U.MJ/(U.MS+m*U.MJ)*U.PLX
        for W in Om: q=np.r_[p[:4],W,i]; x,n=U.sky(q,U.tg); xx,nn=U.sky(q,np.array([U.T1,U.T2])); T.append(np.r_[a0*(U.gs*x+U.gc*n)/U.sg,a0*np.array([xx[1]-xx[0],nn[1]-nn[0]])/(U.T2-U.T1)/U.eH]); L.append((m,np.degrees(i),np.degrees(W)))
    return np.array(T),np.array(L)
def score(T,Z,k):   # Z: rows of data; k: which points to use
    Q=np.linalg.qr(U.A[k])[0]; T=T[:,k]; T=T-(T@Q)@Q.T; Z=np.atleast_2d(Z)[:,k]; Z=Z-(Z@Q)@Q.T; return 2*Z@T.T-(T*T).sum(1)
T,L=grid(p); a=np.ones(len(U.z0),bool); g=score(T,U.z0,a)[0]; b=g.argmax(); real=g[b]; print('sky path better by %.1f with mass %.2f Jupiters, tilt %.0f, node %.0f'%(real,*L[b])); k=g>real-4; print('masses within 4 of the best: %.2f-%.2f'%(L[k,0].min(),L[k,0].max()))
h=np.random.default_rng(5); r=U.z0-U.QG@(U.QG.T@U.z0); r=r*np.sqrt(len(r)/(len(r)-5)); r0=r[:-2]/r[:-2].std()
G=score(T,h.normal(0,1,(20000,len(r))),a).max(1); print('random noise, 20000 tries: as good %.3f%% (95%% of them below %.1f)'%(100*(G>=real).mean(),np.percentile(G,95)))
Z=np.array([np.r_[h.permutation(r[:-2]),h.normal(0,1,2)] for _ in range(20000)]); G=score(T,Z,a).max(1); print('real scatter of the visits shuffled, 20000 tries: as good %.3f%%'%(100*(G>=real).mean()))
print('the same orbit at a wrong time (years shifted: gain):',end=' ')
P=np.exp(p[0]); s=[]
for d in np.arange(0,1,1/12): q=p.copy(); q[2]+=d; s.append(score(grid(q)[0],U.z0,a)[0].max()); print('%.1f: %.1f'%(d*P,s[-1]),end='; ')
print(); a2=a.copy(); a2[-2:]=False; g2=score(T,U.z0,a2)[0]; print('Gaia visits only: gain %.1f, mass %.2f'%(g2.max(),L[g2.argmax()][0])); a3=~a2; 
l=[]
for i in range(len(U.y)): c=a.copy(); c[i]=False; l.append(score(T,U.z0,c)[0].max())
print('without one visit: gain %.1f to %.1f'%(min(l),max(l)))
o=[]
for _ in range(300):   # planted planets: 1.6 Jupiters at a random direction
    W=h.uniform(0,2*np.pi); i=np.arccos(h.choice([-1,1])*.4); m=ms/np.sin(i); a0=(P**2*(U.MS+m*U.MJ))**(1/3)*m*U.MJ/(U.MS+m*U.MJ)*U.PLX; q=np.r_[p[:4],W,i]; x,n=U.sky(q,U.tg); xx,nn=U.sky(q,np.array([U.T1,U.T2])); z=np.r_[a0*(U.gs*x+U.gc*n)/U.sg,a0*np.array([xx[1]-xx[0],nn[1]-nn[0]])/(U.T2-U.T1)/U.eH]+h.normal(0,1,len(r)); G=score(T,z,a)[0]; o.append((G.max(),L[G.argmax()][0]))
o=np.array(o); print('planted planets of %.2f Jupiters: gain %.1f (middle 68%% %.1f-%.1f), mass found %.2f (%.2f-%.2f)'%(m,np.median(o[:,0]),*np.percentile(o[:,0],[16,84]),np.median(o[:,1]),*np.percentile(o[:,1],[16,84])))
# limits on the inner companion are in the entry; here only the slow one
