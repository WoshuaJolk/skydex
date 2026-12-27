"""Orbits from TESS times + ASAS-SN readings (bins cut at the season gaps): grid in period, eccentricity, date; size, angle, zero and period correction are linear. Test: TESS-only curves against ASAS-SN outside the TESS years."""
from asn import *
FL=dict(tess=8.,asn=60.)
def points(i):
    o=Clk(i);G,L=o.seasons();k=o.b.k.values;O=[]
    for l in L:
        # gain over no eclipse at all, and a reading that is not at the edge
        if l[3]>12 and l[4]>=2 and abs(l[1])<6900:
            c=l[-1]-l[-1].min();j=c.argmin();ok=c<4;h=(G[ok].max()-G[ok].min())/4;O.append((l[0],l[1],max(h,100.)))
    return o,np.array(O)
def table(o,O):
    b=o.b;t=np.r_[b.t,O[:,0]];y=np.r_[b.r,O[:,1]];e=np.r_[np.hypot(b.e,FL['tess']),np.hypot(O[:,2],FL['asn'])];Z=np.c_[np.r_[(b.k==0)*1.,np.ones(len(O))],np.r_[(b.k==1)*1.,np.zeros(len(O))]];Z=Z[:,Z.any(0)]
    return t,y,e,Z,np.r_[np.zeros(len(b)),np.ones(len(O))].astype(bool)
def kep(t,P,e,T):
    M=2*np.pi*(t-T)/P;E_=M+e*np.sin(M)
    for _ in range(25):E_=E_-(E_-e*np.sin(E_)-M)/(1-e*np.cos(E_))
    return np.cos(E_)-e,np.sin(E_)
def ls(X,y,e,k=None):
    k=np.ones(len(y),bool) if k is None else k;w=1/e[k];q=np.linalg.lstsq(X[k]*w[:,None],y[k]*w,rcond=None)[0];return (((y[k]-X[k]@q)*w)**2).sum(),q
def grid(t,y,e,Z,Ps,es=(0,.15,.3,.45,.6,.7,.8),nT=24,k=None):
    B=[];x=(t-2700)/1000
    for P in Ps:
        for ec in es:
            for T in(np.arange(nT)/nT*P+2700 if ec else [2700.]):
                a,b=kep(t,P,ec,T);c,q=ls(np.c_[Z,x,a,b],y,e,k);B.append((c,P,ec,T,np.hypot(q[-2]*1,q[-1]/max(.05,(1-ec*ec)**.5))))
    return np.array(B)
def job(i):
    o,O=points(i);t,y,e,Z,A=table(o,O);x=(t-2700)/1000;out={'i':i,'nA':len(O)}
    b=o.b;gap=(t<b.t.min()-60)|(t>b.t.max()+60);new=A&gap;lo=A&~gap;out['new']=new.sum()
    for nm,c in(('line',[]),('quad',[x**2]),('cubic',[x**2,x**3])):
        X=np.c_[Z,x,*c] if c else np.c_[Z,x];c1,q=ls(X,y,e,~A);r=(y-X@q)/e;ca,_=ls(X,y,e);out[nm]=(c1,(r[lo]**2).sum(),(r[new]**2).sum(),ca)
    B=grid(t,y,e,Z,np.geomspace(300,11000,130));nd=len(t)-Z.shape[1]-6;j=B[:,0].argmin();sc=max(1,B[j,0]/nd);ok=B[:,0]<B[j,0]+4*sc;ok1=B[:,0]<B[j,0]+1*sc;out['orbit']=B[j];out['P95']=(B[ok,1].min(),B[ok,1].max());out['P68']=(B[ok1,1].min(),B[ok1,1].max());out['e95']=(B[ok,2].min(),B[ok,2].max());out['A95']=(B[ok,4].min(),B[ok,4].max());out['nd']=nd
    C=grid(t,y,e,Z,np.geomspace(300,11000,130),k=~A);j2=C[:,0].argmin();ok=C[:,0]<C[j2,0]+4*max(1,C[j2,0]/max(1,(~A).sum()-Z.shape[1]-6));out['tessP95']=(C[ok,1].min(),C[ok,1].max(),C[j2,1],C[j2,0]);prof=np.array([[P,B[B[:,1]==P,0].min(),C[C[:,1]==P,0].min()] for P in np.unique(B[:,1])]);np.save(f'prof_{i}.npy',prof);pd.DataFrame(dict(t=t,y=y,e=e,asn=A,new=new)).to_csv(f'pts_{i}.csv',index=False);return out
if __name__=='__main__':
    with Pool(6) as p:R=p.map(job,IDS)
    for o in R:
        print('\n##',o['i'],'ASAS-SN readings',o['nA'],'outside TESS years',o['new'])
        for nm in('line','quad','cubic'):print('  %-6s chi2: TESS fit %.0f | ASAS-SN inside %.0f | ASAS-SN outside (forecast) %.0f | all refitted %.0f'%((nm,)+o[nm]))
        print('  orbit  chi2 %.0f / %d  P %.0f e %.2f T %.0f amp %.0f s | P 68%% %.0f-%.0f 95%% %.0f-%.0f e95 %.2f-%.2f amp95 %.0f-%.0f'%(o['orbit'][0],o['nd'],*o['orbit'][1:],*o['P68'],*o['P95'],*o['e95'],*o['A95']),'| TESS only: P 95%% %.0f-%.0f best %.0f chi2 %.0f'%o['tessP95'])
