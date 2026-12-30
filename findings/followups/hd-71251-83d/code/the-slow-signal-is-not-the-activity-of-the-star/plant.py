# planted planets with random tilts: how much should the sky path improve if the slow signal is a planet?
import io,contextlib,json,sys,numpy as np, outer as U
with contextlib.redirect_stdout(io.StringIO()): import null as N
h=np.random.default_rng(9); q=min(json.load(open('outer_ours.json')),key=lambda r:r[2])[3]
circ=N.p.copy(); 
def circular():
    b=None
    for k in range(8):
        f=lambda p:U.res(np.r_[p[0],0,p[1],0,0,np.arcsin(p[2])],1.6,part=True)[1]; r=U.least_squares(f,[np.log(11.6),k/8,.9],bounds=([np.log(8),-9,.3],[np.log(20),9,1]),x_scale=[.05,.1,.1])
        if b is None or r.cost<b.cost: b=r
    return b.x
c=circular()
for nm,p,ms in(('best orbit of the speeds',N.p[:4],N.ms),('round orbit',np.r_[c[0],0,c[1],0],1.6*c[2]),('orbit of the joint fit',np.array(q[:4]),1.6*np.sin(q[5]))):
    N.ms=ms; T,L=N.grid(p); g=N.score(T,U.z0,N.a)[0]; real=g.max(); P=np.exp(p[0]); s=[]
    for d in np.arange(1,12)/12: x=np.array(p); x[2]+=d; s.append(N.score(N.grid(x)[0],U.z0,N.a)[0].max())
    o=[];Z=[];M=[]
    for _ in range(3000):
        i=np.arccos(h.uniform(-1,1)); m=min(ms/np.sin(i),13); W=h.uniform(0,2*np.pi); a0=(P**2*(U.MS+m*U.MJ))**(1/3)*m*U.MJ/(U.MS+m*U.MJ)*U.PLX; y=np.r_[p[:4],W,i]; x,n=U.sky(y,U.tg); xx,nn=U.sky(y,np.array([U.T1,U.T2])); Z.append(np.r_[a0*(U.gs*x+U.gc*n)/U.sg,a0*np.array([xx[1]-xx[0],nn[1]-nn[0]])/(U.T2-U.T1)/U.eH]+h.normal(0,1,len(U.z0))); M.append(m)
    G=N.score(T,np.array(Z),N.a).max(1); R=N.score(T,h.normal(0,1,(20000,len(U.z0))),N.a).max(1)
    print('%-26s P %.1f e %.2f least mass %.2f | real gain %.1f | at 11 wrong times: %s, better or equal %d | planted planets: median %.1f, 5%% below %.1f, as small as real %.1f%% | no planet: as large as real %.2f%%'%(nm,P,p[1],ms,real,' '.join('%.0f'%a for a in s),sum(a>=real for a in s),np.median(G),np.percentile(G,5),100*(G<=real).mean(),100*(R>=real).mean()))
