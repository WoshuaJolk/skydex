"""J0444-5903 (Gaia DR4 4774044513886434560): light cycle from Gaia, velocities of the red dwarf from seven SDSS exposures, the orbit, the companion's mass.
Reads gaia_g.csv, exposures.csv, spectra.csv, blue.csv in this folder; prints every number of the page and writes velocities.csv and numbers.json. About 15 seconds.
    uv run --with numpy,scipy python measure.py"""
import numpy as np, csv, json
from scipy.optimize import least_squares, brentq
C=299792.458; TAU=2*np.pi; OUT={}; rows=lambda f:np.array([[float(x) for x in r] for r in list(csv.reader(open(f)))[1:]])

# 1. Light: one sine wave plus a constant, free frequency. Extra scatter is added to the errors until chi2 per degree of freedom is 1.
t,m,e=rows('gaia_g.csv').T; T0=57900.
def sine(f,s): A=np.column_stack([np.ones(len(t)),np.cos(TAU*f*(t-T0)),np.sin(TAU*f*(t-T0))]); N=np.linalg.inv((A/s[:,None]**2).T@A); c=N@(A/s[:,None]**2).T@m; return ((m-A@c)**2/s**2).sum(),c,N
def share(F,Y,s):                                             # share of the scatter explained by a sine at each frequency, for every column of Y
    w=1/s**2/(1/s**2).sum(); Y=Y-w@Y; yy=w@Y**2; o=[]
    for f in np.array_split(F,len(F)//2000+1):
        a=TAU*np.outer(f,t-T0); c,s_=np.cos(a),np.sin(a); cw,sw=c*w,s_*w; c0,s0=cw.sum(1),sw.sum(1); cc=(cw*c).sum(1)-c0**2; ss=(sw*s_).sum(1)-s0**2; cs=(cw*s_).sum(1)-c0*s0; yc,ys=cw@Y,sw@Y; d=cc*ss-cs**2; o.append((ss[:,None]*yc**2+cc[:,None]*ys**2-2*cs[:,None]*yc*ys)/d[:,None]/yy)
    return np.concatenate(o)
s=np.hypot(e,.01); F=np.arange(.05,40,1/np.ptp(t)/5); rng=np.random.default_rng(1); p=share(F,np.column_stack([m]+[m[rng.permutation(len(m))] for _ in range(200)]),s); f0=F[p[:,0].argmax()]
print(f'Gaia: {len(t)} visits; best frequency below 40 per day: {f0:.4f} per day, explains {p[:,0].max():.3f} of the scatter; best of 200 shuffled copies {p[:,1:].max():.3f}')
print(f'  the 0.736026 days (17.7 hours) of Gaia DR4 vari_rotation_modulation explain {share(np.array([1/.736026]),m[:,None],s)[0,0]:.3f}')
j=brentq(lambda j:min(sine(f,np.hypot(e,j))[0] for f in np.linspace(f0-3e-4,f0+3e-4,41))-(len(t)-4),.001,.05); s=np.hypot(e,j); g=np.linspace(f0-3e-4,f0+3e-4,6001); x=np.array([sine(f,s)[0] for f in g]); f=g[x.argmin()]; ef=np.ptp(g[x<x.min()+1])/2; _,c,N=sine(f,s); amp=np.hypot(c[1],c[2]); P=2/f
print(f'  {f:.6f} +- {ef:.6f} per day: cycle {1440/f:.4f} min, twice the cycle {2880/f:.4f} +- {2880*ef/f**2:.4f} min; half-range {amp:.3f} +- {np.sqrt((N[1,1]+N[2,2])/2):.3f} mag; extra scatter {j:.3f} mag')
near=60312.7; a=np.arctan2(c[2],c[1])/TAU; TF=T0+(a+np.round((near-T0)*f-a))/f; eT=np.hypot(np.sqrt(N[1,1]*c[2]**2+N[2,2]*c[1]**2-2*N[1,2]*c[1]*c[2])/amp**2/TAU/f,abs(near-t.mean())*ef/f); print(f'  faintest near the SDSS nights at {TF:.5f} +- {eT:.5f} (BJD_TDB - 2400000.5); the error is {eT/P:.3f} of an orbit')

# 2. Velocities: the sodium pair 8185.505, 8197.077 A (vacuum) as two Gaussians of one width on a sloping line; H-alpha emission (6564.61 A) as one Gaussian.
tx=rows('exposures.csv')[:,1]; Q=rows('spectra.csv'); V=[]; G=lambda w,l,v,s:np.exp(-.5*((w-l*(1+v/C))/s)**2)
def fit(y,s,mod,starts,lo,hi): r=min((least_squares(lambda p:(y-mod(p))/s,p0,bounds=(lo,hi)) for p0 in starts),key=lambda r:r.cost); q=2*r.cost/(len(y)-len(r.x)); return r.x,np.sqrt(np.linalg.inv(r.jac.T@r.jac)[0,0]*max(q,1))
SOD=lambda p,w:p[6]*(p[4]+p[5]*(w-8190)/50)*(1-p[1]*G(w,8185.505,p[0],p[3])-p[2]*G(w,8197.077,p[0],p[3]))
def sodium(i): k=(Q[:,0]==i)&(Q[:,3]>0)&(Q[:,1]>8140)&(Q[:,1]<8245); w,y=Q[k,1],Q[k,2]; M=np.median(y); r=fit(y,1/np.sqrt(Q[k,3]),lambda p:SOD([*p,M],w),[[v,.3,.3,3,1,0] for v in(-300,-100,100,300)],[-700,0,0,1.2,.5,-1],[700,1,1,9,2,1]); return [*r[0],M],r[1]
def halpha(i): k=(Q[:,0]==i)&(Q[:,3]>0)&(Q[:,1]>6530)&(Q[:,1]<6600); w,y=Q[k,1],Q[k,2]; return fit(y,1/np.sqrt(Q[k,3]),lambda p:p[1]*G(w,6564.61,p[0],p[2])+p[3]+p[4]*(w-6564.61)/35,[[v,y.max(),3,np.median(y),0] for v in(-250,0,250)],[-700,0,1,-50,-50],[700,999,12,99,50])
SO=[sodium(i) for i in range(1,8)]; HA=[halpha(i) for i in range(1,8)]; v,ev=np.array([(r[0][0],r[1]) for r in SO]).T; vh,eh=np.array([(r[0][0],r[1]) for r in HA]).T; phi=((tx-TF)/P)%1
# 3. Orbit: a circle, exposures of 900 s smeared; phase 0 = faintest light with the red dwarf in front
def orbit(v,ev,P,phase='free'):
    a=TAU*(tx-TF)/P; k=np.sinc(900/86400/P); A=np.column_stack([np.ones(7)]+([] if phase=='none' else [k*np.sin(a)])+([k*np.cos(a)] if phase=='free' else [])); N=np.linalg.inv((A/ev[:,None]**2).T@A); c=N@(A/ev[:,None]**2).T@v; return ((v-A@c)**2/ev**2).sum(),c,N
if __name__=='__main__':
    csv.writer(open('velocities.csv','w')).writerows([['exposure','mid_bjd_tdb_minus_2400000.5','orbital_phase','sodium_km_s','error','H_alpha_km_s','error']]+[[i+1,f'{tx[i]:.6f}',f'{phi[i]:.3f}',f'{v[i]:.1f}',f'{ev[i]:.1f}',f'{vh[i]:.1f}',f'{eh[i]:.1f}'] for i in range(7)])
    print('Sodium velocities (phase: km/s):',' '.join(f'{a:.2f}: {b:+.0f} +- {d:.0f};' for a,b,d in zip(phi,v,ev)),f'range {np.ptp(v):.0f} +- {np.hypot(ev[v.argmax()],ev[v.argmin()]):.0f}'); print('H-alpha velocities:',' '.join(f'{b:+.0f} +- {d:.0f};' for b,d in zip(vh,eh)))
    z=orbit(v,ev,P,'none')[0]; one=orbit(v,ev,P/2); fr=orbit(v,ev,P); lk=orbit(v,ev,P,'locked'); u=fr[1][1:]; K=np.hypot(*u); eK=np.sqrt(u@fr[2][1:,1:]@u)/K; w=np.array([u[1],-u[0]])/K**2; edp=np.sqrt(w@fr[2][1:,1:]@w)/TAU
    print(f'chi2 of the sodium velocities: constant {z:.0f} (6 degrees of freedom); orbit = light cycle {one[0]:.0f} (4); orbit = twice the light cycle {fr[0]:.1f} (4)'); print(f'  K {K:.1f} +- {eK:.1f} km/s with free phase, {lk[1][1]:.1f} +- {lk[2][1,1]**.5:.1f} with the phase of the light; velocity rises through its mean {np.arctan2(-u[1],u[0])/TAU:.3f} +- {np.hypot(edp,eT/P):.3f} of an orbit after faintest light')
    h=orbit(vh,eh,P,'locked'); print(f'  H-alpha emission, one Gaussian, same phase: half-range {h[1][1]:.0f} +- {h[2][1,1]**.5:.0f} km/s'); fs=np.arange(4,14,.002); xs=np.array([orbit(v,ev,1/q)[0] for q in fs]); print('  orbits that the velocities alone allow (min, chi2 for 4):',[(round(float(1440/fs[i]),1),round(float(xs[i]),1)) for i in range(1,len(fs)-1) if xs[i]<min(xs[i-1],xs[i+1]) and xs[i]<30])
    # 4. Masses. Red dwarf: 2MASS K 13.301 and the Gaia DR4 parallax with the relation of Mann et al. 2019 (n = 5); radii: Mann et al. 2015
    plx=6.3565; mk=13.301+5*np.log10(plx/100); mann=lambda M:10**sum(a*(M-7.5)**i for i,a in enumerate((-.642,-.208,-8.43e-4,7.87e-3,1.42e-4,-2.13e-4))); rad=lambda M:1.9515-.3520*M+.01680*M**2; m2=mann(mk); fm=lambda K:1.036149e-7*K**3*P; m1=lambda K,m,i=90:brentq(lambda x:(x*np.sin(np.radians(i)))**3/(x+m)**2-fm(K),.01,30)
    egg=lambda q:.49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3))); sep=lambda a,b:4.2083*((a+b)*P*P)**(1/3)
    print(f'distance {1000/plx:.0f} pc = {3261.56/plx:.0f} light-years; M_K {mk:.2f}; red dwarf {m2:.2f} suns')
    for k in(277,292): print(f'  K {k} km/s: mass function {fm(k):.3f} suns; least companion mass for a red dwarf of 0.15, 0.20, {m2:.2f} suns:',' '.join(f'{m1(k,x):.2f}' for x in(.15,.2,m2)))
    print(f'  least companion mass (red dwarf of {m2:.2f} suns) for each orbit that the velocities alone allow:',' '.join(f'{1440/fs[i]:.1f} min {m1(np.hypot(*orbit(v,ev,1/fs[i])[1][1:])*(1/fs[i]/P)**(1/3),m2):.2f};' for i in range(1,len(fs)-1) if xs[i]<min(xs[i-1],xs[i+1]) and xs[i]<30))
    for M,r in((m1(277,.15),.15),(m1(277,m2),m2)): MK=brentq(lambda x:mann(x)-M,4,10); print(f'  a normal star of {M:.2f} suns: {10**(.4*(mk-MK)):.1f} times the K light of the whole system; radius {rad(MK):.2f} suns, room in the orbit {sep(M,r)*egg(M/r):.2f}')
    M1=m1(281,m2); print(f'  red dwarf: normal radius {rad(mk):.3f}, room {sep(M1,m2)*egg(m2/M1):.3f} suns, so it fills {rad(mk)/(sep(M1,m2)*egg(m2/M1)):.2f}; a companion of 1.4 suns needs a tilt of {brentq(lambda i:m1(281,m2,i)-1.4,20,89):.0f} degrees')
    B=rows('blue.csv'); k=(B[:,0]>4200)&(B[:,0]<4800); print(f'blue light at 4,200 to 4,800 A: {np.median(B[k,1])/np.median(B[k,2]):.1f} times that of the best-matching plain red dwarf')
    json.dump(dict(gaia_visits=len(t),light_cycle_min=round(1440/f,4),orbit_min=round(2880/f,4),orbit_error_min=round(2880*ef/f**2,4),faintest_bjd_tdb=round(2400000.5+TF,5),faintest_error_d=round(eT,5),light_half_range_mag=round(amp,3),velocity_range_km_s=round(np.ptp(v)),K_sodium_km_s=round(K),K_error_km_s=round(eK),chi2_constant=round(z),chi2_orbit_is_light_cycle=round(one[0]),chi2_orbit_is_twice=round(fr[0],1),K_halpha_km_s=round(h[1][1]),mass_function_suns=[round(fm(277),3),round(fm(292),3)],red_dwarf_suns=round(m2,2),least_companion_suns=[round(m1(277,m2),2),round(m1(292,m2),2)]),open('numbers.json','w'),indent=1)
