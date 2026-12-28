"""Clock, single dip times, shape of deep and shallow dips, order of the depths, neighbour star"""
from dip import *
from scipy.optimize import least_squares
rng=np.random.default_rng(1)
def fold(t,f,ns,win=3.):
    H=[];Y=[];K=[]
    for n in ns:
        h=(t-T0-n*P)*24;k=abs(h)<win;q=k&(abs(h)>.6);c=np.polyfit(h[q],f[q],1);H.append(h[k]);Y.append(f[k]-np.polyval(c,h[k]));K.append(np.full(k.sum(),n))
    return map(np.concatenate,(H,Y,K))
def trap(h,p,ex):  # middle, depth, half width, ramp
    g=abs(h[:,None]-p[0]+np.linspace(-.5,.5,9)*ex/60);return -p[1]*np.clip((p[2]+p[3]/2-g)/p[3],0,1).mean(1)
print('clock: middle of the mean dip per sector');tt=[]
for s in EX:
    t,f,b=light(s);ex=max(EX[s],10);d=meas(t,f,ex);ns=d[:,0];h,y,k=fold(t,f,ns)
    fit=lambda h,y:least_squares(lambda p:(trap(h,[p[0],p[1],p[2],.15],ex)-y)*1e3,[0,.2/100,.4],bounds=([-.6,-.01,.15],[.6,.02,.9]),x_scale=[.1,.001,.1]).x
    p=fit(h,y);B=[]
    for _ in range(60):
        u=rng.choice(ns,len(ns));B.append(fit(np.concatenate([h[k==n] for n in u]),np.concatenate([y[k==n] for n in u])))
    e=np.std(B,0);print('S%d middle %+.1f +- %.1f min, depth %.3f +- %.3f %%, length %.2f +- %.2f h'%(s,p[0]*60,e[0]*60,p[1]*100,e[1]*100,2*p[2],2*e[2]));tt.append((ns.mean(),p[0]*60,e[0]*60))
tt=np.array(tt);c,cv=np.polyfit(tt[:,0],tt[:,1],1,w=1/tt[:,2],cov='unscaled');print('period correction %.2e +- %.1e d; error of the clock in Jan 2016 (n=-4300): %+.1f +- %.1f min'%(c[0]/1440,cv[0,0]**.5/1440,np.polyval(c,-4300),np.sqrt(np.array([-4300,1])@cv@np.array([-4300,1]))))
t,f,b=light(34);d=meas(t,f,10);D=d[:,1];n=d[:,0]
print('single times of the dips deeper than 0.5%% in S34');o=[]
for q in n[D>.5]:
    h,y,k=fold(t,f,[q]);r=least_squares(lambda p:(trap(h,[p[0],p[1],p[2],.15],10)-y)*1e3,[0,.006,.4],bounds=([-.8,0,.15],[.8,.03,.9]),x_scale=[.1,.001,.1]);s2=2*r.cost/(len(h)-3);e=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))*s2);o.append((q,r.x[0]*60,e[0]*60,r.x[1]*100,2*r.x[2],2*e[2]));print('  %d: %+.1f +- %.1f min depth %.2f length %.2f +- %.2f h'%o[-1])
o=np.array(o);w=1/o[:,2]**2;m=(o[:,1]*w).sum()/w.sum();print('  mean %.1f, chi2 of a steady clock %.1f for %d'%(m,(((o[:,1]-m)/o[:,2])**2).sum(),len(o)-1))
print('shape S34: hours: deep dips (>0.35%), other dips')
A=fold(t,f,n[D>.35]);h1,y1,_=A;h2,y2,_=fold(t,f,n[D<=.35])
for a in np.arange(-1.5,1.51,.2):
    v=lambda h,y:(100*y[abs(h-a)<.1].mean(),100*y[abs(h-a)<.1].std()/np.sqrt((abs(h-a)<.1).sum()));print('  %+.1f  %+.3f +- %.3f   %+.3f +- %.3f'%(a,*v(h1,y1),*v(h2,y2)))
import json;mk=lambda h,y:[[round(float(a),2),round(100+100*float(y[abs(h-a)<.1].mean()),3),round(100*float(y[abs(h-a)<.1].std()/np.sqrt((abs(h-a)<.1).sum())),3)] for a in np.arange(-1.5,1.51,.2)]
json.dump(dict(deep=mk(h1,y1),other=mk(h2,y2)),open('plot.json','w'));print('  dips in each group',(D>.35).sum(),(D<=.35).sum())
print('order of depths: correlation with the dip k later (shuffled 95%)')
full=dict(zip(n,D));ac=lambda D_,L:np.corrcoef([(D_[i],D_[i+L]) for i in D_ if i+L in D_],rowvar=False)[0,1]
for L in range(1,9):
    S=[ac(dict(zip(n,rng.permutation(D))),L) for _ in range(400)];print('  k=%d %+.2f (%.2f)'%(L,ac(full,L),np.percentile(np.abs(S),95)),end='')
F=np.arange(.02,.5,.002);pw=lambda D_:np.array([abs((np.exp(-2j*np.pi*x*n)*(D_-D_.mean())).sum())**2 for x in F])/((D-D.mean())**2).sum();S=[pw(rng.permutation(D)).max() for _ in range(1000)];q=pw(D);i=q.argmax();print('\nrepeat pattern: best every %.2f dips = %.2f d, power %.1f, chance %.3f'%(1/F[i],P/F[i],q[i],np.mean(np.array(S)>q[i])))
print('runs: longest run below .1%%: 7+; chance of 9 in a row this low by shuffling: %.4f'%np.mean([min(np.convolve(rng.permutation(D),np.ones(9)/9,'valid'))<=min(np.convolve(D,np.ones(9)/9,'valid')) for _ in range(20000)]))
print('neighbour star G 14.7, 57 arcsec away')
for s in EX:
    t2,f2,_=light(s,1.0,129.36190,4.991998);ex=max(EX[s],10);d2=meas(t2,f2,ex);C=np.array([meas(t2,f2,ex,x)[:,1].mean() for x in OFF]);print('  S%d mean %+.3f +- %.3f, scatter %.3f'%(s,d2[:,1].mean(),C.std(ddof=1),d2[:,1].std(ddof=1)))
print('depth against the brightness of the star (rotation)')
for s in EX:
    t2,f2,_=light(s);d2=meas(t2,f2,max(EX[s],10));B=np.array([np.median(f2[abs(t2-x)<.4]) for x in d2[:,2]]);print('  S%d corr %+.2f of %d'%(s,np.corrcoef(B,d2[:,1])[0,1],len(d2)))
