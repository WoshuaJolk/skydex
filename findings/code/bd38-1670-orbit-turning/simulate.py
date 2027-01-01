from core import *
import warnings; warnings.filterwarnings('ignore')
rng=np.random.default_rng(1)
for nm,o,s,P in (('BD',latham('G87-20'),'946948827441088000',85.19),('HD',halb(),'3810586626729319296',86.609)):
    g=gaia(s); A=single(*o,P);B=single(*g,P); S=lambda d,f:(d[0],d[1],d[2]*np.sqrt(max(f['red'],1))); D=[S(o,A),S(g,B)]; Ps=np.linspace(.9985,1.0015,31)
    F=joint(D,P,False,Ps=Ps)['q'];T=joint(D,P,True,Ps=Ps[::3])['q']
    def mk(q,turn):
        r=[]
        for i,d in enumerate(D):
            v=curve(d[0],q[0]*P,*q[1:5],2453500.,q[5]/36525 if turn else 0)+q[6+i]; r.append((d[0],v+rng.normal(0,d[2]),d[2]))
        return r
    gain=[]; rec=[]; F0=F.copy(); F0[5]=0
    for k in range(1000):
        E=mk(F0,False); a=joint(E,P,False,x0=F0); b=min((joint(E,P,True,x0=np.r_[F0[:5],w,F0[6:]]) for w in (0,3,-3)),key=lambda z:z['chi']); gain.append(a['chi']-b['chi'])
        if k<400:
            E=mk(T,True); b=joint(E,P,True,x0=T); rec.append((b['wd']-np.degrees(T[5]))/b['ewd'])
    gain=np.array(gain);rec=np.array(rec); print(nm,'fixed gain max',gain.max(),'median',np.median(gain),'>30',(gain>30).sum(),'recover within 3',np.mean(abs(rec)<3),'sd',rec.std(),flush=True)
