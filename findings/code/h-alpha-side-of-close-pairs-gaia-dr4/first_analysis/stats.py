"""Statistics of all fits.  stats.py OUT.csv [shuffles] FILE.jsonl ...
1. instrument model (boosted trees on telescope, CCD row, across-scan rate and position, gate, time, line height, flux, line place) learned from OTHER real sources (5 groups), removed; also for each false line
2. offset (E,N) of the line, errors, chance from shuffled scan angles by visit (p) and by day group (pb); time halves; telescopes; second harmonic
3. offsets of the false lines at each place, same treatment"""
import sys,json,os; os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from sklearn.ensemble import HistGradientBoostingRegressor as H
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def weights(d,hh): x=np.abs(d-np.median(d))*np.sqrt(hh); sg=max(1.48*np.median(x),1e-6); return hh/sg**2/(1+(x/sg/4)**2)
def solve(d,wt,S,C,Z):
    r=np.sqrt(wt); q,_=np.linalg.qr(Z*r[:,None]); y=d*r; y=y-q@(q.T@y); S=np.atleast_2d(S)*r; C=np.atleast_2d(C)*r; Sq,Cq=S@q,C@q; a=(S**2).sum(1)-(Sq**2).sum(1); b=(C**2).sum(1)-(Cq**2).sum(1); c=(S*C).sum(1)-(Sq*Cq).sum(1); u,v=S@y,C@y; D=a*b-c*c; E,N=(b*u-c*v)/D,(a*v-c*u)/D; return E*u+N*v,E,N,b/D,a/D,-c/D
def fit(d,e,a):
    w=weights(d,1/e**2); r=solve(d,w,np.sin(a),np.cos(a),np.ones((len(d),1))); return [float(x[0]) for x in r],w
def groups(t): o=np.argsort(t); g=np.zeros(len(t),int); g[o]=np.r_[0,np.cumsum(np.diff(t[o])>1.)]; return g
def pvals(d,w,a,t,ch,n,rng):
    """chance from shuffled scan angles, by visit and by day group; stops early when 100 shuffles reach the real value"""
    g=groups(t); ng=g.max()+1; first=np.array([np.where(g==k)[0][0] for k in range(ng)]); s_,c_=np.sin(a),np.cos(a); W=w.sum(); wy=w*(d-(w*d).sum()/W); m=mb=k=0; I=np.arange(len(d)); J=np.arange(ng)
    def gain(q):
        S,C=s_[q],c_[q]; Sw,Cw=S@w,C@w; A=(S*S)@w-Sw*Sw/W; B=(C*C)@w-Cw*Cw/W; X=(S*C)@w-Sw*Cw/W; u,v=S@wy,C@wy; D=A*B-X*X; return ((B*u-X*v)*u+(A*v-X*u)*v)/D
    assert abs(gain(I[None])[0]-ch)<1e-6*max(ch,1)
    while k<n:
        b=min(2000 if k<4000 else 8000,n-k); m+=int((gain(rng.permuted(np.tile(I,(b,1)),axis=1))>=ch).sum()); mb+=int((gain(first[rng.permuted(np.tile(J,(b,1)),axis=1)][:,g])>=ch).sum()); k+=b
        if max(m,mb)>=100: break
    return (m+1)/(k+1),(mb+1)/(k+1),int(ng)
def halves(d,w,a,m):
    r=[]
    for k in (m,~m):
        if k.sum()<8: return -1.
        q=solve(d[k],w[k],np.sin(a[k]),np.cos(a[k]),np.ones((k.sum(),1))); r.append([float(x[0]) for x in q])
    x,y=r; v=np.array([x[1]-y[1],x[2]-y[2]]); M=np.array([[x[3]+y[3],x[5]+y[5]],[x[5]+y[5],x[4]+y[4]]]); return float(v@np.linalg.solve(M,v))
def main():
    O=sys.argv[1]; n=int(sys.argv[2]); R={}; COR=open(O+'.corr.jsonl','w')
    for f in sys.argv[3:]:
        for l in open(f): r=json.loads(l); R[(r['t'],r['s'],round(r['de'],2),round(r['dn'],2))]=r
    bad=[(k,r['err']) for k,r in R.items() if 'err' in r]; R={k:r for k,r in R.items() if 'err' not in r and len(r['i'])>=20}; print(len(R),'fits;',len(bad),'failed',bad[:5],flush=True)
    tg=sorted({k[0] for k in R}); fold={t:i%5 for i,t in enumerate(np.random.default_rng(0).permutation(tg))}; FK=['0']+[str(k) for k in (7,9,11,13,15,17)]
    def arr(r,k):
        """rows used, displacement, error, features for the line (k=0) or a false line"""
        if k=='0': return np.arange(len(r['i'])),np.array(r['d']),np.array(r['e'])
        x=r['fake'].get(k)
        if not x: return None
        p={i:j for j,i in enumerate(r['i'])}; m=[j for j,i in enumerate(x[0]) if i in p]; return np.array([p[x[0][j]] for j in m],int),np.array(x[1])[m],np.array(x[2])[m]
    def feat(r,j): M=np.array(r['meta'],float)[j]; o=np.ones(len(j)); return np.c_[M[:,1],M[:,5],M[:,2],M[:,3],M[:,6],M[:,4],o*r['height'],o*np.log(max(r['flux'],1)),o*r['line']]
    res={k:{} for k in R}
    for fk in FK:
        X=[];y=[];w=[];g=[]; dat={}
        for k,r in R.items():
            a=arr(r,fk)
            if a is None or len(a[0])<20 or not np.isfinite(a[1]).all(): continue
            j,d,e=a; M=np.array(r['meta'],float)[j]; q,wt=fit(d,e,M[:,0]); m=q[1]*np.sin(M[:,0])+q[2]*np.cos(M[:,0]); c=np.average(d-m,weights=wt); dat[k]=(j,d,e,M,feat(r,j))
            if k[0]!=k[1]: continue
            z=d-m-c; s=max(1.48*np.median(np.abs(z)),1e-3); X.append(feat(r,j)); y.append(np.clip(z,-4*s,4*s)); w.append(np.full(len(j),1/s**2)); g.append(np.full(len(j),fold[k[0]]))
        X,y,w,g=(np.concatenate(z) for z in (X,y,w,g)); w=np.minimum(w,np.percentile(w,95)); w/=w.mean(); mod=[H(max_iter=250,learning_rate=.05,max_leaf_nodes=15,min_samples_leaf=80,l2_regularization=5.,random_state=0).fit(X[g!=f],y[g!=f],sample_weight=w[g!=f]) for f in range(5)]
        pr=np.zeros(len(y)); 
        for f in range(5): pr[g==f]=mod[f].predict(X[g==f])
        print('place +%s: %d fits, scatter of the real sources %.2f -> %.2f mas'%(fk,len(dat),np.average(y**2,weights=w)**.5,np.average((y-pr)**2,weights=w)**.5),flush=True)
        ks=list(dat); P=[None]*len(ks); fo=np.array([fold[k[0]] for k in ks])
        for f in range(5):
            i=np.where(fo==f)[0]
            if not len(i): continue
            q=mod[f].predict(np.concatenate([dat[ks[x]][4] for x in i])); c=np.cumsum([0]+[len(dat[ks[x]][1]) for x in i])
            for x,a,b in zip(i,c[:-1],c[1:]): P[x]=q[a:b]
        for k,pp in zip(ks,P):
            j,d,e,M,_=dat[k]; o=res[k]; d1=d-pp; q,wt=fit(d1,e,M[:,0]); a=M[:,0]; pre='' if fk=='0' else f'f{fk}_'; o.update({pre+x:v for x,v in zip(('ch','E','N','vE','vN','cEN'),q)})
            if fk=='0':
                if k[0]==k[1]: COR.write(json.dumps([k[0],[int(x) for x in j],[round(float(x),4) for x in pp]])+'\n')     # instrument part per visit, for pairfit.py
                q0,_=fit(d,e,a); o.update(ch0=q0[0],E0=q0[1],N0=q0[2]); rng=np.random.default_rng(3); o['p'],o['pb'],o['ng']=pvals(d1,wt,a,M[:,4],q[0],(n if k[0]==k[1] else min(n,20000)) if q[0]>10 else 2000,rng); o['n']=len(j); t=M[:,4]; o['c_time']=halves(d1,wt,a,t<np.median(t)); o['c_tel']=halves(d1,wt,a,M[:,1]==0)
                o['h2']=float(solve(d1,wt,np.sin(2*a),np.cos(2*a),np.c_[np.ones(len(a)),np.sin(a),np.cos(a)])[0][0])
    L=[]
    for k,o in res.items():
        r=R[k]; o=dict(target=k[0],star=k[1],de=k[2],dn=k[3],height=r['height'],line=r['line'],flux=r['flux'],respE=r.get('resp',[None,None])[0],respN=r.get('resp',[None,None])[1],**o); b=r.get('bp',{})
        if b.get('i') and len(b['i'])>=12: M=np.array(b['meta'],float); q,_=fit(np.array(b['d']),np.array(b['e']),M[:,0]); o.update(bp_ch=q[0],bp_E=q[1],bp_N=q[2],bp_eE=q[3]**.5,bp_eN=q[4]**.5,bp_height=b['height'])
        L.append(o)
    pd.DataFrame(L).to_csv(O,index=False); print('DONE',len(L),flush=True)
if __name__=='__main__': main()
