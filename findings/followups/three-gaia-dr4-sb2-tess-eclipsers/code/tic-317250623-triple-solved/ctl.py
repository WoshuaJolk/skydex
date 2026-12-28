"""Controls. usage: ctl.py blind|fake|mass|flat"""
import joint
from joint import *
from multiprocessing import Pool
R=pickle.load(open('scan1.pkl','rb'));BEST=min(R,key=lambda r:r[1])[2];ALT=min((r for r in R if r[0][0]<90),key=lambda r:r[1])[2]
early=(D.sector<60).values;dep0,de0,te0=dep.copy(),de.copy(),te.copy();tt0=tt.copy()
def blind(a):
    nm,p0,seed=a;joint.te=np.where(early,te0,1e6);joint.de=np.where(early,de0,1e6)
    # start knows nothing of the later eclipses: round numbers from Gaia and the velocities
    p=start(92.2 if nm==1 else 87.8,seed);x=fit(p,[3,4,5,6],15);x=fit(x[1],[2,3,4,5,6,7,8,15,16,17],15);x=fit(x[1],None,40);o,dd,V,B,_=model(x[1]);C=np.linalg.pinv(x[3].jac.T@x[3].jac);
    g=np.random.default_rng(int(seed)+99);S=[]
    for k in range(60):
        z=x[1]+g.multivariate_normal(np.zeros(19),C)*SC
        if .1<z[2]:S.append(model(z)[0])
    return a[0],seed,x[0],x[1],(tt-o)*1440,np.std(S,0)*1440
def fake(s):
    g=np.random.default_rng(s);o,dd,V,B,_=model(BEST);joint.tt=o+g.normal(size=len(o))*te0/1440;joint.dep=dd+g.normal(size=len(o))*de0;joint.VA=V[:,0]+g.normal(size=len(t))*np.hypot(EA,1.);joint.VB=V[:,1]+g.normal(size=len(t))*np.hypot(EB,1.);joint.GP=BEST[10:15]+g.normal(size=5)*GS
    q=BEST.copy();q[:3]*=1+.1*g.normal(size=3)*[.3,.3,1];q[10:15]=joint.GP;x=fit(q,[3,4,5,6],10);x=fit(x[1],None,30);return x[0],x[1]
def mass(m):p=BEST.copy();p[2]=m;x=fit(p,[3,4,5,6,8],10);x=fit(x[1],[i for i in range(19) if i!=2],25);return m,x[0],resid(x[1],parts=True)
if __name__=='__main__':
    k=sys.argv[1]
    if k=='blind':
        with Pool(4) as q:
            for a in q.map(blind,[(1,None,0.),(1,None,10.),(2,None,0.),(2,None,10.)],1):
                print('start tilt',a[0],a[1],'chi2 %.1f'%a[2],'m',a[3][:3].round(3),'mutual %.1f outer P %.0f'%(mut(a[3]),a[3][10]))
                for i in np.where(~early)[0]:print('   S%d which %d observed %+.1f predicted %+.1f +- %.1f'%(D.sector[i],D.which[i],D.late_min[i],D.late_min[i]-a[4][i],a[5][i]))
    if k=='fake':
        with Pool(10) as q:F=q.map(fake,range(20),1)
        M=np.array([[*p[:3],p[10],p[11],mut(p),np.degrees(p[7]),c] for c,p in F]);print('truth',BEST[:3],BEST[10:12],mut(BEST));print('mean',M.mean(0).round(3));print('spread',M.std(0,ddof=1).round(3))
    if k=='mass':
        with Pool(9) as q:
            for r in q.map(mass,[.45,.55,.6,.65,.7,.75,.8,.9,1.],1):print(r)
    if k=='flat':
        for w in(w1,~w1):
            n=D.n.values[w];y=D.late_min.values[w];e=te[w];M=np.c_[np.ones(len(n)),n]/e[:,None];c=np.linalg.lstsq(M,y/e,rcond=None)[0];print('straight line through one kind of eclipse: chi2 %.0f of %d, period %.6f'%((((y-c[0]-c[1]*n)/e)**2).sum(),len(n)-2,P+c[1]/1440))
        n=D.n.values;M=np.c_[np.ones(len(n)),n,~w1]/te[:,None];y=D.late_min.values/te;c=np.linalg.lstsq(M,y,rcond=None)[0];print('one steady clock, both: chi2 %.0f'%((y-M@c)**2).sum())
        p=BEST;M=p[:3].sum();a_=(p[10]/365.25)**(2/3)*M**(1/3);print('pair orbit around the centre %.3f au, Gaia light centre %.3f -> light share of star 3 in G %.3f'%(a_*p[2]/M,5.45438/6.31872,p[2]/M-5.45438/6.31872/a_))
        x=fit(BEST,None,30);print('best again',x[0],resid(x[1],parts=True));print('errors',x[2].round(4),'eccentricity',np.hypot(*x[1][4:6]),'w',np.degrees(np.arctan2(x[1][5],x[1][4])))
        y=fit(ALT,None,40);print('other tilt',y[0],mut(y[1]),y[1][:3]);print('step',abs(model(BEST)[0]-model(BEST,h=.02)[0]).max()*86400)
