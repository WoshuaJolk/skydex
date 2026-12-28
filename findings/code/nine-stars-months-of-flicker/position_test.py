"""Where does the added light come from? Needs the Gaia DR4 EPOCH_ASTROMETRY tables of the stars (Gaia DataLink, one csv file per star).
Usage: python position_test.py FOLDER     (files named <Gaia number>_EPOCH_ASTROMETRY.csv)
Model for the along-scan positions: five-parameter motion + w (x sin psi + z cos psi), w = added light / total light of that visit.
x, z = offset of the added light from the star, east and north. Spread: the same after shifting the brightness series to other visits, 150 times."""
import csv,sys,numpy as np,pandas as pd; csv.field_size_limit(10**9); rng=np.random.default_rng(5)
G=pd.read_csv('gaia_visits.csv'); S=pd.read_csv('stars.csv').set_index('star').gaia_dr4; MID=dict(A=58710,B=58760,C=58700,D=58710,E=58430,F=58460,G=58730,H=57500,I=57375)
arr=lambda s:[x.strip() for x in s.strip('"[]{}() ').split(',')]; F=lambda s:np.array([float(x) if x.lower() not in('','null','nan') else np.nan for x in arr(s)])
for l,c in MID.items():
    g=G[G.star==l]; m=g[(g.mjd<c-300)|(g.mjd>c+400)].G.median(); T,P,Y,E,K,W,PF=[],[],[],[],[],[],[]
    for k,r in enumerate(csv.DictReader(open(f'{sys.argv[1]}/{S[l]}_EPOCH_ASTROMETRY.csv'))):
        t=F(r['obs_time_tcb'])/86400e9; p=np.radians(F(r['scan_pos_angle'])); y=F(r['centroid_pos_al']); e=F(r['centroid_pos_error_al']); u=np.array(['true' in x.lower() for x in arr(r['used_by_agis_al'])]); n=min(map(len,(t,p,y,e,u))); o=u[:n]&np.isfinite(t[:n]+p[:n]+y[:n]+e[:n])
        if not o.any(): continue
        d=np.median(t[:n][o]); j=np.argmin(abs(g.mjd.values-55197-d)); w=0.
        if abs(g.mjd.values[j]-55197-d)<.01:
            f=10**(.4*(m-g.G.values[j]))-1
            if abs(g.mjd.values[j]-c)<250: w=f/(1+f)
        elif abs(d+55197-c)<250: continue        # no brightness for this visit: left out
        n0=o.sum(); T+=list(t[:n][o]);P+=list(p[:n][o]);Y+=list(y[:n][o]);E+=list(e[:n][o]);K+=[k]*n0;W+=[w]*n0;PF+=[float(r['parallax_factor_al'])]*n0
    T,P,Y,E,K,W,PF=map(np.array,(T,P,Y,E,K,W,PF)); yr=(T-7.5*365.25)/365.25; M=np.c_[np.sin(P),np.cos(P),yr*np.sin(P),yr*np.cos(P),PF]; E=np.hypot(E,.05)
    def fit(w):
        A=np.c_[M,w*np.sin(P),w*np.cos(P)]; o=np.ones(len(Y),bool)
        for _ in range(8): q=np.linalg.lstsq(A[o]/E[o][:,None],Y[o]/E[o],rcond=None)[0]; r=(Y-A@q)/E; o=abs(r)<4*1.4826*np.median(abs(r-np.median(r)))
        return q
    b=fit(W); u=np.unique(K); wt=np.array([W[K==k][0] for k in u]); z=[]
    for _ in range(150): s=dict(zip(u,np.roll(wt,rng.integers(5,len(u)-5)))); z.append(fit(np.array([s[k] for k in K]))[5:])
    s=(np.percentile(z,84,0)-np.percentile(z,16,0))/2; print(l,len(u),(wt>.01).sum(),'offset',b[5:].round(2),'spread',s.round(2),'mas',flush=True)
