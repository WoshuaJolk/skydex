"""Orbit and companion mass of 71 Tau. A = the bright star, B = the companion.
Data: Gaia DR4 single-visit positions, Gaia and TRES velocities, Hipparcos place and motion, motion of the Hyades; the Hubble place of 1999 on request.
Seven quantities that enter linearly (place, motion, distance, centre velocity, Gaia velocity zero point) are solved for every trial orbit; the rest is sampled.
Usage: python fit_orbit.py [quick]       writes numbers.json and figure_draws.csv (about 10 minutes; "quick": 3, coarser)
       python fit_orbit.py hipparcos     repeats the fits with Hubble without the Hipparcos place, its motion, or both; writes numbers_hipparcos.json and adds 600 fits to figure_draws.csv"""
import sys,json,csv,os,time,logging,numpy as np,emcee; logging.getLogger("emcee").setLevel(logging.ERROR)
from scipy.optimize import differential_evolution
H=os.path.dirname(os.path.abspath(__file__))+'/'; QUICK='quick' in sys.argv; KM=4.740470464; REF=2017.5; HST=1999.0945-REF
G=np.loadtxt(H+'gaia_positions.csv',delimiter=',',skiprows=1).T; tG,th,pf,wG,sG=G; S,C=np.sin(np.radians(th)),np.cos(np.radians(th))
R=list(csv.reader(open(H+'velocities.csv')))[1:]; V=np.array([[float(x) for x in r[1:]] for r in R]).T; isG=np.array([r[0].startswith('Gaia') for r in R]); tV,vV,sV=V[0]-REF,V[1],V[2]
# Hipparcos (van Leeuwen 2007): place in mas from the Gaia DR4 reference place, epoch 1991.25, and motion in mas/yr; 1.5 mas allowed for the link between the two frames
HP,HPs,HM,HMs=(-2963.427,537.351),1.5,(114.684,-32.274),(.78,.563)
# Hyades: space motion (km/s, ICRS; Gaia Collaboration 2018) as seen at this place, 0.4 km/s scatter; 1.5 km/s allowed for the velocity scale of a star that spins at 246 km/s
a0,d0=np.radians(66.586987),np.radians(15.618197); VC=np.array([-6.059,45.691,5.544])
E_,N_,R_=np.array([-np.sin(a0),np.cos(a0),0]),np.array([-np.cos(a0)*np.sin(d0),-np.sin(a0)*np.sin(d0),np.cos(d0)]),np.array([np.cos(a0)*np.cos(d0),np.sin(a0)*np.cos(d0),np.sin(d0)]); VE,VN,VR=VC@E_,VC@N_,VC@R_
# Hubble, 1999-02-04: B from A, 104 +- 5 mas along the slit (direction 213.4 deg) and 55 +- 15 mas across it (123.4 deg); see README
HU=((104.,5.,213.43),(55.,15.,123.43)); BEAM=50.
tH=np.linspace(1989.95,1993.18,15)-REF; T=np.concatenate([tG,tV,tH,[HST]]); n1=len(tG); n2=n1+len(tV); n3=n2+len(tH)
def orbit(t,P,e,Tp,ci,w,O):
    """B relative to A for an orbit of size 1: east, north, velocity away from us (size per year). Arrays: orbits x times."""
    P,e,Tp,ci,w,O=[np.atleast_1d(x)[:,None] for x in(P,e,Tp,ci,w,O)]; M=2*np.pi*(((t[None]-Tp)/P+.5)%1-.5); E=M+.85*e*np.sign(M)
    for _ in range(9): s,c=np.sin(E),np.cos(E); f=E-e*s-M; g=1-e*c; E=E-f/(g-.5*f*e*s/g)
    c,s=np.cos(E),np.sin(E); q=np.sqrt(1-e*e); n=2*np.pi/P/(1-e*c); X,Y,dX,dY=c-e,q*s,-s*n,q*c*n; cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O); u,v=X*cw-Y*sw,X*sw+Y*cw
    return u*sO+v*cO*ci,u*cO-v*sO*ci,(dX*sw+dY*cw)*np.sqrt(1-ci*ci)
def solve(x,hub):
    """x: ln P, e, phase of closest approach, cos i, w, node, mass A, ln mass B, light share B, log10 of the extra scatter in Gaia places, Gaia velocities, TRES"""
    lP,e,ph,ci,w,O,MA,lB,f,jp,jg,jt=np.atleast_2d(x).T; P=np.exp(lP); MB=np.exp(lB); M=MA+MB; a=(M*P*P)**(1/3); q=MB/M; Ex,No,Ve=orbit(T,P,e,ph*P,ci,w,O); Ex,No,Ve=[a[:,None]*z for z in(Ex,No,Ve)]; m=len(lP); q_=q[:,None]; f_=f[:,None]
    d=Ex[:,:n1]*S+No[:,:n1]*C; al=-q_*d+f_*d*np.exp(-(d*21.5)**2/(4*BEAM**2))   # shift of the image centre (au): the star's own path plus the pull by the light of B, which fades as the images separate
    hx,hy=(f_-q_)*Ex[:,n2:n3],(f_-q_)*No[:,n2:n3]; tt=tH-tH.mean(); bx,by=hx@tt/(tt@tt),hy@tt/(tt@tt); t0=1991.25-REF; x0,y0=hx.mean(1)+bx*(t0-tH.mean()),hy.mean(1)+by*(t0-tH.mean())
    k=n1+len(tV)+4+3+7; A=np.zeros((m,k,7)); y=np.zeros((m,k)); s=np.ones((m,k)); A[:,:n1,:4]=np.column_stack([S,C,S*tG,C*tG]); A[:,:n1,4]=pf+al; y[:,:n1]=wG; s[:,:n1]=np.sqrt(sG**2+10**(2*jp[:,None]))
    A[:,n1:n2,5]=1; A[:,n1:n2,6]=isG; y[:,n1:n2]=vV+q_*Ve[:,n1:n2]*KM; s[:,n1:n2]=np.sqrt(sV**2+10**(2*np.where(isG,jg[:,None],jt[:,None]))); i=n2
    for col,off,val,er in((0,x0,HP[0],HPs),(1,y0,HP[1],HPs)): A[:,i,col]=1; A[:,i,col+2]=t0; A[:,i,4]=off; y[:,i]=val; s[:,i]=er; i+=1
    for col,off,val,er in((2,bx,HM[0],HMs[0]),(3,by,HM[1],HMs[1])): A[:,i,col]=1; A[:,i,4]=off; y[:,i]=val; s[:,i]=er; i+=1
    for col,v in((2,VE),(3,VN)): A[:,i,col]=1; A[:,i,4]=-v/KM; s[:,i]=.4*21.5/KM; i+=1
    A[:,i,5]=1; y[:,i]=VR; s[:,i]=1.55; i+=1
    for col,(v,er) in enumerate(((0,1e4),(0,1e4),(110,100),(-25,100),(21.9,3),(40,30),(5,4))): A[:,i,col]=1; y[:,i]=v; s[:,i]=er; i+=1
    Aw=A/s[...,None]; yw=y/s; N=np.einsum('mki,mkj->mij',Aw,Aw); b=np.einsum('mki,mk->mi',Aw,yw); z=np.linalg.solve(N,b[...,None])[...,0]
    L=-.5*((yw**2).sum(1)-(b*z).sum(1))-np.log(s[:,:n2]).sum(1)-.5*np.linalg.slogdet(N)[1]; B=np.column_stack([Ex[:,-1],No[:,-1]])*z[:,4:5]
    if hub:
        for v,er,pa in HU: L=L-.5*((B[:,0]*np.sin(np.radians(pa))+B[:,1]*np.cos(np.radians(pa))-v)/er)**2
    return L,z,N,B
LO=np.array([np.log(3),0,-.5,-1,-np.inf,-np.inf,0,np.log(.05),0,-2,-1,-1.5]); HI=np.array([np.log(300),.97,.5,1,np.inf,np.inf,0,np.log(30),.3,1,1.3,.7])
def lnp(x,hub,ma):
    x=np.atleast_2d(x); lo,hi=LO.copy(),HI.copy(); lo[6],hi[6]=ma; ok=((x>=lo)&(x<=hi)).all(1); o=np.full(len(x),-np.inf)
    if ok.any(): v=solve(x[ok],hub)[0]; o[ok]=np.where(np.isfinite(v),v,-np.inf)
    return o
def search(p0,p1,hub,ma,seeds):
    b=[(np.log(p0),np.log(p1)),(0,.95),(-.5,.5),(-1,1),(0,2*np.pi),(0,2*np.pi),ma,(np.log(.2),np.log(8)),(0,.06),(-1,.7),(-.5,1),(-1.5,.7)]
    f=lambda z:np.where(np.isfinite(l:=lnp(z.T,hub,ma)),-l,1e6); o=[differential_evolution(f,b,popsize=8,maxiter=700 if QUICK else 1500,tol=1e-7,mutation=(.4,.9),recombination=.8,seed=q,vectorized=True,updating='deferred',polish=False) for q in range(seeds)]; return sorted(o,key=lambda r:r.fun)
def chain(start,hub,ma,steps,seed=1):
    r=np.random.default_rng(seed); nw=64; p=start+r.normal(size=(nw,12))*[.003,.01,.003,.005,.02,.02,.05,.02,.002,.03,.03,.05]; p[:,8]=abs(p[:,8])+1e-4; p[:,6]=np.clip(p[:,6],ma[0]+.01,ma[1]-.01); p[:,9:]=np.clip(p[:,9:],LO[9:]+.01,HI[9:]-.01); np.random.seed(seed)
    s=emcee.EnsembleSampler(nw,12,lnp,args=(hub,ma),vectorize=True,moves=[(emcee.moves.DEMove(),.7),(emcee.moves.DESnookerMove(),.1),(emcee.moves.StretchMove(),.2)]); s.run_mcmc(p,steps); return s.get_chain(discard=steps//3,thin=20,flat=True),s.get_autocorr_time(quiet=True).max()
q5=lambda v:[round(float(z),4) for z in np.percentile(v,[50,16,84,2.5,97.5])]
def place(X,t,z):   # B from A at time t (years from REF), mas east and north
    P=np.exp(X[:,0]); a=((X[:,6]+np.exp(X[:,7]))*P*P)**(1/3)*z[:,4]; e,n,_=orbit(np.array([t]),P,X[:,1],X[:,2]*P,X[:,3],X[:,4],X[:,5]); return a*e[:,0],a*n[:,0]
def summary(X,hub):
    _,z,N,B=solve(X,hub); r=np.random.default_rng(0); z=z+np.linalg.solve(np.linalg.cholesky(N).transpose(0,2,1),r.standard_normal(z.shape)[...,None])[...,0]
    P,MB,MA,f=np.exp(X[:,0]),np.exp(X[:,7]),X[:,6],X[:,8]; o=dict(period_yr=q5(P),eccentricity=q5(X[:,1]),closest_approach=q5(X[:,2]*P+REF),next_closest_approach=q5(X[:,2]*P+REF+P),tilt_deg=q5(np.degrees(np.arccos(X[:,3]))),mass_A=q5(MA),mass_B=q5(MB),light_share_B=q5(f),light_share_B_95=round(float(np.percentile(f,95)),4),orbit_size_au=q5(((MA+MB)*P*P)**(1/3)),
      swing_of_A_km_s=q5(2*np.pi*((MA+MB)*P*P)**(1/3)*MB/(MA+MB)/P*KM*np.sqrt(1-X[:,3]**2)/np.sqrt(1-X[:,1]**2)),distance_pc=q5(1000/z[:,4]),centre_velocity=q5(z[:,5]),gaia_velocity_zero_point=q5(z[:,6]))
    for n,t in(('1980-08-05',1980.595-REF),('1996-01-09',1996.022-REF),('1999-02-04',HST),('2027-01-15',2027.04-REF)):
        x,y=place(X,t,z); pa=np.degrees(np.arctan2(x,y))%360; c=np.degrees(np.angle(np.exp(1j*np.radians(pa)).mean()))%360; o['separation_mas_'+n]=q5(np.hypot(x,y)); o['direction_deg_'+n]=q5(c+(pa-c+180)%360-180)
    one=light(MB); two=2*light(MB/2); o['share_of_draws_bright_enough_for_one_star']=round(float((f>=.95*one/(1+one)).mean()),3); o['share_of_draws_bright_enough_for_two_equal_stars']=round(float((f>=.95*two/(1+two)).mean()),3); return o,z
# weights and absolute V magnitudes of Hyades stars in double stars (Torres+ 2024, ApJ, table 19); A has M_V 1.19; in Gaia's G band the gap is 0.13 mag smaller because B is redder
HM_=np.array([.6859,.7816,.8236,.9700,1.0174,1.0714,1.1028,1.262,1.3323,1.363]); HV=np.array([8.31,7.133,6.65,5.535,5.21,4.86,4.725,4.026,3.633,3.482]); HF=np.polyfit(np.log10(HM_),HV,2)
def light(m): m=np.asarray(m,float); mv=np.where(m<.6859,8.31+(np.log10(.6859)-np.log10(m))*14,np.polyval(HF,np.log10(np.clip(m,.6859,2.)))); return 10**(-.4*(mv-.13-1.19))
def without_hipparcos():
    global HPs,HMs
    keep=HPs,HMs; out={}; off=1e5
    for name,p,m in(('no_hipparcos',off,(off,off)),('no_hipparcos_place',off,keep[1]),('no_hipparcos_motion',keep[0],(off,off))):
        HPs,HMs=p,m; o=out[name]={}; b={k:search(*k,True,(1.8,2.4),3) for k in((5,12),(12,21),(21,60))}; o['best_ln_L_by_period_with_A_1.8_to_2.4']={f'{k[0]}-{k[1]} yr':[round(float(-v[0].fun),1),round(float(np.exp(v[0].x[0])),1)] for k,v in b.items()}
        for lab,ma in(('A_1.8_to_2.4',(1.8,2.4)),('A_free',(.8,4.5))):
            X,tau=chain(search(12,21,True,ma,2)[0].x,True,ma,9000); X=X[np.random.default_rng(2).choice(len(X),6000,replace=False)]; o[lab]=summary(X,True)[0]; o[lab]['chain_length_over_correlation_time']=round(9000/tau,1)
            if (name,lab)==('no_hipparcos','A_free'):   # 600 of these fits go into the figure
                old=[l for l in open(H+'figure_draws.csv') if not l.startswith('mass_light_no_hipparcos')]; k=np.random.default_rng(4).choice(len(X),600,replace=False); open(H+'figure_draws.csv','w').write(''.join(old)+''.join(f'mass_light_no_hipparcos,{i},{np.exp(q[7]):.4f},{q[8]:.5f}\n' for i,q in enumerate(X[k])))
            print(name,lab,{k:o[lab][k] for k in('period_yr','eccentricity','mass_A','mass_B','light_share_B_95','share_of_draws_bright_enough_for_one_star','separation_mas_2027-01-15','direction_deg_2027-01-15')},flush=True)
        print(name,o['best_ln_L_by_period_with_A_1.8_to_2.4'],flush=True); json.dump(out,open(H+'numbers_hipparcos.json','w'),indent=1)
    HPs,HMs=keep
if __name__=='__main__' and 'hipparcos' in sys.argv: without_hipparcos(); sys.exit()
if __name__=='__main__':
    t0=time.time(); out={}; W=(1.8,2.4); FREE=(.8,4.5); print('blind search, Hubble not used, mass of A 1.8-2.4'); ns=2 if QUICK else 4; best={}
    for a,b in((3,8),(8,12),(12,21),(21,60),(60,300)): r=search(a,b,False,W,ns); best[a]=r[0]; print('  periods %3d-%3d yr: best ln L %.1f at P %.1f yr, e %.2f, B %.2f Suns; all starts %s'%(a,b,-r[0].fun,np.exp(r[0].x[0]),r[0].x[1],np.exp(r[0].x[7]),np.round([-q.fun for q in r],1)),flush=True)
    out['ln_L_loss_against_best']={f'{a}-{b} yr':[round(float(best[a].fun-best[12].fun),1),round(float(np.exp(best[a].x[0])),1)] for a,b in((3,8),(8,12),(12,21),(21,60),(60,300))}
    steps=2500 if QUICK else 9000; keep={}
    for name,hub,ma in(('without_hubble',False,W),('without_hubble_A_free',False,FREE),('with_hubble',True,W),('with_hubble_A_free',True,FREE)):
        s=best[12].x if not hub else search(12,21,True,ma,1)[0].x; X,tau=chain(s,hub,ma,steps); X=X[np.random.default_rng(2).choice(len(X),min(6000,len(X)),replace=False)]; out[name],z=summary(X,hub); keep[name]=(X,z); out[name]['chain_length_over_correlation_time']=round(steps/tau,1)
        print(f'\n{name}: mass of A between {ma} ({time.time()-t0:.0f} s)'); [print('  %-52s %s'%i) for i in out[name].items()]; sys.stdout.flush()
    json.dump(out,open(H+'numbers.json','w'),indent=1)
    # tables for the figure
    X,z=keep['with_hubble']; r=np.random.default_rng(4); j=r.choice(len(X),25,replace=False); P=np.exp(X[:,0]); 
    with open(H+'figure_draws.csv','w') as f:
        f.write('kind,draw,x,y\n')
        for k,i in enumerate(j):
            x=X[i:i+1]; a=((x[:,6]+np.exp(x[:,7]))*P[i]**2)**(1/3); e,n,v=orbit(np.linspace(0,1,121)*P[i],P[i],x[0,1],x[0,2]*P[i],x[0,3],x[0,4],x[0,5]); [f.write(f'orbit,{k},{q[0]:.1f},{q[1]:.1f}\n') for q in np.column_stack([a*z[i,4]*e[0],a*z[i,4]*n[0]])]
            tv=np.arange(2012,2031.01,.2); v=orbit(tv-REF,P[i],x[0,1],x[0,2]*P[i],x[0,3],x[0,4],x[0,5])[2][0]*a*KM*np.exp(x[0,7])/(x[0,6]+np.exp(x[0,7])); [f.write(f'velocity,{k},{q[0]:.1f},{q[1]:.3f}\n') for q in np.column_stack([tv,z[i,5]-v])]
        Xn,zn=keep['without_hubble_A_free']; k=r.choice(len(Xn),600,replace=False); xx,yy=place(Xn[k],HST,zn[k]); [f.write(f'blind_1999,{i},{q[0]:.1f},{q[1]:.1f}\n') for i,q in enumerate(zip(xx,yy))]
        Xa=keep['with_hubble_A_free'][0]; k=r.choice(len(Xa),600,replace=False); [f.write(f'mass_light,{i},{np.exp(q[7]):.4f},{q[8]:.5f}\n') for i,q in enumerate(Xa[k])]
        x=X[solve(X,True)[0].argmax()]; f.write(f'gaia_zero_point,0,{np.median(z[:,6]):.2f},0\n')
    print('done, %.0f s'%(time.time()-t0))
