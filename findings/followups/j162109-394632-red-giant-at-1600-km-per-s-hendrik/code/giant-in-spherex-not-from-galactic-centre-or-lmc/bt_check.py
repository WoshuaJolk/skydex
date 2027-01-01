"""Checks: time scale, and fake stars that start at a galaxy and are traced back to it with the same code."""
import numpy as np, backtrace as b
w=b.World(); print('a at 1,5,10 Gyr',[round(float(b.A(t)),3) for t in(1000,5000,10000)],'growth',[round(float(b.GROW(t)),3) for t in(1000,5000,10000)]); print(len(w.cat),'galaxies',(w.cat.L>10).sum(),'above 1e10 Lsun;',len(w.gm),'heavy groups'); print('barycentre velocity',w.vb.round())
pv=w.cv; print('median |radial peculiar velocity| %.0f km/s'%np.median(np.linalg.norm(pv,axis=1)))
x,v=w.star(np.array([100,420.]),*b.PM); S,W,Q,V=w.run(x,v)
# reverse: start at a stored past state and integrate forward with the stored galaxy tracks
k=int(np.argmin(abs(b.TG-313)));
for i in range(2):
    y,u=S[k,i:i+1].copy(),W[k,i:i+1].copy()
    def acc(y,j):
        a=b.acc_bg(b.A(b.TG[j]))*y
        for q in np.where(w.M>0)[0]: a=a+b.halo(y-Q[j,q],w.M[q],w.R[q])
        for p,m in zip(w.pos(w.gx,w.gv,b.TG[j]),w.gm): d=y-p; a=a-b.G*m*d/((d**2).sum(1)+300.**2)[:,None]**1.5
        return a
    for j in range(k,0,-1): h=(b.TG[j]-b.TG[j-1])*b.MYR; u=u+acc(y,j)*h/2; y=y+u*h; u=u+acc(y,j-1)*h/2
    print('forward again from 313 Myr: miss %.4f kpc, %.4f km/s'%(np.linalg.norm(y-x[i]),np.linalg.norm(u-v[i])))
n=w.n.index('M31'); print('M31 distance to Milky Way at 0, 1, 3, 6 Gyr',[round(float(np.linalg.norm(Q[np.argmin(abs(b.TG-t)),n]-Q[np.argmin(abs(b.TG-t)),0]))) for t in(0,1000,3000,6000)])
print('deflection of the star by gravity: straight line vs full at 300 Myr, D=420: %.1f kpc'%np.linalg.norm(S[150,1]-(x[1]-v[1]*300*b.MYR)))
