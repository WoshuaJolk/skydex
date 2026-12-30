import numpy as np, joint as J, json
X=np.load('mc.npy'); r=np.random.default_rng(1); X=X[r.integers(len(X),size=500)]
ts=np.arange(2026.0,2031.1,.25)-2017.5; tx=np.array([2010.665,2010.742,2010.747,2011.43,2013.72])-2017.5; O=[];S=[];V=[];Dep=[]
fine=np.linspace(2018.4,2031,253)-2017.5; Cv=[]
for x in X:
    q=x[:8]; _,p=J.solve(q,'GEH',True); P=np.exp(q[0]); g=lambda t:J.orb(t,P,q[1],q[2]*P,*q[3:6]); ap=np.exp(q[7])
    O.append(p[5]+p[6]*ts-g(ts)[2]*ap*J.LM); Cv.append(p[5]+p[6]*fine-g(fine)[2]*ap*J.LM)
    R=(np.exp(q[6])+ap)/(1-x[8]); e,n,_=g(ts); S.append(np.hypot(e,n)*R*p[4])
    aB=R-ap; h=.002; V.append((g(tx+h)[2]-g(tx-h)[2])/(2*h)*aB*4.7405)
O,S,V,Cv=map(np.array,(O,S,V,Cv)); pc=lambda a:np.percentile(a,[16,50,84],axis=0).T
for t,a,b in zip(ts+2017.5,pc(O),pc(S)): print('%.2f clock'%t,a.round(1),'min; separation',b.round(0),'mas')
print('B star speed at X-shooter dates',pc(V).round(1).tolist())
np.savetxt('curve.txt',np.c_[fine+2017.5,pc(Cv)],fmt='%.3f')
q=json.load(open('runs_main.json'))['GEH MB=4.0']['q']; r,p=J.solve(np.array(q),'GEH',True); print('best residuals clock',(r[51:63]*J.se).round(2),'Hip',(r[63:]*J.sH).round(2),'gaia chi2',(r[:51]**2).sum(),'clock chi2',(r[51:63]**2).sum(),'hip',(r[63:]**2).sum(),p)
