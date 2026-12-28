"""Require support on distinct nights, then refit each proposed chain dynamically."""
from solar import *
import sys,time,itertools,os
from collections import defaultdict
from scipy.spatial import cKDTree

from fititf import adjust,Fixed,propagate0,elements,mu,L
def proposals(v,d,q):
    seen=defaultdict(list);P=defaultdict(set)
    ids=q[['i','j','k']].values
    epochs=d.ep.values
    t=d.mjd.values
    zs=q.z.values
    for i,abc in enumerate(ids):
        for a,b in itertools.combinations(abc,2):
            for j in seen[(a,b)]:
                if max(zs[i]/zs[j],zs[j]/zs[i])>1.45:continue
                ix=tuple(sorted(set(abc).union(ids[j])))
                if len(ix)!=4 or len(set(epochs[list(ix)]))<4:continue
                if t[ix[-1]]-t[ix[0]]<=12.:continue
                P[ix].update([i,j])
            seen[(a,b)].append(i)
    spans=t[ids[:,2]]-t[ids[:,0]]
    return [(ix,max(js,key=lambda j:spans[j]),len(js)) for ix,js in P.items()]
cols='ids seed votes span n T x y z vx vy vz R a e q inc fesc rms maxerr mag dmag pass truth'.split()
class OrbitFit:
    def __init__(self,v,d,sign=1):
        self.v=v;self.d=d;self.sign=sign
        self.b=axes(v.ra.median(),v.dec.median())[0]
        self.h,self.e,self.n=axes(d.ra.values,d.dec.values)
        self.ep=d.ep.values
        self.mags=d.fitmag.values
        self.truth=d.fake.values if 'fake' in d else np.full(len(d),-1)
        self.t,self.ob,_,ok=sky(v.mjd.to_numpy(),['W84']*len(v));assert ok.all()
        self.ob*=sign
        self.path=Fixed(self.t,self.ob,step=8.)
        self.db={k:(x.index.to_numpy(),cKDTree(self.h[x.index])) for k,x in d.groupby('ep')}
        self.saved={}
    def init(self,r):
        a,b,c=self.ep[[r.i,r.j,r.k]]
        ta,tb,tc=self.t[[a,b,c]]
        oa,ob,oc=self.ob[[a,b,c]]
        k=(tb-ta)/(tc-ta)
        dz=r.vr*(tc-ta)-(oc-oa)@self.b
        p=oa+self.h[r.i]*(r.z-k*dz)/(self.h[r.i]@self.b)
        q=oc+self.h[r.k]*(r.z+(1-k)*dz)/(self.h[r.k]@self.b)
        t=ta-np.linalg.norm(p-oa)/L
        dt=tc-np.linalg.norm(q-oc)/L-t
        v=(q-p)/dt+mu*p/(p@p)**1.5*dt*.5
        return propagate0(np.r_[p,v],self.path.T-t)
    def model(self,ix,y):
        ix=np.array(ix);ep=self.ep[ix]
        key=tuple(ep)
        if key not in self.saved:
            self.saved[key]=Fixed(self.t[ep],self.ob[ep],step=8.,anch=self.path.T)
        path=self.saved[key]
        z,r,n,ier=adjust(path,y,self.h[ix],self.e[ix],self.n[ix],np.full(len(ix),.095),True,120)
        er=np.linalg.norm(r,axis=1)
        return z,er,np.sqrt(np.mean(er*er))
    def extend(self,ix,y):
        i0=list(ix);skips=set(self.ep[i0]);pred=self.path.path(y);mm=self.mags[i0]
        adds=[]
        for j in self.db:
            if j in skips:continue
            idx,tree=self.db[j]
            dist,l=tree.query(pred[j])
            if dist*sec>1.1:continue
            u=idx[l]
            if self.mags[u]<mm.max()-1.25 or self.mags[u]>mm.min()+1.25:continue
            adds.append([dist,u])
        for _,u in sorted(adds):
            ix2=tuple(sorted(ix+(u,)))
            z,r,err=self.model(ix2,y)
            if err<.22 and r.max()<.40 and elements(z)[5]<1.:
                return self.extend(ix2,z)
        return ix,y
    def test(self,ix,rid,r,votes):
        z0=self.init(r)
        y,er,dr=self.model(ix,z0)
        mag=self.mags[list(ix)]
        passed=dr<.22 and er.max()<.4 and elements(y)[5]<1. and np.ptp(mag)<1.25
        if passed and len(ix)<len(self.t):
            ix2,z=self.extend(ix,y)
            if len(ix2)>len(ix):
                ix=ix2;mag=self.mags[list(ix)]
                y,er,dr=self.model(ix,z)
                passed=dr<.22 and er.max()<.4 and elements(y)[5]<1. and np.ptp(mag)<1.25
        truth=self.truth[list(ix)]
        return [' '.join(str(k) for k in ix),rid,votes,np.ptp(self.t[self.ep[list(ix)]]),len(ix),self.path.T,*y,*elements(y),dr,er.max(),np.median(mag),np.ptp(mag),passed,truth[0] if np.ptp(truth)==0 else -1]
