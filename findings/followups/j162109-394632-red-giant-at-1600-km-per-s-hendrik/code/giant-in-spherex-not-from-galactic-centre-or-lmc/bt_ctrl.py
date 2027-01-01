"""Controls: fine random directions for M31/M33, forces off, and fake stars launched from M31 and NGC 1068."""
import sys; sys.argv=['x','none','99']
import numpy as np,io,contextlib
src=open('bt_run.py',encoding='utf8').read().split("part=sys.argv[1]")[0]
exec(src.replace('np.arange(20,350,10.)','np.arange(5,360,5.)'))
ti=np.arange(0,701); G=['M31','M33','M32','NGC 205','IC 10','LMC','Milky Way']; g=[w.n.index(k) for k in G]; t=b.TG[ti]*b.MYR; sg=np.zeros((len(ti),len(g),3,3))
for q,k in enumerate(g):
    d=w.X0[k]-w.X0[0]; r=np.linalg.norm(d); n=d/max(r,1); sg[:,q]=(.04*r)**2*np.outer(n,n)+(((40 if q>1 else 0)*t)**2)[:,None,None]*I
chi,P,info=score(Q[ti][:,g],QV[ti][:,g],sg,ti); far=np.r_[0,np.where((np.degrees(ANG)>=5))[0]][1:]
for nm,s in (('M31',[0]),('M33',[1]),('M31 or M33',[0,1]),('M31, M33, M32, NGC 205 or IC 10',[0,1,2,3,4])):
    real=chi[0,s].min(); print('%-34s real chi2 %.1f; random directions this good or better: %.1f%%; passage chance real %.3f, random mean %.4f'%(nm,real,100*np.mean(chi[1:,s].min(1)<=max(real,1.8)),P[0,s].sum(),P[1:,s].sum(1).mean()))
for D in (565,600,660,730,830):
    from scipy.optimize import minimize
    def f(p,full=False):
        x,v=w.star(np.array([D]),p[0],p[1]); S,V,QQ,VV=w.run(x,v) if full else (None,)*4; return S,V,QQ,VV
    p=b.PM.copy(); k=g[0]
    for it in range(5):   # Newton: motion that hits the centre of M31
        x=[];v=[]
        for q in ((0,0),(.004,0),(0,.004)): a,c=w.star(np.array([D*1.]),p[0]+q[0],p[1]+q[1]); x.append(a[0]); v.append(c[0])
        old=b.TG; b.TG=old[:260]; S,V,Z,ZV=w.run(np.array(x),np.array(v)); b.TG=old; m=S-Z[:,k][:,None]; a=np.linalg.norm(m[:,0],axis=1).argmin(); u=V[a,0]-ZV[a,k]; u/=np.linalg.norm(u); pr_=np.eye(3)-np.outer(u,u); J2=np.c_[pr_@(m[a,1]-m[a,0]),pr_@(m[a,2]-m[a,0])]/.004; p=p-np.clip(np.linalg.lstsq(J2,pr_@m[a,0],rcond=None)[0],-.3,.3)
    r=p-b.PM; aa_=max(a-5,0); sp=np.linalg.norm(V[:,0]-ZV[:,k],axis=1); rr=np.linalg.norm(m[:,0],axis=1); j=np.argmin(abs(rr-50)+1e6*(np.arange(len(rr))>a)); print('M31 hit at D=%d: motion %.3f %.3f (chi2 %.1f), closest %.1f kpc, %d Myr ago; speed 50 kpc out %.0f km/s, now %.0f km/s from M31'%(D,*p,r@np.linalg.solve(b.S2,r),np.linalg.norm(m[a,0]),b.TG[a],sp[j],sp[0]))
c=w.cat; 
for nn_ in ('NGC1068','NGC1052','NGC1055','NGC1153','NGC1032'): z_=c[c.name==nn_]; print(nn_,z_[['v','dist','err','L']].round(2).values.tolist())
