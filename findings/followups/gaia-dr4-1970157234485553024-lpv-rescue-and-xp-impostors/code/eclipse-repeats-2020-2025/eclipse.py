"""Prints every measured number of the page from the tables in this folder and writes results.json.
usage: uv run --with numpy,pandas,scipy python eclipse.py      (about a minute)
Magnitudes: positive depth = fainter. Dates: MJD, corrected to the Sun or the solar system's centre by each survey."""
import json,numpy as np,pandas as pd
from scipy.optimize import least_squares
C=json.load(open('config.json')); R={}; rng=np.random.default_rng(1); mm=lambda x:round(1000*float(x),1)

# --- 1. dates from Gaia's orbit: the giant is nearest to us when true anomaly + omega = 270 degrees
o=pd.read_csv('orbit.csv').iloc[0]
def conj(P,e,Tp,w,u):
    nu=np.radians(u-w); E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2)); return Tp+P*(E-e*np.sin(E))/(2*np.pi)
def dates(u,a=56900,b=61450):
    t=conj(o.period,o.eccentricity,57936.375+o.t_periastron,o.arg_periastron,u); k=np.arange(np.ceil((a-t)/o.period),np.floor((b-t)/o.period)+1); return t+k*o.period
near,far=dates(270.),dates(90.); R['orbit_dates_giant_nearest']=near.round(1).tolist(); R['orbit_dates_partner_nearest']=far.round(1).tolist()
f=1.0361e-7*o.semi_amplitude_primary**3*o.period*(1-o.eccentricity**2)**1.5; si=np.sin(np.radians(o.inclination))
def m2(M1):
    m=3.
    for _ in range(300): m=(f/si**3*(M1+m)**2)**(1/3)
    return m
R['mass_function']=[round(f,2),round(3*f*o.semi_amplitude_primary_error/o.semi_amplitude_primary,2)]; R['partner_mass_for_giant_of_1_1.5_2_suns']=[round(m2(x),2) for x in (1,1.5,2)]

# --- 2. nightly brightness: each camera/field minus its own median, median of the night; no comparison stars, no clipping
L=pd.read_csv('lightcurve.csv')
def nights(d):
    d=d[d.groupby('group').mag.transform('size')>=20]; d=d.assign(r=d.mag-d.groupby('group').mag.transform('median'),n=np.floor(d.mjd+.1)); g=d.groupby('n'); return g.mjd.mean().values,g.r.median().values
S={k:nights(d) for k,d in L.groupby('series')}
h,a,b=C['half_window'],*C['side_nights']
def depth(t,m,c,mn=5):
    """median of the nights within h days of the date, minus the line through the medians of the nights a..b days before and after"""
    d=t-c; i=abs(d)<=h; l=(d<-a)&(d>-b); r=(d>a)&(d<b)
    if min(i.sum(),l.sum(),r.sum())<mn: return np.nan
    return np.median(m[i]-np.interp(d[i],[np.median(d[l]),np.median(d[r])],[np.median(m[l]),np.median(m[r])]))
R['depth_on_orbit_dates_mmag']={}; R['other_dates']={}; R['deepest_separate_dates']={}; R['partner_nearest_too_few_nights_for_depth']={}
for k,(t,m) in S.items():
    R['depth_on_orbit_dates_mmag'][k]={lab:{str(round(c)):[mm(depth(t,m,c)),int((abs(t-c)<=h).sum())] for c in X if np.isfinite(depth(t,m,c))} for lab,X in (('giant nearest',near),('partner nearest',far))}
    for c in far:                                               # dates that depth() cannot measure: nights within 15 d minus the star's median, and minus a line through all nights 20..90 d away
        i=abs(t-c)<=15; s=(abs(t-c)>20)&(abs(t-c)<90)
        if i.sum()>=5 and not np.isfinite(depth(t,m,c)): R['partner_nearest_too_few_nights_for_depth'][f'{k} {c:.0f}']=dict(nights=int(i.sum()),minus_median=mm(np.median(m[i])),minus_line=mm(np.median(m[i]-np.polyval(np.polyfit(t[s]-c,m[s],1),t[i]-c))) if s.sum()>9 else None)
    G=np.arange(t.min()+15,t.max()-15,1.); v=np.array([depth(t,m,x) for x in G]); w=np.isfinite(v)&np.array([min(abs(x-near))>h+b for x in G])
    if w.sum()>200: R['other_dates'][k]=dict(n=int(w.sum()),sd=mm(v[w].std()),p99=mm(np.percentile(v[w],99)),largest=mm(v[w].max()))
    v[~np.isfinite(v)]=-9; q=[]
    for _ in range(5):
        j=np.argmax(v)
        if v[j]<0: break
        q.append([int(round(G[j])),mm(v[j])]); v[abs(G-G[j])<h+b]=-9
    R['deepest_separate_dates'][k]=q

# --- 3. comparison stars on the same dates
Z=pd.read_csv('comparison.csv').set_index('night'); w=[c for c in near if np.isfinite(depth(*S[C['comparison_series']],c))]; q={}
for s in Z.columns:
    z=Z[s].dropna(); q[s]=[mm(depth(z.index.values+.3,z.values,c)) for c in w]
R['comparison_dates']=np.round(w,1).tolist(); R['comparison_stars_mmag']=q; R['comparison_largest_change_mmag']=float(np.nanmax(np.abs(np.array([v for k,v in q.items() if not k.startswith('neighbour')])))); 

# --- 4. eclipse shape: trapezoid + straight line; one length for all, own middle for each eclipse, own depth for each eclipse and series
span=C['fit_span']; Ts=np.arange(*C['half_length_grid']); taus=C['edge_grid']; dc=np.arange(-C['middle_range'],C['middle_range']+.1,.5)
W=[]
for ec,c0 in enumerate(C['eclipses']):
    for k,(t,m) in S.items():
        i=abs(t-c0)<span; d=t[i]-c0
        if (abs(d)<h).sum()<3 or (d<-a).sum()<5 or (d>h/2).sum()<5: continue
        Q=np.zeros((len(Ts),len(taus),len(dc),i.sum(),3)); D=np.zeros(Q.shape[:-1]); X=[]
        for x,T in enumerate(Ts):
            for y,tau in enumerate(taus):
                for z,c in enumerate(dc):
                    A=np.c_[np.ones(len(d)),d/span,np.clip((T-abs(d-c))/tau+.5,0,1)]; q_,r_=np.linalg.qr(A); Q[x,y,z]=q_; D[x,y,z]=np.linalg.pinv(A)[2]
        W.append(dict(ec=ec,k=k,d=d,m=m[i],Q=Q,D=D,s=C['night_error'][k]))
def fit(Y):
    """Y: one matrix nights x tries per window; returns for each try half length, edge, middles, depths"""
    n=Y[0].shape[1]; chi=np.zeros((len(C['eclipses']),len(Ts),len(taus),len(dc),n))
    for w_,y in zip(W,Y): chi[w_['ec']]+=((y**2).sum(0)-(np.einsum('xyznk,nb->xyzkb',w_['Q'],y,optimize=True)**2).sum(3))/w_['s']**2
    best=chi.min(3).sum(0).reshape(-1,n).argmin(0); ix,iy=np.unravel_index(best,(len(Ts),len(taus))); J=np.arange(n); iz=np.array([chi[e,ix,iy,:,J].argmin(1) for e in range(len(chi))])
    mid=np.array([C['eclipses'][e]+dc[iz[e]] for e in range(len(chi))]); dep=np.array([np.einsum('bn,nb->b',w_['D'][ix,iy,iz[w_['ec']]],y) for w_,y in zip(W,Y)]); return Ts[ix],np.array(taus)[iy],mid,dep
T0,tau0,mid0,dep0=fit([w_['m'][:,None] for w_ in W]); NB=C['tries']; Y=[]
for w_,D_ in zip(W,dep0):                                       # errors: shuffle the leftovers in blocks of 6 nights
    c=mid0[w_['ec'],0]-C['eclipses'][w_['ec']]; A=np.c_[np.ones(len(w_['d'])),w_['d']/span,np.clip((T0[0]-abs(w_['d']-c))/tau0[0]+.5,0,1)]; p=np.linalg.pinv(A)@w_['m']; r=w_['m']-A@p; n=len(r)
    s=rng.integers(0,n,(int(np.ceil(n/6)),NB)); ix=((s[:,None,:]+np.arange(6)[None,:,None])%n).reshape(-1,NB)[:n]; Y.append((A@p)[:,None]+r[ix])
Tb,taub,midb,depb=fit(Y); R['fit_full_width_at_half_depth_d']=[round(2*float(T0[0]),1),round(2*float(Tb.std()),1)]; R['fit_middles_mjd']=[[float(x),round(float(s),1)] for x,s in zip(mid0[:,0],midb.std(1))]
R['fit_depths_mmag']=[[w_['k'],C['eclipses'][w_['ec']],mm(x),mm(s)] for w_,x,s in zip(W,dep0[:,0],depb.std(1))]
nn=np.array(C['cycle_numbers']); A=np.c_[np.ones(len(nn)),nn]; wt=1/np.maximum(midb.std(1),.3); q=np.linalg.lstsq(A*wt[:,None],mid0*wt[:,None],rcond=None)[0][:,0]; qb=np.linalg.lstsq(A*wt[:,None],midb*wt[:,None],rcond=None)[0]
R['period_from_eclipses_d']=[round(q[1],2),round(float(qb[1].std()),2)]; day=lambda x:str(np.datetime64('1858-11-17')+np.timedelta64(int(np.floor(x)),'D'))
R['predicted_middles']=[[round(q[0]+k*q[1],1),round(float((qb[0]+k*qb[1]).std()),1),day(q[0]+k*q[1]),'half depth',day(q[0]+k*q[1]-T0[0]),day(q[0]+k*q[1]+T0[0])] for k in C['next_cycles']]
R['nights_inside_other_eclipses_mmag']={f'{k} {q[0]+n*q[1]:.0f}':[[int(x),mm(y)] for x,y in zip(*S[k]) if abs(x-q[0]-n*q[1])<T0[0]-1][:20] for k in S for n in range(-4,4) if n not in C['cycle_numbers'] and (abs(S[k][0]-q[0]-n*q[1])<T0[0]-1).any()}
R['offset_from_gaia_orbit_date_d']=[round(float(x-near[np.argmin(abs(near-x))]),1) for x in mid0[:,0]]

# --- 5. Gaia's own visits inside and outside the eclipses
g=pd.read_csv('gaia.csv'); n=np.round((g.mjd-q[0])/q[1]); d=g.mjd-q[0]-n*q[1]; i=abs(d)<T0[0]-1; out=abs(d)>T0[0]+3; K=['g','bp','rp']; R['gaia_visits_inside_vs_all_others']=[[round(t,1),*[None if pd.isna(x) else mm(x) for x in r_-g.loc[out,K].median().values]] for t,r_ in zip(g.mjd[i],g.loc[i,K].values)]
R['gaia_each_eclipse_vs_visits_up_to_120_d_away']=[[round(float(q[0]+k*q[1])),int((i&(n==k)).sum()),int((out&(n==k)&(abs(d)<120)).sum()),*[None if pd.isna(x) else mm(x) for x in (g.loc[i&(n==k),K].median()-g.loc[out&(n==k)&(abs(d)<120),K].median())]] for k in sorted(set(n[i]))]
R['gaia_normal_g_bp_rp']=g.loc[out,['g','bp','rp']].median().round(3).tolist(); R['gaia_visits_outside']=dict(n=int(out.sum()),sd_mmag=[mm(x) for x in g.loc[out,['g','bp','rp']].std()],largest_fade_g_mmag=mm((g.g[out]-g.g[out].median()).max()))

# --- 6. velocities: rising through the date means that the giant is being pulled away from us, so the partner lies beyond it
v=pd.read_csv('velocities.csv'); d=(v.mjd-q[0]+q[1]/2)%q[1]-q[1]/2; j=np.argsort(d.values); R['velocities_day_from_middle']=[[round(float(d[x]),0),round(float(v.rv[x]),1)] for x in j if abs(d[x])<110]
def model(p,t):
    P,Tp,e,w_,K,gam=p; M=2*np.pi*(t-Tp)/P; E=M+e*np.sin(M)
    for _ in range(60): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return gam+K*(np.cos(nu+np.radians(w_))+e*np.cos(np.radians(w_)))
ok=v.outlier==0; tt,y,er=v.mjd[ok].values,v.rv[ok].values,np.hypot(v.err[ok].values,.3); fitv=lambda y_,p0:least_squares(lambda p:(model(p,tt)-y_)/er,p0,x_scale=[5,10,.05,5,1,1]).x
p=fitv(y,[o.period,57936.4+o.t_periastron,o.eccentricity,o.arg_periastron,o.semi_amplitude_primary,o.center_of_mass_velocity]); V=[fitv(model(p,tt)+rng.normal(0,er),p) for _ in range(200)]
def cd(p,x): c=conj(p[0],p[2],p[1],p[3],270.); return c+np.round((x-c)/p[0])*p[0]
R['velocities_only']=dict(period=[round(p[0],1),round(float(np.std([x[0] for x in V])),1)],rms_km_s=round(float((y-model(p,tt)).std()),2),giant_nearest=[[round(cd(p,x),1),round(float(np.std([cd(z,x) for z in V])),1)] for x in mid0[:,0]])
if 'pair' in C:                                                 # what a pair of F stars that gives 1.6% of the G light would give in other bands
    (G,BP,RP),gz=R['gaia_normal_g_bp_rp'],float(L[L.series=='ZTF g'].mag.median()); Gp=G-2.5*np.log10(C['pair']['share_G']); loss=lambda a,b:mm(-2.5*np.log10(1-10**(-.4*(a-b)))); k={}; k3={}
    for red in (.3,.52,.7):
        x=C['pair']['bp_rp']+red; gG=-(.2199-.6365*x-.1548*x**2+.0064*x**3); s=C['pair']['share_G']*10**(.4*((gz-G)-gG)); k[f'reddening {red}']=[round(100*s,1),mm(-2.5*np.log10(1-s))]
        gr=np.interp(x,*np.array(C['pair']['g_minus_rp']).T); k3[f'reddening {red}']=[loss(Gp,G),loss(Gp+x-gr,BP),loss(Gp-gr,RP)]
    R['two_F_stars_share_of_g_percent_and_mmag']=k; R['two_F_stars_loss_in_G_BP_RP_mmag']=k3
    x=g.loc[out,K]-g.loc[out,K].median(); u=x.dropna(); sl=[np.polyfit(u.g,u[b_],1)[0] for b_ in K]; seen=(g.loc[i,K]-g.loc[out,K].median()).median(); p3=k3['reddening 0.52']; w=1000*seen.g-p3[0]
    R['gaia_2015_loss_in_G_BP_RP_mmag']=[mm(z) for z in seen]; R['own_fades_of_the_giant']=dict(bp_and_rp_change_per_g=[round(float(z),2) for z in sl[1:]],fade_in_g_needed_beside_the_pair_mmag=round(float(w),1),pair_plus_that_fade_G_BP_RP=[round(float(a_+w*b_),1) for a_,b_ in zip(p3,sl)],other_visits_at_least_29_mmag_faint=[int((x.g>=.029).sum()),len(x)])
json.dump(R,open('results.json','w'),indent=1); [print(k,'\n   ',json.dumps(x)) for k,x in R.items()]
