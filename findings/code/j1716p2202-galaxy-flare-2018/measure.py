"""measure.py : recomputes the numbers quoted on the page from the tables beside it (numpy only) and writes numbers.json. Runs in about 15 seconds."""
import csv,json,os,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); N={}
T=lambda f:list(csv.DictReader(open(f))); col=lambda R,k:np.array([float(r[k]) if r[k]!='' else np.nan for r in R])
mad=lambda x:1.4826*np.median(abs(x-np.median(x))); Z=.163834; EBV=.0397*.86   # redshift: DESI DR1; dust: Schlegel, Finkbeiner & Davis 1998, rescaled by .86
A=dict(g=3.303/.86,r=2.285/.86,i=1.698/.86); A={b:v*EBV for b,v in A.items()}
def date(m): return str(np.datetime64('1858-11-17')+np.timedelta64(int(m),'D'))

# 1. Gaia: added light per visit, against the median of all visits before 2018-02 and after 2019-01
G=[r for r in T('gaia_epochs.csv') if r['clean']=='1']; t=col(G,'mjd_tcb'); m=col(G,'G'); f=10**(-.4*(m+25.7189-25.6273-23.9))   # AB microjansky (DR4 zero points)
q=(t<58150)|(t>58500); f0=np.median(f[q]); s=mad(f[q]); v=np.cumsum(np.r_[0,np.diff(t)>.6]); V=[]
for k in np.unique(v): x=v==k; V.append((t[x].mean(),x.sum(),np.median(m[x]),f[x].mean()-f0,s/x.sum()**.5))
V=np.array(V); qv=(V[:,0]<58150)|(V[:,0]>58500); w=(V[:,0]>58050)&(V[:,0]<58500)
N['gaia']=dict(passes=len(G),visits=len(V),first=date(t[0]),last=date(t[-1]),quiet_G=round(float(np.median(m[q])),2),quiet_uJy=round(f0,1),scatter_of_a_pass_uJy=round(s,1),brightest_visit_G=round(float(V[:,2].min()),2),brightest_visit=date(V[V[:,2].argmin(),0]),largest_change_in_a_quiet_visit_uJy=round(float(abs(V[qv&(V[:,1]>1),3]).max()),1),added_uJy={date(x[0]):[round(x[3],1),round(x[4],1)] for x in V[w]})
N['gaia']['brighter_by_mag']=round(N['gaia']['quiet_G']-N['gaia']['brightest_visit_G'],2)

# 2. ZTF: nights, decline, colour, black body, quiet years
R=T('ztf.csv'); B={}; Q={}
for b in 'gri':
    r=[x for x in R if x['band']==b]; h=col(r,'hmjd'); y=10**(-.4*(col(r,'mag')-23.9)); k=h>58500; y0=np.median(y[k]); sc=mad(y[k]); Q[b]=(y0,sc); n=np.unique(np.floor(h[h<58450])); B[b]=np.array([(h[np.floor(h)==u].mean(),y[np.floor(h)==u].mean()-y0,np.hypot(sc/(np.floor(h)==u).sum()**.5,.015*y0)) for u in n])
    yr=[float(np.median(y[(h>58484+365.25*j)&(h<58849+365.25*j)])) for j in range(7) if ((h>58484+365.25*j)&(h<58849+365.25*j)).sum()>4]
    N['ztf_'+b]=dict(measurements=len(r),quiet_mag=round(23.9-2.5*np.log10(y0),2),yearly_median_change_percent_2019_2025=[round(100*(a/np.mean(yr)-1),1) for a in yr])
def fitexp(a,t0):   # a*exp(-(t-t0)/tau) by a grid in tau
    best=None
    for tau in np.arange(30,150,.5):
        e=np.exp(-(a[:,0]-t0)/tau); w=1/a[:,2]**2; h=(a[:,1]*e*w).sum()/(e*e*w).sum(); c=(((a[:,1]-h*e)/a[:,2])**2).sum()
        if best is None or c<best[0]: best=(c,tau,h)
    return best
N['e_fold_days']={b:float(fitexp(B[b][(B[b][:,0]>58235)&(B[b][:,0]<58420)],58235)[1]) for b in 'gri'}; a=V[(V[:,0]>58235)&(V[:,0]<58480)][:,[0,3,4]]; N['e_fold_days']['Gaia_G']=float(fitexp(a,58235)[1])
top=B['g'][(B['g'][:,0]<58232)]; pk=float(np.average(top[:,1],weights=1/top[:,2]**2)); N['ztf_g']['added_uJy_mean_2018_03_26_to_04_23']=round(pk,1); N['ztf_g']['first_night_last_night_of_that']=[date(top[0,0]),date(top[-1,0]),len(top)]
D=[]; h_,c_,k_=6.626e-27,2.998e10,1.381e-16; LAM=dict(g=4.77e-5,r=6.42e-5,i=7.9e-5); TT=np.geomspace(5000,60000,600)
for lo,hi in((58195,58225),(58225,58240),(58240,58262),(58262,58283),(58283,58313),(58313,58354),(58354,58410)):
    x=.5*(lo+hi); o={}; e={}
    for b in 'gri':
        a=B[b][(B[b][:,0]>=lo)&(B[b][:,0]<hi)]
        if len(a)<2: continue
        d=np.exp((a[:,0]-x)/72) if lo>=58232 else 1.; w=1/a[:,2]**2; y=a[:,1]*d; o[b]=(y*w).sum()/w.sum(); e[b]=w.sum()**-.5   # each night brought to the middle of the bin with the common decline
    gr=-2.5*np.log10(o['g']/o['r'])-(A['g']-A['r']); eg=1.0857*np.hypot(e['g']/o['g'],e['r']/o['r'])
    y=np.array([o[b]*10**(.4*A[b]) for b in o]); er=np.array([np.hypot(e[b],.03*o[b]) for b in o]); M=np.array([(c_/LAM[b])**3/np.expm1(h_*c_/LAM[b]*(1+Z)/k_/TT) for b in o]); am=(M*(y/er**2)[:,None]).sum(0)/(M**2/er[:,None]**2).sum(0); X=(((y[:,None]-am*M)/er[:,None])**2).sum(0); j=X.argmin(); ok=TT[X<X[j]+1]
    D.append(dict(first=date(lo),last=date(hi),mid_mjd=x,g_minus_r=round(float(gr),2),e=round(float(eg),2),T_K=int(round(TT[j],-2)),T_low=int(round(ok[0],-2)),T_high=int(round(ok[-1],-2)),added_g_uJy=round(float(o['g']),1)))
N['colour']=D

# 3. ZTF alerts and reference images
L=T('ztf_alerts.csv'); sg=[r['sign'] for r in L]; own=[float(r['mjd']) for r in L if r['own_alert']=='1']; N['alerts']=dict(detections=len(L),with_own_alert=len(own),first_own_alert=date(min(own)),negative=sg.count('-1'),positive=len(sg)-sg.count('-1'),first=date(float(L[0]['mjd'])),last=date(float(L[-1]['mjd'])),reference_ids=sorted({r['reference_id'] for r in L if r['reference_id']}))
for r in T('ztf_references.csv'):
    if r['field']=='586' and r['band'] in 'gr':
        b=r['band']; x=[float(l['mag_difference']) for l in L if l['band']==b and float(l['mjd'])>58850]; lo,hi=[(np.datetime64(r[k][:10])-np.datetime64('1858-11-17')).astype(int) for k in('first_utc','last_utc')]; a=B[b][(B[b][:,0]>=lo)&(B[b][:,0]<=hi+1)]
        N['alerts'][b]=dict(reference=r['reference_id'],exposures=int(r['exposures']),first=r['first_utc'][:10],last=r['last_utc'][:10],deficit_since_2020_uJy=round(float(np.median(10**(-.4*(np.array(x)-23.9)))),1),mean_added_light_in_those_weeks_uJy=round(float(a[:,1].mean()),1))

# 4. DECam
N['decam_mag_against_quiet_years']={}
for b in 'grz':
    r=[x for x in T('decam.csv') if x['band']==b]; y=np.array([float(x['mag_minus_quiet_median']) for x in r if x['quiet_year']=='1']); N['decam_mag_against_quiet_years'][b]=dict(quiet_images=len(y),quiet_scatter=round(float(y.std(ddof=1)),3),flare={date(float(x['mjd_start'])):float(x['mag_minus_quiet_median']) for x in r if x['quiet_year']=='0'})

# 5. Place: y = sin(a)(x+f dx)+cos(a)(y+f dy), f = share of the added light in the pass
P=T('gaia_positions.csv'); tp,y,e,a=[col(P,k) for k in('mjd_tcb','along_scan_mas','error_mas','scan_angle_deg')]; a=np.radians(a); act=(tp>58150)&(tp<58500); F=np.zeros(len(tp))
for i in np.flatnonzero(act): j=abs(t-tp[i])<.6; F[i]=max(0,1-f0/f[j].mean()) if j.any() else np.nan
g=np.isfinite(F); tp,y,e,a,F,act=[x[g] for x in(tp,y,e,a,F,act)]
def fit(F,k=slice(None)):
    M=np.c_[np.sin(a),np.cos(a),F*np.sin(a),F*np.cos(a)][k]; Y,E=y[k],e[k]; x=.6
    w=np.hypot(E,x)
    for _ in range(25): C=np.linalg.inv((M/w[:,None]**2).T@M); p=C@((M/w[:,None]**2).T@Y); r=Y-M@p; x=max(.05,mad(r)**2-np.median(E**2))**.5; w0=np.hypot(E,x); w=w0*np.maximum(1,abs(r)/w0/2.5)**.5
    return p,np.diag(C)**.5
p,dp=fit(F); vis=np.cumsum(np.r_[0,np.diff(tp)>.6]); rng=np.random.default_rng(4); fl=[k for k in np.unique(vis) if act[vis==k].any()]; qu=[k for k in np.unique(vis) if k not in fl]; O=[]
for _ in range(2000):   # false offsets: quiet visits given the shares of the flare visits
    F2=np.zeros(len(F))
    for u,k in zip(fl,rng.choice(qu,len(fl),replace=False)): F2[vis==k]=F[vis==u].mean()
    try: O.append(np.hypot(*fit(F2,~act)[0][2:]))
    except np.linalg.LinAlgError: pass
kpc=2.81; off=float(np.hypot(*p[2:])); N['place']=dict(passes=len(F),flare_passes=int(act.sum()),east_mas=[round(p[2],1),round(dp[2],1)],north_mas=[round(p[3],1),round(dp[3],1)],offset_mas=round(off,1),offset_pc=round(off*kpc),false_offsets_95_percent_mas=round(float(np.percentile(O,95)),1))

# 6. Power. Flat universe, H0 70, Om .3
x=np.linspace(0,Z,2001); DC=299792.458/70*np.trapezoid(1/np.sqrt(.3*(1+x)**3+.7),x); DL=DC*(1+Z); cm=DL*3.0857e24; gm=23.9-2.5*np.log10(pk); N['power']=dict(DL_Mpc=round(DL),added_g_mag=round(gm,2),absolute_mag=round(gm-A['g']-5*np.log10(DL*1e5)+2.5*np.log10(1+Z),2),rest_nm=round(477/(1+Z)))
def lum(fg,T): nu=c_/LAM['g']*(1+Z); L=4*np.pi*cm**2*fg*1e-29*10**(.4*A['g'])/(1+Z)*nu; u=h_*nu/k_/T; return L*np.pi**4/15*np.expm1(u)/u**4   # nu L_nu over the share of a black body at nu
N['power']['black_body_erg_s_at_peak']={str(T):float('%.2g'%lum(pk,T)) for T in(11000,13000,16000,20000)}
tt=np.array([d['mid_mjd'] for d in D]); 
for n,k in(('energy_erg',"T_K"),('energy_erg_low','T_low'),('energy_erg_high','T_high')): l=np.array([lum(d['added_g_uJy'],d[k]) for d in D]); N['power'][n]=float('%.2g'%(np.trapezoid(l,tt)*86400/(1+Z)))

# 7. Colour of published events, 60 to 130 days after their peaks (their own frames)
K=T('colour_controls.csv'); N['controls']={}
for c in('TDE','IIn','SLSN','AGN flare'):
    N['controls'][c]={n:[sum(1 for r in K if r['class']==c and r[k]!='' and float(r[k])<-.1),sum(1 for r in K if r['class']==c and r[k]!='')] for n,k in(('first','g_r_first'),('second','g_r_second'))}   # [bluer than -0.1, all]
o=next(r for r in K if r['class']=='this flare'); u=min((r for r in K if r['class'] in('IIn','SLSN') and r['g_r_first']!=''),key=lambda r:float(r['g_r_first'])); N['controls']['this_flare']=[o['g_r_first'],o['e_first'],o['g_r_second'],o['e_second']]; N['controls']['bluest_supernova']=[u['name'],u['g_r_first'],u['e_first'],u['g_r_second'],u['e_second'],round((float(u['g_r_first'])-float(o['g_r_first']))/np.hypot(float(u['e_first']),float(o['e_first'])),1),round((float(u['g_r_second'])-float(o['g_r_second']))/np.hypot(float(u['e_second']),float(o['e_second'])),1)]
n=N['controls']['IIn']['first'][1]+N['controls']['SLSN']['first'][1]; N['controls']['upper_limit_95_percent_supernovae']=round(1-.05**(1/n),2)

# 7b. Steadiness in ZTF g after the flare: scatter of the yearly medians 2019-2025
St=T('steadiness.csv'); N['steadiness_percent']={k:[sum(r['kind']==k for r in St)]+[f(float(r['scatter_of_yearly_medians_percent']) for r in St if r['kind']==k) for f in(min,max)] for k in('this galaxy','active nucleus (broad lines)','starburst')}   # [number, lowest, highest]

# 8. Host: narrow lines in the DESI spectrum of 2021-06-20 (sum over the line minus a straight continuum; H-beta with its stellar absorption left in)
S=T('desi_spectrum.csv'); l=col(S,'wave_vac_A')/(1+Z); s_=col(S,'flux_1e-17'); iv=col(S,'ivar')
def line(l0,half=9.,c1=14,c2=26,mask=()):
    k=abs(l-l0)<half; c=((abs(l-l0)>c1)&(abs(l-l0)<c2)); 
    for u in mask: c&=abs(l-u)>9
    z=np.polyfit(l[c]-l0,s_[c],1); r=s_[k]-np.polyval(z,l[k]-l0); return float(np.trapezoid(r,l[k])),float(z[1])
Ha,ca=line(6564.6,8.,26,45,(6549.9,6585.3)); N2,_=line(6585.3,7.5,26,45,(6564.6,6549.9)); O3,_=line(5008.24); Hb,_=line(4862.7,6.); O1,_=line(6302.05,8.); S2=line(6718.3,7.2,24,40)[0]+line(6732.7,7.2,24,40)[0]; lg=np.log10
N['host']=dict(z=Z,Ha_equivalent_width_A=round(Ha/ca),log_NII_Ha=round(lg(N2/Ha),2),log_OIII_Hb=round(lg(O3/Hb),2),log_SII_Ha=round(lg(S2/Ha),2),log_OI_Ha=round(lg(O1/Ha),2),Ha_observed_at_A=round(6564.6*(1+Z)),limit_NII_Kauffmann=round(.61/(lg(N2/Ha)-.05)+1.3,2),limit_NII_Kewley=round(.61/(lg(N2/Ha)-.47)+1.19,2),limit_SII=round(.72/(lg(S2/Ha)-.32)+1.3,2),limit_OI=round(.73/(lg(O1/Ha)+.59)+1.33,2),star_formation_from_Ha_without_dust=round(4*np.pi*cm**2*Ha*(1+Z)*1e-17*5.4e-42,1))
with open('series.csv','w') as o:   # what the figure shows
    o.write('series,mjd,value,error\n')
    for x in V: o.write('gaia_G_added_uJy,%.3f,%.2f,%.2f\n'%(x[0],x[3],max(x[4],1.5)))
    for b in 'gri':
        for x in B[b]: o.write('ztf_%s_added_uJy,%.3f,%.2f,%.2f\n'%(b,*x))
        r=[y for y in R if y['band']==b]; h=col(r,'hmjd'); y=10**(-.4*(col(r,'mag')-23.9))-Q[b][0]; n=np.floor((h-58119)/30.4375)
        for u in np.unique(n[h>58450]):
            x=y[n==u]
            if len(x)>2: o.write('ztf_%s_month_uJy,%.1f,%.2f,%.2f\n'%(b,h[n==u].mean(),np.median(x),1.25*Q[b][1]/len(x)**.5))
    for d in D: o.write('g_minus_r,%.1f,%.3f,%.3f\n'%(d['mid_mjd'],d['g_minus_r'],d['e']))
json.dump(N,open('numbers.json','w'),indent=1); print(json.dumps(N,indent=1))
