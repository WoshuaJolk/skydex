"""Hidden pairs put into the separate visits (each visit at its own speeds), then the visit-minus-mean search. The giant's own spectrum model is not used here at all."""
from vis import *
from pair import JD,REL,SN as _s,sh,TT,PAIRS
import warnings;warnings.filterwarnings('ignore')
stat=lambda r:np.mean([a[0] for a in r])
def job(a):
    i,seed=a;v=visits(i) if os.path.exists(f'vis/{S.apogee_id[i]}.fits') else None
    if v is None:return []
    X_,E_,sn,_=v;n=len(X_);tg=S['set'][i]=='target';o=[(S['set'][i],S.apogee_id[i],n,'none',0,0,stat(score(diff(X_,E_,sn))))] if seed==0 else [];R_=np.random.default_rng([i,seed])
    for nm,(a,b) in PAIRS.items():
        for _ in range(8 if tg else 3):
            p=10**R_.uniform(0,2.7);ci=R_.uniform(0,1);tot=a+abs(b);vt=29.785*(tot*365.25/p)**(1/3)*np.sqrt(1-ci*ci);pick=np.arange(5) if n>=5 else np.sort(R_.choice(5,n,False));ph=np.sin(2*np.pi*(JD[pick]/p+R_.uniform()));Y=X_[:len(pick)].copy()
            l=sum(sh(m) for m in(a,b) if m>0)
            for m,s,ot in((a,1,abs(b)),(b,-1,a)):
                if m<0:continue
                for k in range(len(Y)):Y[k]+=sh(m)*np.roll(T[TT[m]],int(round((REL[pick[k]]+s*vt*ot/tot*ph[k])/KMS)))
            Y/=1+l;o.append((S['set'][i],S.apogee_id[i],n,nm,round(p,2),round(vt,1),stat(score(diff(Y,E_[:len(Y)],sn)))))
    return o
if __name__=='__main__':
    t=list(S['set']).index('target');J=[(i,0) for i in range(len(S))]+[(t,k) for k in range(1,8)]
    with Pool(8) as p:d=pd.DataFrame(sum(p.map(job,J,1),[]),columns='set id nvis pair P vt stat'.split())
    d.to_csv('vpair.csv',index=False);c=d[d.pair=='none'];x=d[d.pair!='none'];cs=c[c.set=='control'].stat;t0=float(c[c.set=='target'].stat.iloc[0]);print(len(cs),'controls median %.2f 95%% %.2f max %.2f target %.2f'%(cs.median(),cs.quantile(.95),cs.max(),t0),'controls above target',(cs>t0).sum())
    for lab,L in(('above highest control',cs.max()),('above 95%',cs.quantile(.95)),('above target value',t0)):print(lab);print((x.stat>L).groupby([x.set,x.pair]).mean().unstack(0).round(2))
    print((x.stat>cs.max()).groupby([x.set,x.pair,pd.cut(x.P,[0,5,20,100,501])],observed=True).mean().unstack().round(2))
