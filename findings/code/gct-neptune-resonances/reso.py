"""resonance test: best orbit + 24 clones, 10 Myr, Sun + 4 giant planets (WHFast, dt 0.4 yr), output every 1000 yr.
Angles for every p:q within 0.6 au (order <= 10): p*l - q*lN - (p-q-2m)*w - 2m*O, m = 0 .. (p-q)/2, and l - lN for 1:1.
A clone is resonant when one angle keeps a gap >= 25 deg in at least half of the ten 1-Myr windows (Gladman et al. 2008: more than 50% of 10 Myr).
reso.py IN.json OUT.jsonl NPROC [Myr] [dt]"""
import sys,json,os,numpy as np,rebound; A=sys.argv; D=json.load(open(A[1])); TM=float(A[4] if len(A)>4 else 10)*1e6; DT=float(A[5] if len(A)>5 else .4); NT=int(TM/1000)+1; NW=max(int(TM/1e6),1)
def gap(P):
    h=np.histogram(P,72,(0,360))[0]==0; c=g=0
    for b in np.r_[h,h]: c=c+1 if b else 0; g=max(g,c)
    return min(g,72)*5
def one(n):
    d=D[n]; s=rebound.Simulation(); s.G=4*np.pi**2*(0.01720209895*365.25/(2*np.pi))**2; s.integrator='whfast'; s.dt=DT
    for m,r,v in d['P']: s.add(m=m,x=r[0],y=r[1],z=r[2],vx=v[0],vy=v[1],vz=v[2])
    s.N_active=5
    for r,v in d['T']: s.add(m=0,x=r[0],y=r[1],z=r[2],vx=v[0],vy=v[1],vz=v[2])
    s.move_to_com(); k=len(d['T']); E0=s.energy(); Z=np.full((NT,k,6),np.nan); N=np.zeros((NT,2))
    for i,t in enumerate(np.linspace(0,TM,NT)):
        s.integrate(t,exact_finish_time=0); com=s.com(0,5); o=s.particles[4].orbit(primary=s.com(0,4)); N[i]=o.a,o.l
        for j in range(k): o=s.particles[5+j].orbit(primary=com); Z[i,j]=o.a,o.e,o.inc,o.l,o.pomega,o.Omega
    aN=N[:,0].mean(); am=np.nanmedian(Z[:,:,0],0); W=(NT-1)//NW; R={}
    for p in range(1,31):
        for q in range(1,p+1):
            if np.gcd(p,q)>1 or p-q>10 or (p-q==0 and p>1): continue
            ar=aN*(p/q)**(2/3); J=[j for j in range(k) if abs(am[j]-ar)<=.6]
            if not J: continue
            for j in J:
                b=None
                for m in range((p-q)//2+1):
                    P=np.degrees(p*Z[:,j,3]-q*N[:,1]-(p-q-2*m)*Z[:,j,4]-2*m*Z[:,j,5])%360; g=[gap(P[a:a+W]) for a in range(0,W*NW,W)]; f=sum(x>=25 for x in g)/NW; w=gap(P); u=P[:W]; c=(f,w,m)
                    if b is None or c>b[0]: b=(c,round(float(np.degrees(np.angle(np.exp(1j*np.radians(P)).mean()))%360)),int(np.median(g)))
                if b[0][0]>0: R.setdefault(f'{p}:{q}',{})[j]=dict(f=round(b[0][0],2),gap=b[0][1],m=b[0][2],centre=b[1],gwin=b[2])
    F=lambda x:round(float(x),3); a=Z[:,:,0]
    return n,dict(dE=float(abs(s.energy()/E0-1)),k=k,am=[F(x) for x in am],amin=F(np.nanmin(a)),amax=F(np.nanmax(a)),qmin=F(np.nanmin(a*(1-Z[:,:,1]))),da=[F(np.nanmax(a[:,j])-np.nanmin(a[:,j])) for j in range(k)],e0=F(Z[0,0,1]),i0=F(np.degrees(Z[0,0,2])),R=R)
if __name__=='__main__':
    from multiprocessing import get_context; done={json.loads(l)[0] for l in open(A[2])} if os.path.exists(A[2]) else set(); L=[n for n in D if n not in done and 'T' in D[n]]
    with get_context('fork').Pool(int(A[3])) as p, open(A[2],'a') as f:
        for r in p.imap_unordered(one,L): f.write(json.dumps(r)+'\n'); f.flush()
