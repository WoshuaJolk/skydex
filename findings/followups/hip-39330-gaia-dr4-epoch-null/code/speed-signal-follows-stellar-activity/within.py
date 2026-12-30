# HARPS 2008-2012: speed against line width, calcium and bisector, between observing runs and inside them
import csv,numpy as np
R=[r for r in csv.DictReader(open('all.csv')) if r['inst']=='H03' and float(r['err_ms'])<3]
t,v,f,b,s=[np.array([float(r[k]) for r in R]) for k in('bjd','rv_ms','fwhm_ms','bis_ms','S')]; run=np.r_[0,np.cumsum(np.diff(t)>20)]; print('n',len(t),'runs',run.max()+1)
for i in range(run.max()+1): m=run==i; print(i,round(t[m].mean()-2400000),m.sum(),'rv %.1f sd %.1f'%(v[m].mean(),v[m].std()),'fwhm %.0f'%f[m].mean(),'S %.4f'%s[m].mean(),'bis %.1f'%b[m].mean())
A=lambda x:np.array([x[run==i].mean() for i in range(run.max()+1)]); W=lambda x:x-A(x)[run]
rng=np.random.default_rng(1)
for nm,x in(('fwhm',f),('S',s),('bis',b)):
    k=(W(x)*W(v)).sum()/(W(x)**2).sum(); rr=W(v)-k*W(x); e=np.sqrt((rr**2).sum()/(len(t)-run.max()-2)/(W(x)**2).sum())
    X,Y=A(x),A(v); q=np.polyfit(X,Y,1); e2=np.sqrt(((Y-np.polyval(q,X))**2).sum()/(len(X)-2)/((X-X.mean())**2).sum())
    r=np.corrcoef(X,Y)[0,1]; p=np.mean([abs(np.corrcoef(rng.permutation(X),Y)[0,1])>=abs(r) for _ in range(20000)])
    print(nm,'all r %.2f'%np.corrcoef(x,v)[0,1],'| run means r %.2f p(shuffle) %.4f slope %.4g+-%.2g'%(r,p,q[0],e2),'| inside runs slope %.4g+-%.2g'%(k,e),'| rms run means %.1f -> %.1f'%(Y.std(),(Y-np.polyval(q,X)).std()))
