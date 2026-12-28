from tri import *
import json
import tri
tri.sim.__defaults__=(1440.,4400.,.03)
R=[(a['chi2'],np.array(a['p']),0) for a in json.load(open('solutions.json'))];R.sort(key=lambda a:a[0])
for v,p,s in R[:3]:
    r=res(p,1,False);n=len(T);print(round(v),'P2 %.1f'%p[7],'time chi2 %.0f tilt chi2 %.0f'%((r[:n]**2).sum(),(r[n:2*n]**2).sum()))
    for a,b in((0,1),(1,2)):
        for e in(1,2):print('  ',('time min','tilt deg')[a],'main  ' if e==1 else 'second',' '.join('%.0f:%+.2f'%(t,x*(q if a==0 else .03)) for t,x,q,k in zip(T.t,r[a*n:(a+1)*n],T.et,T.eclipse) if k==e))
