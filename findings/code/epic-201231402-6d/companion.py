"""companion.py [seed] : EPIC 201231402 has an unseen companion (Gaia DR4). Which of the two has the planet? Own calculation, without TRICERATOPS.
For many companions (mass ratio) and orbits (impact parameter): the whole folded dip is compared with a planet of the brighter and of the fainter star, for planets of 0.7 to 16 Earth radii weighted by how common they are at periods of 5 to 10 days (Kepler, Kunimoto & Matthews 2020, rounded) and by the chance that the orbit is seen edge-on."""
import sys,csv,numpy as np
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); P=6.20916; RE=1/109.076
L=list(csv.DictReader(open('odds_light.csv'))); x,y,e=(np.array([float(r[k] or 'nan') for r in L]) for k in ('hours','flux_change_ppm','error_ppm')); g=np.isfinite(y)&np.isfinite(e)&(abs(x)<7); x,y,e=x[g]/24,y[g],e[g]; o=abs(x)>2.5/24; s=max(np.median(e),y[o].std()); y=y-np.median(y[o]); KEPT=.92
lr=np.linspace(np.log(.7),np.log(16),40); edges=np.log([.5,1,1.41,2,2.83,4,5.66,8,11.3,16.1]); occ=np.array([5,5,4,4.5,2.3,.45,.25,.3,.35])                 # planets per 100 stars, P = 5 to 10 days, per step of sqrt(2) in size
pr=occ[np.clip(np.searchsorted(edges,lr,side='right')-1,0,8)]; pr=pr/pr.sum()
def dip(k,b,ar,dil,u1=.42,u2=.2):
    t=(x[:,None]+(np.arange(5)-2)/5*.0204335); z=np.sqrt((ar*np.sin(2*np.pi*t/P))**2+(b*np.cos(2*np.pi*t/P))**2); mu=np.sqrt(np.clip(1-np.minimum(z,.9999)**2,0,1)); I=(1-u1*(1-mu)-u2*(1-mu)**2)/(1-u1/3-u2/6)
    a=np.where(z<=1-k,k*k,0.); m=(z>1-k)&(z<1+k); d=z[m]; U=np.clip((d*d+k*k-1)/(2*d*k),-1,1); W=np.clip((d*d+1-k*k)/(2*d),-1,1); a[m]=(k*k*np.arccos(U)+np.arccos(W)-.5*np.sqrt(np.clip((1+k-d)*(d+k-1)*(d-k+1)*(d+k+1),0,None)))/np.pi; return -1e6*KEPT*dil*(a*I).mean(1)
def evid(M,R,dil):
    ar=4.2083*(P*P*M/R**3)**(1/3); b=rng.random(); ev=0
    for w,l in zip(pr,lr):
        k=np.exp(l)*RE/R
        if k>=.5 or b>=1: continue
        r=(y-dip(k,b,ar,dil))/s; ev+=w*np.exp(-.5*(r@r)+off)
    return ev/ar                                              # 1/ar: chance to see the orbit edge-on (b below 1)
off=.5*(((y-dip(.0215,.3,11.,1.))/s)**2).sum(); A=[];B=[];Q=[];W=[]
for n in range(1500):
    q=rng.uniform(.1,1); M2=.99*q; R2=M2**.9 if M2>.35 else max(.1,M2*1.02); l=(M2**4.6 if M2>.45 else .23*M2**2.4)/1.60; l=l*(1 if M2>.6 else .8); f1=1/(1+l)      # brightness of the companion relative to the star in Kepler's light
    R1=1.34*np.sqrt(f1)*rng.normal(1,.097); A.append(evid(.99,R1,f1)); B.append(evid(M2,R2*rng.normal(1,.05),1-f1)); Q.append(q); W.append(abs(q/(1+q)-l/(1+l)))
A,B,Q,W=map(np.array,(A,B,Q,W)); frac=lambda w:(w*B).sum()/(w*(A+B)).sum()
print('noise per point %.0f ppm, %d points | planet of the fainter star: %.3f (all mass ratios alike), %.3f (weighted by how well Gaia sees the wobble)'%(s,len(x),frac(np.ones(len(Q))),frac(W)),'| by mass ratio',' '.join('%.1f-%.1f: %.3f'%(a,a+.15,frac(((Q>=a)&(Q<a+.15))*1.)) for a in (.1,.25,.4,.55,.7,.85)))
