# gis.py: evidence by importance sampling. Proposal = mixture of Student-t (7 d.o.f.) fitted by EM (own code) in probit coordinates to the tempered-run posterior, refitted once to its own weighted draws. Unbiased whatever the fit; error from the weights.
from ev import *
from scipy.special import gammaln
NU=7.
def em(y,K,rng,nit=25,reg=.03):
    """Gaussian mixture, full covariances; y whitened inside"""
    n,d=y.shape; mu0=y.mean(0); C0=np.cov(y.T)+1e-9*np.eye(d); L=np.linalg.cholesky(C0); z=np.linalg.solve(L,(y-mu0).T).T; m=z[rng.choice(n,K,replace=False)]; S=np.array([np.eye(d)*.5]*K); pi=np.full(K,1/K)
    for it in range(nit):
        lp=np.array([np.log(pi[k])-.5*((np.linalg.solve(np.linalg.cholesky(S[k]),(z-m[k]).T))**2).sum(0)-np.log(np.diag(np.linalg.cholesky(S[k]))).sum() for k in range(K)]); r=np.exp(lp-lse(lp,axis=0)); nk=r.sum(1)
        keep=nk>3*d
        if not keep.all(): r=r[keep]; r/=r.sum(0)+1e-300; nk=r.sum(1); K=len(nk)
        pi=nk/nk.sum(); m=(r@z)/nk[:,None]; S=np.array([((r[k][:,None]*(z-m[k])).T@(z-m[k])+30*reg*np.eye(d))/(nk[k]+30*reg)+reg*.1*np.eye(d) for k in range(K)])
    return pi,mu0+m@L.T,np.array([L@s@L.T for s in S])
class TM:
    def __init__(s,y,K,rng,infl=1.15): 
        pi,mu,S=em(y,K,rng); d=y.shape[1]; s.pi=np.r_[pi*.92,.08]; s.mu=np.vstack([mu,y.mean(0)]); S=np.concatenate([S*infl*(NU-2)/NU,[np.cov(y.T)*1.6+1e-9*np.eye(d)]]); s.C=np.linalg.cholesky(S); s.iC=np.linalg.inv(s.C); s.d=d
    def draw(s,n,rng): k=rng.choice(len(s.pi),n,p=s.pi); g=rng.normal(size=(n,s.d))/np.sqrt(rng.chisquare(NU,n)/NU)[:,None]; return s.mu[k]+np.einsum('nij,nj->ni',s.C[k],g)
    def ln(s,Y):
        d=s.d; c=gammaln((NU+d)/2)-gammaln(NU/2)-d/2*np.log(NU*np.pi); o=np.full(len(Y),-np.inf)
        for p,m,iC in zip(s.pi,s.mu,s.iC): o=np.logaddexp(o,np.log(p)+c+np.log(np.diag(iC)).sum()-(NU+d)/2*np.log1p((((Y-m)@iC.T)**2).sum(1)/NU))
        return o
def gis(m,seed=0,N=1000,n=(20000,40000),K=14,cons=2250.,target=700,nmax=3,smck={},nd_=1500):
    """returns summary dict, posterior draws x"""
    t=time.time(); rng=np.random.default_rng([seed,int(m.D*1000),m.nt]); f=lambda u: m.ll(m.prior(u))+cons; d=m.nd
    zs,lev,nev=smc(f,d,N,rng,**smck); U,L,w=multi([lev]); zm=lse(w); p=np.exp(w-zm); y=ndtri(np.clip(U,1e-9,1-1e-9)); Yp=y[rng.choice(len(p),5000,p=p)]; Yp=Yp+rng.normal(size=Yp.shape)*1e-3; keepY=[];keepr=[];keepl=[]
    def stage(q,n):
        Y=q.draw(n,rng); lq=q.ln(Y); l=np.full(n,-np.inf); ok=(np.abs(Y)<5.9).all(1); V=ndtr(Y[ok]); l[ok]=np.concatenate([f(V[a:a+2000]) for a in range(0,len(V),2000)]); l=np.where(np.isfinite(l),l,-np.inf); return Y,l,l-.5*(Y**2).sum(1)-d/2*np.log(2*np.pi)-lq
    ES=lambda r: (lambda q: q.sum()**2/(q*q).sum())(np.exp(r-r.max()))
    q=TM(Yp,K,rng); Y,l,r=stage(q,n[0]); hist=[(lse(r)-np.log(len(r)),ES(r))]
    for it in range(nmax):   # refit to the weighted draws (weights cut at the 40th largest so that single points do not rule) mixed with the tempered posterior
        c=np.sort(r)[-40]; pr=np.exp(np.minimum(r,c)-c); pr/=pr.sum(); Yq=np.vstack([Y[rng.choice(len(r),5000,p=pr)],Yp[:2500]]); Yq=Yq+rng.normal(size=Yq.shape)*.03*Yq.std(0); q=TM(Yq,K+6,rng); Y,l,r=stage(q,n[1]); hist.append((lse(r)-np.log(len(r)),ES(r)))
        if hist[-1][1]>target: break
    # last stage gives the answer (its proposal does not depend on its own draws)
    Z,E=hist[-1]; wt=np.exp(r-lse(r)); i=rng.choice(len(r),nd_,p=wt); x=m.prior(ndtr(Y[i])); r1=np.concatenate([m.ll(x[a:a+500],True)[1] for a in range(0,nd_,500)]); fr=m.frac(x)
    k=m.nt; M=x[:,k]; Q=lambda v: np.percentile(v,[2.5,16,50,84,97.5]).round(3).tolist()
    o=dict(D=m.D,box=m.box,fam=m.fam,surf=m.surf,lnZ=float(Z),err=float(1/np.sqrt(E)),ESS=float(E),big=float(wt.max()),lnZ_temp=float(zm),stages=[(round(float(a),2),int(b)) for a,b in hist],ln_inf1=float(lse(r1)-np.log(nd_)),lmax=float(l.max()),M=Q(M),R=Q(x[:,k+1]),T=Q(np.exp(x[:,0])),NH=Q(x[:,k+2]),inf=Q(np.exp(x[:,-1])),p=Q(fr))
    if m.box=='normal':
        for a in('msp','flat'): o['ln_'+a]=float(np.log(np.exp(np.log(MP[a](M)/MN[a])-np.log(top(M)/MN['birth'])).mean()))
    if m.surf!='U': o.update(T2=Q(np.exp(x[:,1])),f=Q(np.exp(x[:,2])))
    o['t']=time.time()-t; return o,x,fr,r1
def show(o): return '%s D %.2f %-6s %-3s %s lnZ %.2f +- %.2f (tempered %.2f; stages %s; big %.3f) inf1 %+.2f lmax %.1f | M %.2f R %.1f T %.2f p %.2f [%.2f-%.2f] inf %.2f | t %.0f'%(o.get('atm',''),o['D'],o['box'],o['fam'],o['surf'],o['lnZ'],o['err'],o['lnZ_temp'],o['stages'],o['big'],o['ln_inf1'],o['lmax'],o['M'][2],o['R'][2],o['T'][2],o['p'][2],o['p'][1],o['p'][3],o['inf'][2],o['t'])
if __name__=='__main__':
    j=setup0()
    for D,su,at,bx,fa in ((2.5,'U','carbatm','normal','i'),(2.5,'S','carbatm','normal','i'),(2.5,'H','carbatm','light','i'),(2.0,'S','nsx','light','ii'),(1.81,'S','carbatm','normal','i')):
        m=Fix(j.sd,j.img,j.le,D,su,at,bx,fa)
        for s in (1,2): print(show(gis(m,s)[0]),flush=True)
