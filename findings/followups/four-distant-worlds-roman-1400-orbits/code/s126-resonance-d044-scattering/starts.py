# start states (ecliptic, barycentric, JD 2461398.8 TDB) of every set; checks against both published tables first
import numpy as np,csv,json,sys; from common import *
G={r['object']:r for r in csv.DictReader(open('data/orbits_guillochon.csv'))}; U={r['id'][-4:]:r for r in csv.DictReader(open('data/orbits_ours.csv'))}; RNG=lambda o,s:np.random.default_rng([ord(c) for c in o+s]); F=float; out={}; bad=0
def ck(o,w,e,t,tol):
    global bad; v=[e[0],e[1],e[2]/D,e[0]*(1-e[1])]; ok=all(abs(p-q)<z for p,q,z in zip(v,t,tol)); bad+=not ok; print(o,w,[round(x,5) for x in v],'table',[round(x,5) for x in t],'OK' if ok else 'BAD')
T=(.002,.0001,.001,.002); rg={(r['id'][-4:],r['element']):F(r['joint']) for r in csv.DictReader(open('data/ranges.csv'))}
SA={'D026':(.2,.02),'D044':(.04,.008),'S126':(.04,.006)}; SC={'D026':(113.9,116.2,24),'D044':(61.6,63.4,37),'S126':(42.,42.6,31)}
def tru(a,e,r,sg): c=(a*(1-e*e)/r-1)/e; return np.copysign(np.arccos(np.clip(c,-1,1)),sg),np.abs(c)>1
for o in SA:
    g=G[o]; assert abs(F(g['state_epoch_mjd_tdb'])+2400000.5-EPOCH)<1e-9
    s0=rot([F(g[k]) for k in ('x_au','y_au','z_au','vx_au_d','vy_au_d','vz_au_d')]); e0=el(s0); ck(o,'P',e0,[F(g[k]) for k in('a_bary_au','e_bary','i_deg','q_bary_au')],T); a,e,i,nd,w,f,r=e0; q=a*(1-e); sa,sq=SA[o]
    z=RNG(o,'P').normal(size=(61,6)); z[0]=0; A=a+sa*z[:,0]; Q=q+sq*z[:,1]; E=1-Q/A; rr=r+.006*z[:,5]; ff,cl=tru(A,E,rr,f); P=state(A,E,i+.001*D*z[:,2],nd+.001*D*z[:,3],w+.001*D*z[:,4],ff); assert np.abs(P[0]-s0).max()<1e-9 and not cl.any(); out[o+'_P']=P
    A2=np.linspace(*SC[o]); E2=1-q/A2; ff,cl=tru(A2,E2,r,f); assert not cl.any(); out[o+'_S']=state(A2,E2,i,nd,w,ff)
    y=RNG(o,'B'); u=y.uniform(0,2*np.pi,(60,3)); A3,E3,I3=A[1:],E[1:],(i+.001*D*z[1:,2]); EA=u[:,2].copy()
    for _ in range(200): EA=EA-(EA-E3*np.sin(EA)-u[:,2])/(1-E3*np.cos(EA))
    assert np.abs(EA-E3*np.sin(EA)-u[:,2]).max()<1e-10; out[o+'_B']=state(A3,E3,I3,u[:,0],u[:,1],2*np.arctan2(np.sqrt(1+E3)*np.sin(EA/2),np.sqrt(1-E3)*np.cos(EA/2)))
    c=U[o]; p=np.array([F(c[f'p{k}']) for k in range(1,7)]); BB=np.array([[F(c[f'b{m}{n}']) for n in(1,2,3)] for m in(1,2,3)]); C=np.zeros((6,6))
    for m in range(6):
        for n in range(m,6): C[m,n]=C[n,m]=F(c[f'c{m+1}{n+1}'])
    dd=np.sqrt(np.diag(C)); lam=np.linalg.eigvalsh(C/np.outer(dd,dd)); print(o,'O correlation eigenvalues',lam.min(),lam.max()); assert lam.min()>0
    pp=np.vstack([p,p+dd*(RNG(o,'O').normal(size=(40,6))@np.linalg.cholesky(C/np.outer(dd,dd)).T)]); X=np.stack([pp[:,0]/pp[:,2],pp[:,1]/pp[:,2],1/pp[:,2]],-1)@BB; V=(pp[:,3:]/pp[:,2:3])@BB; s1=rot(np.concatenate([X,V],1)); ck(o,'O',el(s1)[0],[rg[o,k] for k in 'aeiq'],T)
    # planets forward to MJD 61400, add the objects there, everything back to the common epoch
    s,m=sim([]); com0=PL.T@M/MT; dt=F(c['epoch_mjd_tdb'])+2400000.5-EPOCH; s.integrator='ias15'; s.integrate(dt)
    for k in s1: s.add(m=0,x=k[0],y=k[1],z=k[2],vx=k[3],vy=k[4],vz=k[5])
    s.N_active=5; s.integrate(0.); back=XV(s,M); assert np.abs(back[:5]-(PL-com0)).max()<1e-10; out[o+'_O']=back[5:]; e1=el(back[5:]); print(o,'O: a',e1[0,0],'+-',e1[1:,0].std(),'q',e1[1:,0].std() and (e1[0,0]*(1-e1[0,1])),'r now',e1[0,6],'P r',r,'| dt',dt,'| P-O distance au',np.linalg.norm(back[5,:3]-s0[:3]))
K=json.load(open('data/controls.json'))['bodies']; L=[]
CT=[]
for n,v in K.items():
    a,e,i,nd,w,f,r=el(rot(v)); da=np.array([0,-.005,-.0025,.0025,.005]); q=a*(1-e); E=1-q/(a+da); ff,cl=tru(a+da,E,np.full(5,r),f); CT.append(state(a+da,E,i,nd,w,ff)); L+=[n]*5; print(n,f'a {a:.3f} e {e:.4f} i {i/D:.2f} q {q:.2f} r {r:.2f}','clipped' if cl.any() else '')
out['CTL']=np.concatenate(CT); np.savez('data/starts.npz',**out); json.dump(L,open('data/ctl_names.json','w')); print({k:v.shape for k,v in out.items()},'BAD checks:',bad)
