from fit import *; import orb
from scipy.optimize import brentq
def solve_speed(s,E0,T=T1739,tol=.02):
    """scale the Sun-centred speed so that the previous perihelion falls on T (one orbit earlier)"""
    c=sun(E0); y=s-c; rr=np.linalg.norm(y[:3]); d=y[3:]/np.linalg.norm(y[3:]); mk=lambda ia:np.r_[s[:3],d*np.sqrt(GMS*(2/rr-ia))+c[3:]]; f=lambda ia:tprev(mk(ia),E0,T)-T
    lo,hi=getattr(solve_speed,'br',(1/(47.5*AU),1/(40.5*AU)))
    x=getattr(solve_speed,'last',None)
    if x:
        w=2e-5/AU
        if f(x-w)*f(x+w)<0: ia=brentq(f,x-w,x+w,xtol=1e-9/AU); solve_speed.last=ia; return mk(ia)
    ia=brentq(f,lo,hi,xtol=1e-9/AU); solve_speed.last=ia; return mk(ia)
def fit5(f,s0,E0,free,T=T1739,verb=True,it=9,cut=3.5,A0=None,keep=None):
    tdb,ob,ra,de,sg,D=getobs(f); nA=[k for k in range(3) if free[k]]; s=solve_speed(s0,E0,T); A0=np.zeros(3) if A0 is None else A0.copy(); hp=300.; hd=1e-6; hA=3e-8
    for n in range(it):
        y=s-sun(E0); d=y[3:]/np.linalg.norm(y[3:]); u1=np.cross(d,[0,0,1.]); u1/=np.linalg.norm(u1); u2=np.cross(d,u1); V=np.linalg.norm(y[3:]); S=[];A=[]; m=5+len(nA)
        def mk(p):
            z=s.copy(); z[:3]+=p[:3]; z[3:]=sun(E0)[3:]+V*(d+p[3]*u1+p[4]*u2); a=A0.copy(); a[nA]+=p[5:]; return solve_speed(z,E0,T),a
        h=np.r_[[hp]*3,[hd]*2,[hA]*len(nA)]; L_=[mk(np.zeros(m))]+[mk(q*h[k]*np.eye(m)[k]) for q in (1,-1) for k in range(m)]; M=model(np.array([a[0] for a in L_]),np.array([a[1] for a in L_]),E0,tdb,ob)
        dr=(ra-M[0,:,0]+np.pi)%(2*np.pi)-np.pi; res=np.c_[dr*np.cos(de),de-M[0,:,1]]*R_; J=(M[1:m+1]-M[m+1:])/(2*h[:,None,None]); J[:,:,0]*=np.cos(de); J=J*R_
        chi=np.linalg.norm(res,axis=1)/sg; good=(chi<(1e9 if n<3 else 6 if n<5 else cut)) if keep is None else keep; w=np.repeat(1/sg[good],2); Aa=J[:,good].transpose(1,2,0).reshape(-1,m)*w[:,None]; yy=res[good].ravel()*w; c2=yy@yy; nd=len(yy)-m; sc=np.linalg.norm(Aa,axis=0); C_=np.linalg.inv((Aa/sc).T@(Aa/sc))/np.outer(sc,sc)
        if n==it-1: break
        dx=C_@(Aa.T@yy)
        for q in range(8):
            try: s2,A2=mk(dx); break
            except ValueError: dx=dx/3
        s,A0=s2,A2
    if verb: print('  used %d/%d rms %.2f" chi2 %.1f/%d'%(good.sum(),len(good),np.sqrt((res[good]**2).mean()),c2,nd),'A(1e-8 au/d2)',A0*1e8,'+-',np.sqrt(np.diag(C_))[5:]*1e8)
    return dict(s=s,A=A0,C=C_,E0=E0,chi2=c2,nd=nd,res=res,good=good,t=tdb)
if __name__=='__main__':
    for o,f in ([(W,'obs_W1.json'),(X,'obs_X2.json')] if len(sys.argv)<2 else [(X,'obs_X2.json')]):
        t0,x0=nominal(o); s=h2s(x0[0],t0); E0=np.floor(float(o['elements']['tp'])-120)+.5; sE=back(s,t0,E0); print(o['full'],'E0',cal(E0)); solve_speed.last=None
        g=fit(f,sE,E0,(False,)*3,tie=False); keep=g['good']; s=sE; A=None
        for fr,l in (((False,)*3,'gravity only'),((True,False,False),'push A1'),((True,True,False),'A1+A2'),((True,True,True),'A1+A2+A3')):
            r=fit5(f,s,E0,fr,keep=keep,A0=A); s,A=r['s'],r['A']; show(s,E0,'tied to 1739, '+l); orb.save('fit_%s_%d'%(f[4:6],sum(fr)),s=r['s'],A=r['A'],C=r['C'],E0=E0,chi2=r['chi2'],nd=r['nd'])
            b=back(r['s'],E0,T1739+100); e,q,w,om,i=osc(b,T1739+100); print('     in 1739: q %.4f w %.2f Om %.2f i %.2f   (seen: q 0.674 w 104.75 Om 211.04 i 124.26)'%(q,w,om,i),flush=True)
