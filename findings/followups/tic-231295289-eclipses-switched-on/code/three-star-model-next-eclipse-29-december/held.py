"""What a fitted model says for nights it was not shown"""
import pickle,glob
from fit import *
v=pd.read_csv('visits.csv')
ga=pd.read_csv('ep/4748986643889357824.csv');
def light(p,t,h=.2):
    ec,V,sn=sim(p,h=h);F,R,f=lights(p);out=np.zeros(len(t));ec=ec[ec[:,1]/RS<R.sum()]
    for (tm,b,vs,fr,sg) in ec:
        k=int(fr)
        for j in np.where(abs(t-tm)<.2)[0]:
            s=np.hypot(b,vs*(t[j]-tm))/RS
            if s<R.sum():out[j]+=100*f[1-k]*lost(R[k]/R[1-k],s/R[1-k])
    return out
def fut(p,a,b,fr=1):
    ec,_,_=sim(p,h=.2);F,R,f=lights(p);q=ec[(ec[:,0]>a)&(ec[:,0]<b)&(ec[:,3]==fr)];D_,W=depths(q,R,f);return [(round(t,3),round(d,1),round(w,1)) for t,d,w in zip(q[:,0],D_,W)]
if __name__=='__main__':
    R=sorted(sum([pickle.load(open(f,'rb')) for f in glob.glob('fit_*.pkl')],[]),key=lambda a:a[0]);u=[]
    for a in R:
        if a[0]<200 and all(abs(a[0]-b[0])>1 for b in u):u.append(a)
    print(ga.columns.tolist())
    for c,p,s in u:
        T=np.array([4284.476,4352.688,4352.689,4352.690,4369.556,4369.692,4369.6937]);m=light(p,v.t.values);sc=np.hypot(.02,v.e.values/np.sqrt(v.n));k=v.n>=2
        c0=np.sum(np.arctan((v.r[k]/sc[k])**2/25)*25);c1=np.sum(np.arctan(((v.r[k]+m[k]/100)/sc[k])**2/25)*25)
        print(round(c,1),'incl %.2f node %.2f'%(p[7],p[13]),'depth at',dict(zip(T,light(p,T).round(1))),'ASAS-SN chi2 gain %.0f'%(c0-c1),'visits in eclipse',int((m[k]>3).sum()));print('    main',fut(p,4340,4445),'second',fut(p,4340,4445,0))
        q=pd.DataFrame(dict(t=v.t,r=100*v.r,m=-m,n=v.n))[m>2];print(q.round(1).to_string(header=False))if c==u[0][0] else 0
