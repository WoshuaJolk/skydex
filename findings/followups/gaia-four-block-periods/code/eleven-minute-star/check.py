"""Recomputes every number on the page from the tables in this folder. Needs numpy only; about 15 seconds. Writes numbers.json."""
import csv,json,os,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); rng=np.random.default_rng(2026); N={}; T0=1800.; F0=130.77277
rows=lambda p:list(csv.DictReader(open(p))); num=lambda R,k:np.array([float(r[k]) for r in R]); P=print
G,Z=rows('gaia.csv'),rows('ztf.csv')
def star(n): R=[r for r in G if r['star']==n]; return [num(R,'bjd_tdb_minus_2457000')-T0,num(R,'flux_over_median')-1,num(R,'error'),num(R,'visit').astype(int)]
def ztf(b): R=[r for r in Z if r['band']==b]; m=num(R,'mag'); y=10**(-.4*(m-np.median(m)))-1; return [num(R,'bjd_tdb_minus_2457000')-T0,y,num(R,'error')/1.0857*(1+y),num(R,'night').astype(int)]
def sine(t,y,e,f): x=2*np.pi*((f*t)%1); A=np.column_stack([np.ones(len(t)),np.cos(x),np.sin(x)])/e[:,None]; c=np.linalg.lstsq(A,y/e,rcond=None)[0]; return c,np.linalg.inv(A.T@A),((y/e-A@c)**2).sum()
def shape(c,V): a,b=c[1:3]; A=np.hypot(a,b); J=np.array([a,b])/A; K=np.array([-b,a])/A**2/2/np.pi; return A,np.sqrt(J@V[1:3,1:3]@J),(np.arctan2(b,a)/2/np.pi)%1,np.sqrt(K@V[1:3,1:3]@K)
def grey(d,f):      # extra scatter so that chi-square per degree of freedom about the wave is 1
    t,y,e,n=d; lo,hi=0,.5
    for _ in range(40):
        x=(lo+hi)/2
        if sine(t,y,np.hypot(e,x),f)[2]>len(t)-3: lo=x
        else: hi=x
    return [t,y,np.hypot(e,hi if hi>1e-6 else 0),n]
def gain(d,f): t,y,e=d[:3]; w=e**-2; return (w*(y-(w@y)/w.sum())**2).sum()-sine(t,y,e,f)[2]
D={'Gaia G':grey(star('target'),F0),'ZTF g':grey(ztf('g'),F0),'ZTF r':grey(ztf('r'),F0)}
PH=np.arange(720)/720*2*np.pi; cp,sp=np.cos(PH),np.sin(PH)
def clock(D,f,c=0.):  # one clock for all: common phase of maximum light, own size per band; f per day, c = df/dt per day squared
    tot=0
    for t,y,e in (d[:3] for d in D.values()):
        w=e**-2; W=w.sum(); x=2*np.pi*((f*t)%1+.5*c*t*t); C,S=np.cos(x),np.sin(x); y=y-(w@y)/W; C=C-(w@C)/W; S=S-(w@S)/W; q=(w@(C*y))*cp+(w@(S*y))*sp; tot=tot+np.where(q>0,q*q/((w@(C*C))*cp**2+(w@(S*S))*sp**2+2*(w@(C*S))*cp*sp),0)
    return tot.max(),PH[tot.argmax()]/2/np.pi
def peak(fun,x,h):    # maximum and its 1-sigma error from the parabola through it
    for _ in range(3): u=np.linspace(-1,1,9); a=np.polyfit(u,[fun(x+h*q) for q in u],2); x+=h*np.clip(-a[1]/2/a[0],-1,1) if a[0]<0 else 0
    return x,h/np.sqrt(-a[0])
P('1. THE PERIOD'); own={}
for k,d in D.items():
    s=np.ptp(d[0]); fs=F0+np.arange(-.6,.6,.02)/s; f,ef=peak(lambda x:gain(d,x),fs[np.argmax([gain(d,x) for x in fs])],.06/s); P('  %-7s alone %.5f +- %.5f s, %d points on %d nights or visits'%(k,86400/f,86400/f**2*ef,len(d[0]),len(set(d[3])))); N[k+' alone, s']=[86400/f,86400/f**2*ef]
tot=lambda f:sum(gain(d,f) for d in D.values()); f,ef=peak(tot,F0,2.2e-5); per=86400/f; eper=per/f*ef; g,ph=clock(D,f)
P('  together %.5f +- %.5f s = %.7f min; chi-square better by %.1f than for a constant star'%(per,eper,per/60,tot(f))); N['period_s']=[per,eper]; N['chi2_gain']=tot(f)
P('  brightest at BJD(TDB) %.5f + %.10f n'%(2458800+ph/f,1/f)); N['brightest_bjd_tdb']=2458800+ph/f; N['period_days']=1/f
for lab,x in (('red ZTF search peak, 10.934 min',131.695466),('one day less',f-1),('one day more',f+1),('one sidereal day less',f-1.0027379),('one sidereal day more',f+1.0027379),('half the period',2*f),('twice the period',f/2),('28.35 min, next best of all (search.py)',50.78558)):
    v=max(tot(q) for q in x+np.arange(-1.2e-3,1.2e-3,2e-5)); P('     %-40s %.1f'%(lab,v)); N['chi2_gain, '+lab]=v
for k,d in D.items(): c,V,_=sine(*d[:3],f); A,sA,p,s=shape(c,V); own[k]=(A,p); P('  %-7s %.2f +- %.2f %% to either side of the average, brightest at phase %.3f +- %.3f'%(k,100*A,100*sA,p,s)); N[k+' half swing %, phase']=[100*A,100*sA,p,s]
P('2. THE CLOCK, 2014 TO 2025')
def drift(D):
    b=(-1,)
    for c in np.arange(-1.6e-7,1.61e-7,2e-8):
        for q in f+np.arange(-6e-5,6.1e-5,1e-5): v=clock(D,q,c)[0]; b=max(b,(v,q,c))
    hq,hc=1e-5,2e-8
    for _ in range(4):
        v,q,c=b
        for a in np.linspace(-hc,hc,5):
            for x in np.linspace(-hq,hq,5): b=max(b,(clock(D,q+x,c+a)[0],q+x,c+a))
        hq*=.4; hc*=.4
    return b
def draw(d): u,ix=np.unique(d[3],return_inverse=True); L=[np.flatnonzero(ix==i) for i in range(len(u))]; s=np.concatenate([L[i] for i in rng.integers(0,len(u),len(u))]); return [z[s] for z in d]
k=-1/f**2; c0=drift(D)[2]; B=np.array([drift({n:draw(d) for n,d in D.items()})[2] for _ in range(60)])*k; P('  dP/dt %.1e s/s; spread when whole nights are drawn at random %.1e; three times that: %.1e s/s = %.3f ms a year'%(c0*k,B.std(),3*B.std(),3*B.std()*3.15576e10)); N['dP/dt, 1 sigma, s/s']=[c0*k,B.std()]; N['3 sigma, ms a year']=3*B.std()*3.15576e10
Y=[]
for n,ed in (('Gaia G',(2014.5,2016,2017,2018,2018.8,2020)),('ZTF g',(2018,2020,2022,2024,2026)),('ZTF r',(2018,2018.7,2020,2023,2026))):
    d=D[n]; yr=2000+(d[0]+T0+5455)/365.25
    for a,b in zip(ed[:-1],ed[1:]):
        s=(yr>=a)&(yr<b); q=shape(*sine(*[z[s] for z in d[:3]],f)[:2]); w=(q[2]-ph+.5)%1-.5; Y.append([n,yr[s].mean(),w*per,q[3]*per]); P('     %-7s %.1f  %+5.0f +- %2.0f s'%tuple(Y[-1]))
P('  none of them off: chi-square %.1f for %d'%(sum((y[2]/y[3])**2 for y in Y),len(Y))); N['late by, s']=Y
P('3. WHICH STAR'); fx=dict(A=245.2,B=452.5,C=154.3,D=98.1); A0,p0=own['Gaia G']
for n,lab in (('A','1.83 arcsec, G 19.65'),('B','2.22 arcsec, G 18.98'),('C','2.81 arcsec, G 20.16'),('D','3.00 arcsec, G 20.48')):
    d=star(n); c,V,x=sine(*d[:3],f); s=max(1,x/(len(d[0])-3))**.5; u=np.array([np.cos(2*np.pi*p0),np.sin(2*np.pi*p0)]); a=u@c[1:3]; e=s*np.sqrt(u@V[1:3,1:3]@u); need=A0*1000.1/fx[n]; P('  neighbour %s in step with the wave %+.1f +- %.1f %% (%d visits); it would need %.1f %%: short by %.1f errors'%(lab,100*a,100*e,len(set(d[3])),100*need,(need-a)/e)); N['neighbour '+lab]=[100*a,100*e,100*need]
R=rows('positions.csv'); t=num(R,'bjd_tdb_minus_2457000')-T0; psi=np.radians(num(R,'scan_angle_deg')); S,C=np.sin(psi),np.cos(psi); yr=(t+T0-936)/365.25; y,e=num(R,'along_scan_mas'),num(R,'error_mas'); base=np.column_stack([S,C,S*yr,C*yr,num(R,'parallax_factor')])
def lsq(A,y): c=np.linalg.lstsq(A/e[:,None],y/e,rcond=None)[0]; return c,np.linalg.inv((A/e[:,None]).T@(A/e[:,None])),(((y-A@c)/e)**2).sum()
co,si=np.cos(2*np.pi*((f*t)%1)),np.sin(2*np.pi*((f*t)%1)); c,Q,x1=lsq(np.column_stack([base,S*co,C*co,S*si,C*si]),y); c0_,Q0,x0=lsq(base,y); a,b=np.cos(2*np.pi*p0),np.sin(2*np.pi*p0); R2=np.array([[a,0,b,0],[0,a,0,b]]); p=R2@c[5:]; V=R2@Q[5:,5:]@R2.T; off=p/A0; eo=V/A0**2; lim=np.percentile(np.hypot(*rng.multivariate_normal(off,eo,400000).T),99.7)
P('  place: %d visits; our fit gives parallax %.2f +- %.2f mas, as in the catalogue; swing in step with the light %.2f +- %.2f mas east, %.2f +- %.2f mas north'%(len(t),c0_[4],Q0[4,4]**.5,p[0],V[0,0]**.5,p[1],V[1,1]**.5)); P('  so the varying light is %.0f +- %.0f mas east and %.0f +- %.0f mas north of the star, within %.0f mas (99.7 %%)'%(off[0],eo[0,0]**.5,off[1],eo[1,1]**.5,lim)); N['varying light, offset mas']=[off[0],eo[0,0]**.5,off[1],eo[1,1]**.5]; N['limit 99.7 %, mas']=lim; N['chi2 drop for a swing, 4 numbers']=x0-x1
d=star('target'); L=[d[3]==u for u in np.unique(d[3])]; av=lambda z:np.array([np.average(z[l],weights=d[2][l]**-2) for l in L]); d=grey([av(d[0]),av(d[1]),np.array([(d[2][l]**-2).sum()**-.5 for l in L]),d[3]],f); l=abs(d[0][:,None]-t).min(1)<.01; d=[z[l] for z in d[:3]]
pa=psi[abs(d[0][:,None]-t).argmin(1)]; n1,n2=len(l[l]),len(t); wt=1/np.concatenate([d[2],e]); X=2*np.pi*((f*np.concatenate([d[0],t]))%1); obs=wt*np.concatenate([d[1],y])
def far(q,h,s):    # a hidden star q mas away in direction h makes the wave: one size and phase for light and position. Gaia fits the image of the star, so light x mas away along the scan counts by exp(-(x/s)^2/2) in both
    x=q*np.cos(np.concatenate([pa,psi])-h); r=np.exp(-(x/s)**2/2); r[n1:]*=x[n1:]; A=np.zeros((n1+n2,8)); A[:n1,0]=1; A[:,1]=np.cos(X)*r; A[:,2]=np.sin(X)*r; A[n1:,3:]=base; A*=wt[:,None]; return ((obs-A@np.linalg.lstsq(A,obs,rcond=None)[0])**2).sum()
H=[[q,min(far(q,h,s)-far(0,0,s) for h in np.radians(np.arange(0,360,5)) for s in (60,75,100,150))] for q in (35,50,75,100,125,150,200,300,500,1000)]
for q,v in H: P('     wave from a hidden star %4d mas away: chi-square worse by at least %.0f'%(q,v))
N['hidden star: mas away, chi2 worse by']=H
P('4. WHAT KIND OF STAR'); par,epar=.13199,.11069; dmin=1/(par+.04+3*epar); P('  parallax %.2f +- %.2f mas: beyond %.2f kpc (3 errors; zero point -0.04 mas)'%(par,epar,dmin)); N['nearest distance, kpc']=dmin
q=rows('dust_stars.csv'); d=1/(num(q,'parallax_mas')+.04); ag=num(q,'A_G'); s=d>2; P('  %d stars within 5 arcmin and beyond 2 kpc (parallax over 5 errors): dust A_G at least %.2f, median %.2f'%(s.sum(),ag[s].min(),np.median(ag[s]))); N['dust beyond 2 kpc: stars, lowest, median A_G']=[int(s.sum()),ag[s].min(),np.median(ag[s])]
M=rows('models.csv'); K=np.array([[float(r[x]) for x in('teff_K','metals','ebv','log_g')] for r in M]); dense=K[:,3]>4; b={r['band']:(float(r['magnitude']),float(r['error'])) for r in rows('bands.csv')}; mg=lambda n:np.array([float(r[n]) if r[n] else np.nan for r in M]); agm=mg('gaia_G')
AG=np.array([agm[i]-agm[np.flatnonzero((K[:,0]==K[i,0])&(K[:,1]==K[i,1])&(K[:,3]==K[i,3])&(K[:,2]==0))[0]] for i in range(len(K))])
for lab,u in (('u scaled to field stars',b['vphas_u']),('u with the header zero point',b['vphas_u_header'])):
    o=[('vphas_u',u)]+[(x,b[x]) for x in('ps1_g','ps1_r','ps1_i','ps1_z')]; w=np.array([v[1]**-2 for _,v in o]); df=np.array([v[0]-mg(n) for n,v in o]).T; z=(df@w)/w.sum(); ch=((df-z[:,None])**2)@w; P('  '+lab+': chi-square for 3 degrees of freedom'); W={}
    for T in (10000,12000,14000,17000,20000,25000,30000,40000,60000):
        i=np.flatnonzero((K[:,0]==T)&dense); j=i[ch[i].argmin()]; r=10**(-.2*z[j])*3.0857e19/6.957e8; W[T]=[ch[j],K[j,2],r*dmin]; P('     %6d K  %5.1f with E(B-V) %.2f; radius at %.2f kpc %.2f Suns'%(T,ch[j],K[j,2],dmin,r*dmin))
    lo3={}
    for T in (10000,11000,12000): i=np.flatnonzero((K[:,0]==T)&~dense); lo3[T]=ch[i].min(); P('     %6d K, swollen star (log g 3): %.1f'%(T,lo3[T]))
    cool=K[:,0]<9500; j=np.flatnonzero(cool)[ch[cool].argmin()]; hi=cool&(AG>=ag[s].min()); P('     below 9,500 K: best %.1f at %d K, metals %.1f, E(B-V) %.2f; with A_G of %.2f or more %.0f'%(ch[j],K[j,0],K[j,1],K[j,2],ag[s].min(),ch[hi].min())); ok=cool&(ch<14.2); P('     most dust a cool star may have (chi-square below 14.2, 0.27 %% level): A_G %.2f'%AG[ok].max()); P('     K band predicted by that cool star %.2f, measured %.2f +- %.2f'%(mg('ukidss_K')[j]+z[j],*b['ukidss_K'])); jh=np.flatnonzero(K[:,0]==25000); jh=jh[ch[jh].argmin()]; P('     and by 25,000 K %.2f'%(mg('ukidss_K')[jh]+z[jh])); N[lab]=dict(hot=W,hot_log_g_3=lo3,cool_best=[ch[j],*K[j,:3]],cool_with_field_dust=ch[hi].min(),cool_most_dust_A_G=AG[ok].max(),K_cool=mg('ukidss_K')[j]+z[j],K_hot=mg('ukidss_K')[jh]+z[jh])
q=rows('known_subdwarfs.csv'); P('  %d known pulsating hot subdwarfs: spectra %.0f to %.0f K, Gaia DR4 automatic %.0f to %.0f K'%(len(q),num(q,'teff_spectrum_K').min(),num(q,'teff_spectrum_K').max(),num(q,'teff_gaia_dr4_automatic_K').min(),num(q,'teff_gaia_dr4_automatic_K').max())); N['known subdwarfs K']=[len(q),num(q,'teff_spectrum_K').min(),num(q,'teff_spectrum_K').max(),num(q,'teff_gaia_dr4_automatic_K').min(),num(q,'teff_gaia_dr4_automatic_K').max()]
q=rows('colours_field.csv'); ug,gr,tg=num(q,'u_minus_g'),num(q,'g_minus_r'),num(q,'target')==1; P('  colours: u-g %.2f, g-r %.2f; the next bluest of %d stars %.2f and %.2f'%(ug[tg][0],gr[tg][0],len(q),ug[~tg].min(),gr[~tg].min())); N['u-g, g-r, stars, next bluest']=[ug[tg][0],gr[tg][0],len(q),ug[~tg].min(),gr[~tg].min()]
q=rows('ps1.csv'); n=m=0; bb=np.array([r['band'] for r in q]); t=num(q,'bjd_tdb_minus_2457000')-T0; y=num(q,'flux_over_median'); e=np.hypot(num(q,'error'),.025)
for x in set(bb): i=bb==x; w=e[i]**-2; h=np.cos(2*np.pi*((f*t[i])%1-ph)); h=h-(w@h)/w.sum(); v=y[i]-(w@y[i])/w.sum(); n+=w@(h*v); m+=w@(h*h)
P('5. PAN-STARRS 2009 TO 2013: %d points, in step with the wave %.1f +- %.1f %%'%(len(q),100*n/m,100*m**-.5)); N['Pan-STARRS %']=[100*n/m,100*m**-.5]
json.dump(N,open('numbers.json','w'),indent=1,default=float)
