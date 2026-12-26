"""Could the star of the 1980 occultation (3.6 magnitudes fainter, at least 8.9 mas away) circle 71 Tau inside the 17-year orbit? How large a second wobble do Gaia's positions allow?
Also: what is left of the positions after the best orbit, for each of Gaia's two telescopes. Usage: python inner_pair.py (numpy, scipy, emcee; about a minute; needs fit_orbit.py beside it)"""
import sys; sys.argv=sys.argv[:1]
import numpy as np, fit_orbit as F
# telescope of each of the 76 visits in gaia_positions.csv, 0 = preceding, 1 = following (bits 15-16 of transit_id in the Gaia DR4 epoch astrometry)
TEL=np.array([int(k) for k in '0101011010101010101010010101010101010100010101010001010101001001100100110101'])
x=F.search(12,21,True,(1.8,2.4),2)[0].x; P,e,ph,MB=np.exp(x[0]),x[1],x[2],np.exp(x[7]); z=F.solve(x,True)[1][0]; a=((x[6]+MB)*P*P)**(1/3); q=MB/(x[6]+MB); s,c,t,y=F.S,F.C,F.tG,F.wG
Ex,No,_=F.orbit(F.T,P,e,ph*P,x[3],x[4],x[5]); d=a*(Ex[0,:F.n1]*s+No[0,:F.n1]*c); bell=np.exp(-(d*21.5)**2/(4*F.BEAM**2)); r=y-np.column_stack([s,c,s*t,c*t,F.pf-q*d+x[8]*d*bell])@z[:5]
print('best orbit: period %.2f years; scatter of the positions about it %.2f mas (rms)'%(P,r.std())); sep=d*z[4]
for v in(0,1): k=(TEL==v)&(abs(sep)>90)&(abs(sep)<120); m=np.sign(sep[k])*r[k]; print('  telescope %d, B 90-120 mas away along the scan: %d visits lie %+.2f +- %.2f mas towards B'%(v,k.sum(),m.mean(),m.std(ddof=1)/k.sum()**.5))
def ellipse(M,e):
    E=M+e*np.sin(M)
    for _ in range(25): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E)
X,Y=ellipse(2*np.pi*(t/P-ph),e); D0=np.column_stack([s,c,s*t,c*t,F.pf,c*X,s*X,c*Y,s*Y,d*bell*(TEL==0),d*bell*(TEL==1)]); w=1/np.hypot(F.sG,.4)[:,None]   # outer orbit free in size and shape, pull by the light of B free for each telescope
def size(y,Pi,ei=0.,p0=0.):   # largest half-axis of the second wobble, whatever its tilt
    X,Y=ellipse((2*np.pi*(t*365.25/Pi+p0))%(2*np.pi),ei); A,B,G,H=np.linalg.lstsq(np.column_stack([D0,c*X,s*X,c*Y,s*Y])*w,y*w[:,0],rcond=None)[0][-4:]; k=(A*A+B*B+G*G+H*H)/2; return np.sqrt(k+np.sqrt(max(0,k*k-(A*H-B*G)**2)))
Ps=np.exp(np.linspace(np.log(30),np.log(300),900)); o=np.array([size(y,p) for p in Ps]); print('second wobble, round orbit of 30 to 300 days: at most %.2f mas; of 52 to 190 days: at most %.2f'%(o.max(),o[(Ps>52)&(Ps<190)].max()))
print('the same for eccentricity 0.3 and 0.5, 30 to 200 days: at most %.2f mas'%max(size(y,p,k,f) for p in Ps[Ps<200][::3] for k in(.3,.5) for f in np.arange(0,1,.125)))
for A in(1.8,2.4): print('a normal star of 1.05 Suns (3.6 magnitudes fainter) 8.9 mas from A of %.1f Suns: wobble %.1f mas, period %.0f days'%(A,(1.05/(A+1.05)-.035)*8.9,365.25*((8.9/21.5)**3/(A+1.05))**.5))
g=np.random.default_rng(0); h=[]
for _ in range(40): p,ci,O,u=g.uniform(58,190),g.uniform(-1,1),*g.uniform(0,2*np.pi,2); X,Y=np.cos(2*np.pi*t*365.25/p+u),np.sin(2*np.pi*t*365.25/p+u); h.append(size(y+2.3*((X*np.sin(O)+Y*np.cos(O)*ci)*s+(X*np.cos(O)-Y*np.sin(O)*ci)*c),p))
print('control: 40 planted wobbles of 2.3 mas come back as %.1f to %.1f mas'%(min(h),max(h)))
