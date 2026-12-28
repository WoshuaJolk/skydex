"""A second, separately written fit of the orbit of 71 Tau, to test fit_orbit.py and to try the lunar occultation of 1980. A = the bright star, B = the companion.
Usage: python second_fit.py [case ...]     (numpy, scipy, emcee, numba; 3 to 6 minutes per case; writes numbers_second_fit.json)
Cases: all, all_free (weight of A left free), no_hubble, no_hipparcos, no_hipparcos_free, wide_hipparcos (Hipparcos errors 3.3 and 2 times larger), heavy_A (A of 2.6 to 3.4, as for a close pair), heavy_A_no_hipparcos, occultation, occultation_no_hipparcos"""
import sys,os,csv,json,numpy as np,numba as nb,emcee; from scipy.optimize import differential_evolution
H=os.path.dirname(os.path.abspath(__file__))+'/'; KM=4.740470464; T0=2017.5
g=np.loadtxt(H+'gaia_positions.csv',delimiter=',',skiprows=1); s,c=np.sin(np.radians(g[:,1])),np.cos(np.radians(g[:,1])); D=np.column_stack([g[:,0],s,c,g[:,2],g[:,3],g[:,4]])
V=np.array([[float(r[1])-T0,float(r[2]),float(r[3]),float(r[0].startswith('Gaia'))] for r in list(csv.reader(open(H+'velocities.csv')))[1:]])
RA,DE=66.58698675,15.61819708; ra,de=np.radians(RA),np.radians(DE); hx,hy=(66.58613202-RA)*np.cos(de)*3.6e6,(15.61834634-DE)*3.6e6   # Hipparcos place (van Leeuwen 2007) against the Gaia DR4 place
U=np.array([-6.059,45.691,5.544]); UE=U@[-np.sin(ra),np.cos(ra),0]; UN=U@[-np.sin(de)*np.cos(ra),-np.sin(de)*np.sin(ra),np.cos(de)]; UR=U@[np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]   # motion of the Hyades (Gaia Collaboration 2018)
C=np.array([hx,hy,UE,UN,UR,1999.0945-T0,1980.5949-T0]); HT=np.linspace(-27.55,-24.32,23)   # last: visits of Hipparcos
@nb.njit
def kepler(M,e):   # Newton steps kept inside a shrinking bracket
    M=(M+np.pi)%(2*np.pi)-np.pi; lo,hi=-np.pi,np.pi; E=M+e*np.sin(M)
    for _ in range(60):
        f=E-e*np.sin(E)-M
        if f>0: hi=E
        else: lo=E
        N=E-f/(1-e*np.cos(E))
        if N<=lo or N>=hi: N=.5*(lo+hi)
        if abs(N-E)<1e-11: return N
        E=N
    return E
@nb.njit
def rel(t,P,e,Tp,ci,w,O):   # B from A for an orbit of size 1: north, east, speed away from us
    E=kepler(2*np.pi*(t-Tp)/P,e); q=np.sqrt(1-e*e); X=np.cos(E)-e; Y=q*np.sin(E); n=2*np.pi/P/(1-e*np.cos(E)); cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    return (cw*cO-sw*sO*ci)*X+(-sw*cO-cw*sO*ci)*Y,(cw*sO+sw*cO*ci)*X+(-sw*sO+cw*cO*ci)*Y,np.sqrt(max(0.,1-ci*ci))*(-sw*np.sin(E)*n+cw*q*np.cos(E)*n)
@nb.njit
def add(N,b,r,y,s):
    for i in range(7):
        b[i]+=r[i]*y/s/s
        for j in range(7): N[i,j]+=r[i]*r[j]/s/s
    return (y/s)**2
@nb.njit
def logl(x,D,V,HT,C,o,out):   # o: Hubble on, error of the Hipparcos place (0 = off), factor on the error of its motion (0 = off), error of the occultation direction in degrees (0 = off)
    P=np.exp(x[0]); e=x[1]; Tp=x[2]*P; ci=x[3]; w=x[4]; O=x[5]; MB=np.exp(x[7]); f=x[8]; ja,jg,jt=10**x[9],10**x[10],10**x[11]; a=((x[6]+MB)*P*P)**(1/3); q=MB/(x[6]+MB); N=np.zeros((7,7)); b=np.zeros(7); r=np.zeros(7); c=0.; l=0.
    for i in range(len(D)):
        n,ea,_=rel(D[i,0],P,e,Tp,ci,w,O); d=a*(ea*D[i,1]+n*D[i,2]); r[:]=0; r[0]=D[i,1]; r[1]=D[i,2]; r[2]=D[i,1]*D[i,0]; r[3]=D[i,2]*D[i,0]; r[4]=D[i,3]-q*d+f*d*np.exp(-(d*21.6/100)**2); s=np.sqrt(D[i,5]**2+ja*ja); c+=add(N,b,r,D[i,4],s); l+=np.log(s)
    for i in range(len(V)):
        z=rel(V[i,0],P,e,Tp,ci,w,O)[2]; r[:]=0; r[5]=1; r[6]=V[i,3]; s=np.sqrt(V[i,2]**2+(jg*jg if V[i,3]>0 else jt*jt)); c+=add(N,b,r,V[i,1]+q*a*z*4.740470464,s); l+=np.log(s)
    tm=HT.mean(); m=len(HT); nn=np.zeros(m); ee=np.zeros(m)
    for i in range(m): n,ea,_=rel(HT[i],P,e,Tp,ci,w,O); nn[i]=(f-q)*a*n; ee[i]=(f-q)*a*ea
    vv=((HT-tm)**2).sum(); bE=((HT-tm)*ee).sum()/vv; bN=((HT-tm)*nn).sum()/vv; t0=1991.25-2017.5
    if o[1]>0:
        r[:]=0; r[0]=1; r[2]=t0; r[4]=ee.mean()+bE*(t0-tm); c+=add(N,b,r,C[0],o[1]); r[:]=0; r[1]=1; r[3]=t0; r[4]=nn.mean()+bN*(t0-tm); c+=add(N,b,r,C[1],o[1])
    if o[2]>0:
        r[:]=0; r[2]=1; r[4]=bE; c+=add(N,b,r,114.684,.78*o[2]); r[:]=0; r[3]=1; r[4]=bN; c+=add(N,b,r,-32.274,.563*o[2])
    r[:]=0; r[2]=1; r[4]=-C[2]/4.740470464; c+=add(N,b,r,0.,1.823); r[:]=0; r[3]=1; r[4]=-C[3]/4.740470464; c+=add(N,b,r,0.,1.823); r[:]=0; r[5]=1; c+=add(N,b,r,C[4],1.55)
    r[:]=0; r[4]=1; c+=add(N,b,r,21.9,3.); r[:]=0; r[5]=1; c+=add(N,b,r,39.,30.); r[:]=0; r[6]=1; c+=add(N,b,r,5.,4.)
    z=np.linalg.solve(N,b); L=-.5*(c-(b*z).sum())-l-.5*np.linalg.slogdet(N)[1]; n,ea,_=rel(C[5],P,e,Tp,ci,w,O); n*=a*z[4]; ea*=a*z[4]; u=np.radians(213.43); v=np.radians(123.43)
    if o[0]>0: L-=.5*((ea*np.sin(u)+n*np.cos(u)-104)/5)**2+.5*((ea*np.sin(v)+n*np.cos(v)-55)/15)**2   # Hubble place, as in fit_orbit.py
    n,ea,_=rel(C[6],P,e,Tp,ci,w,O); k=np.radians(173.2); al=a*z[4]*(ea*np.sin(k)+n*np.cos(k)); ac=a*z[4]*(ea*np.cos(k)-n*np.sin(k))
    if o[3]>0: s=np.sqrt(1+(ac*np.radians(o[3]))**2); L+=-.5*((al-8.9)/s)**2-np.log(s)   # occultation of 1980.5949: 8.9 mas along direction 173.2 degrees (Peterson et al. 1981, from the Fourth Interferometric Catalog)
    out[0]=z[4]; out[1]=al; return L
LO=np.array([np.log(3),0,-.5,-1,-1e9,-1e9,0,np.log(.05),0,-2,-1,-1.5]); HI=np.array([np.log(300),.97,.5,1,1e9,1e9,0,np.log(30),.3,1,1.3,.7])
@nb.njit
def many(X,D,V,HT,C,o,lo,hi):
    L=np.full(len(X),-np.inf); out=np.zeros(2)
    for k in range(len(X)):
        if np.all(X[k]>=lo) and np.all(X[k]<=hi):
            y=logl(X[k],D,V,HT,C,o,out)
            if np.isfinite(y): L[k]=y
    return L
q5=lambda v:[round(float(z),4) for z in np.percentile(v,[50,16,84,2.5,97.5])]
S,F=(1.8,2.4),(.8,4.5); CASES={'all':([1,1.5,1,0],S),'all_free':([1,1.5,1,0],F),'no_hubble':([0,1.5,1,0],S),'no_hipparcos':([1,0,0,0],S),'no_hipparcos_free':([1,0,0,0],F),'wide_hipparcos':([1,5.,2,0],S),'heavy_A':([1,1.5,1,0],(2.6,3.4)),'heavy_A_no_hipparcos':([1,0,0,0],(2.6,3.4)),'occultation':([1,1.5,1,5.],S),'occultation_no_hipparcos':([1,0,0,5.],S)}
def run(name,steps=12000):
    o,ma=np.array(CASES[name][0],float),CASES[name][1]; lo,hi=LO.copy(),HI.copy(); lo[6],hi[6]=ma; B=[(np.log(12),np.log(21)),(0,.95),(-.5,.5),(-1,1),(0,2*np.pi),(0,2*np.pi),ma,(np.log(.2),np.log(8)),(0,.06),(-1,.7),(-.5,1),(-1.5,.7)]
    f=lambda z:np.where(np.isfinite(l:=many(np.ascontiguousarray(z.T),D,V,HT,C,o,lo,hi)),-l,1e6); b=min((differential_evolution(f,B,popsize=10,maxiter=1500,tol=1e-7,mutation=(.35,.95),recombination=.8,seed=k,vectorized=True,updating='deferred',polish=False) for k in range(4)),key=lambda r:r.fun)
    r=np.random.default_rng(7); p=b.x+r.normal(size=(72,12))*[.004,.01,.004,.006,.03,.03,.06,.03,.002,.04,.04,.06]; p[:,8]=np.clip(abs(p[:,8]),1e-6,.2); p[:,6]=np.clip(p[:,6],ma[0]+.02,ma[1]-.02); p[:,9:]=np.clip(p[:,9:],LO[9:]+.02,HI[9:]-.02); np.random.seed(7)
    m=emcee.EnsembleSampler(72,12,lambda X:many(np.ascontiguousarray(X),D,V,HT,C,o,lo,hi),vectorize=True,moves=[(emcee.moves.DEMove(),.75),(emcee.moves.DEMove(gamma0=1.),.1),(emcee.moves.StretchMove(),.15)]); m.run_mcmc(p,steps); X=m.get_chain(discard=steps//3,thin=20,flat=True); X=X[r.choice(len(X),6000,replace=False)]
    Z=np.zeros((len(X),2)); [logl(x,D,V,HT,C,o,z) for x,z in zip(X,Z)]; P=np.exp(X[:,0]); z=np.zeros(2); logl(b.x,D,V,HT,C,o,z); d=dict(best_ln_L=round(-float(b.fun),2),period_yr=q5(P),eccentricity=q5(X[:,1]),mass_A=q5(X[:,6]),mass_B=q5(np.exp(X[:,7])),light_share_B_95=round(float(np.percentile(X[:,8],95)),4),along_the_occultation_direction_1980_mas=q5(Z[:,1]),the_same_in_the_best_fit=round(float(z[1]),1))
    for t in(1980.595,1999.0945,2027.04):
        y=np.array([rel(t-T0,k,x[1],x[2]*k,x[3],x[4],x[5])[:2] for x,k in zip(X,P)])*(((X[:,6]+np.exp(X[:,7]))*P*P)**(1/3)*Z[:,0])[:,None]; pa=np.degrees(np.arctan2(y[:,1],y[:,0]))%360; k=np.degrees(np.angle(np.exp(1j*np.radians(pa)).mean()))%360; d[f'separation_mas_{t:.1f}']=q5(np.hypot(*y.T)); d[f'direction_deg_{t:.1f}']=q5(k+(pa-k+180)%360-180)
    d['chain_length_over_correlation_time']=round(steps/m.get_autocorr_time(quiet=True).max(),1); return d
if __name__=='__main__':
    J=os.environ.get('OUT',H+'numbers_second_fit.json')
    for n in sys.argv[1:] or CASES: d=run(n); a=json.load(open(J)) if os.path.exists(J) else {}; a[n]=d; json.dump(a,open(J,'w'),indent=1); print(n,json.dumps(d),flush=True)
