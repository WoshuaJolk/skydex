"""Recomputes the numbers on the page from the tables in this folder (numpy only) and writes numbers.json and series.csv."""
import csv,json,os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
Z=1.353; N={}; SER=[]
def read(f):
    with open(f) as h: r=list(csv.DictReader(h))
    def num(v):
        try: return float(v)
        except ValueError: return np.nan if v=='' else v
    return {k:np.array([num(x[k]) for x in r]) for k in r[0]}
def plain(v): return v.item() if isinstance(v,np.generic) else [plain(x) for x in v] if isinstance(v,(list,tuple)) else v
def put(k,v): N[k]=plain(v); print(f'{k}: {N[k]}')
r3=lambda v:round(float(v),3); year=lambda m:2000+(m-51544.5)/365.25; mag=lambda a,b:-2.5*np.log10(a/b)

print('--- 1. depth of the break in the five spectra')
s=read('spectra.csv'); w=s['wave_vac_A']/(1+Z); D=[k[2:] for k in s if k.startswith('f_')]
win=lambda d,a,b:np.nanmedian(s['f_'+d][(w>a)&(w<b)])
def B(d): return mag(win(d,2250,2450),win(d,3150,3350))
def berr(d):   # random error of B: robust scatter of the bins about a running mean
    o=0
    for a,b in((2250,2450),(3150,3350)):
        y=s['f_'+d][(w>a)&(w<b)]; y=y[np.isfinite(y)]; e=np.diff(y); o+=(1.0857*1.2533*1.4826*np.median(abs(e))/2**.5/np.median(y)/len(y)**.5)**2
    return o**.5
for d in D: put('break_depth_'+d,r3(B(d))); put('  random_error_'+d,r3(berr(d))); put('  slope_above_break_'+d,r3(mag(win(d,3150,3350),win(d,3700,3900)))) 
new=np.mean([B(d) for d in D[-2:]]); dB=new-B(D[0]); put('break_depth_2021_mean',r3(new)); put('change_of_break_depth_2000_to_2021',r3(dB))
for d in D[-2:]: put(f'flux_ratio_{d}_to_2000_at_1700_2500_A',r3(np.nanmedian((s["f_"+d]/s["f_"+D[0]])[(w>1700)&(w<2500)]))); put(f'flux_ratio_{d}_to_2000_at_3150_3900_A',r3(np.nanmedian((s["f_"+d]/s["f_"+D[0]])[(w>3150)&(w<3900)])))

print('--- 2. light curve, all surveys in Pan-STARRS filters (offsets from the quasar\'s own spectra, interpolated in time)')
o=read('filter_offsets.csv'); p=read('photometry.csv'); mjd0=dict(zip(D,(51788,55480,58040,59490,59507)))
def offs(sv,b,m):
    k=(o['survey']==sv.replace(' alerts',''))&(o['band']==b); return np.interp(m,[mjd0[d] for d in o['spectrum'][k]],o['to_ps1'][k])
C={}
for sv in('SDSS','PS1 mean 2010-2014','DECam','ZTF','ZTF alerts'):
    for b in 'gri':
        k=(p['survey']==sv)&(p['band']==b); m,y=p['mjd'][k],p['mag'][k]
        if not len(m): continue
        if not sv.startswith('PS1'): y=y+offs(sv,b,m)
        yr=np.floor(year(m)-.2)
        for q in np.unique(yr):   # one observing season; the quasar is behind the Sun in February
            j=yr==q
            if sv=='ZTF' and j.sum()<5 or sv=='ZTF alerts' and q<2026: continue   # alerts only where the light curves end
            C[sv,b,int(q)]=(year(m[j]).mean(),np.median(y[j]),int(j.sum())); SER.append(('light',sv,b,round(year(m[j]).mean(),2),round(np.median(y[j]),3),int(j.sum())))
for b in 'gri':
    a=[C['SDSS',b,q][1] for q in(1999,2000)]; e=C['ZTF',b,2025][1]; put(f'{b}_1999_2000',r3(np.mean(a))); put(f'{b}_2004',r3(C['SDSS',b,2004][1])); put(f'{b}_2010_2014_PS1',r3(C['PS1 mean 2010-2014',b,2012][1])); put(f'{b}_2025',r3(e)); put(f'{b}_change_1999_2000_to_2025',r3(e-np.mean(a)))
g=[(q,round(C['ZTF','g',q][1],3)) for q in range(2018,2026)]; put('ZTF_g_seasons',g); put('brighter_in_g_every_season_2018_2025',all(b[1]<a[1] for a,b in zip(g,g[1:])))
for b in 'gr':
    x,y=[(p['mjd'][k],p['mag'][k]) for k in [(p['survey']==sv)&(p['band']==b) for sv in('ZTF alerts','ZTF')]]; near=.007; e=np.array([m-y[1][abs(y[0]-t)<near].mean() for t,m in zip(*x) if (abs(y[0]-t)<near).any()])   # light-curve times are corrected to the Sun (up to 8 minutes)
    put(f'ZTF_alerts_minus_light_curve_same_exposure_{b}',dict(n=len(e),median=r3(np.median(e)),scatter=r3(1.4826*np.median(abs(e-np.median(e))))))
    u=C['ZTF alerts',b,2026]; put(f'{b}_2026_alerts',r3(u[1])); put(f'  points_and_change_since_2025_{b}',[u[2],r3(u[1]-C['ZTF',b,2025][1])])
k=(p['survey']=='ZTF alerts'); put('last_alert_mjd',r3(p['mjd'][k].max()))
W=read('wise_w1.csv'); m=W['mjd']; h=np.cumsum(np.r_[0,np.diff(m)>30]); V=[]
for q in np.unique(h):
    y=W['w1mpro'][h==q]; c=np.median(y); y=y[abs(y-c)<4*max(1.4826*np.median(abs(y-c)),.01)]
    if len(y)>=3: V.append((year(m[h==q]).mean(),y.mean(),max(y.std(ddof=1)/len(y)**.5,.004))); SER.append(('light','WISE','W1',round(V[-1][0],2),round(V[-1][1],3),len(y)))
V=np.array(V); put('W1_half_year_means',len(V)); put('W1_first_last_year',[round(V[0,0],1),round(V[-1,0],1)]); put('W1_scatter_of_means',r3(V[:,1].std(ddof=1))); put('W1_largest_minus_smallest',r3(np.ptp(V[:,1])))

print('--- 3. comparison quasars: change of g-r in ZTF, medians of 2018-2019 and 2024-2025')
k=lambda b,a,c:np.median(p['mag'][(p['survey']=='ZTF')&(p['band']==b)&(p['mjd']>=a)&(p['mjd']<c)]); ours={b:k(b,60310,61041)-k(b,58119,58849) for b in 'gri'}
put('J2204_change_g_r_i_ZTF',[r3(ours[b]) for b in 'gri']); us=ours['g']-ours['r']; put('J2204_change_of_g_minus_r',r3(us))
q=read('field_stars.csv')
for b in 'gri':
    j=(q['band']==b)&(q['sep_arcsec']>1.5); m0=q['mag_1819'][(q['band']==b)&(q['sep_arcsec']<1.5)][0]; j&=q['mag_1819']<m0+1.2; e=(q['mag_2425']-q['mag_1819'])[j]; put(f'stars_nearby_{b}_changes',[r3(x) for x in e])
put('nearest_other_ZTF_source_arcsec',r3(q['sep_arcsec'][q['sep_arcsec']>1.5].min()))
c=read('comparison_light.csv'); dg,dr,di=(c[f'{b}_2425']-c[f'{b}_1819'] for b in 'gri'); dc=dg-dr
for q in('bright','faint'):
    j=(c['set']==q)&np.isfinite(dc); put(f'{q}_quasars',int(j.sum())); put(f'  {q}_z_range',[r3(c['z'][j].min()),r3(c['z'][j].max())]); put(f'  {q}_i_range',[r3(c['i_sdss'][j].min()),r3(c['i_sdss'][j].max())]); put(f'  {q}_95_percent_within',r3(np.percentile(abs(dc[j]),95))); put(f'  {q}_largest',r3(abs(dc[j]).max()))
j=np.isfinite(dc); put('quasars_that_changed_g_minus_r_as_much',f'{int((abs(dc[j])>=abs(us)).sum())} of {int(j.sum())}')
SER+=[('g-r change',q,n,'',round(v,3),'') for q,n,v in zip(c['set'][j],c['name'][j],dc[j])]
v=(abs(dg)>.15)&np.isfinite(di); put('ratio_i_to_g_change_quasars_with_g_change_over_0.15',dict(n=int(v.sum()),median=r3(np.median(di[v]/dg[v])),p16_p84=[r3(x) for x in np.percentile(di[v]/dg[v],[16,84])])); put('ratio_i_to_g_change_J2204',r3(ours['i']/ours['g']))

print('--- 4. comparison quasars: change of the break depth, first SDSS to last DESI spectrum')
t=read('comparison_spectra.csv'); b0=mag(t['blue_sdss'],t['red_sdss']); b1=mag(t['blue_desi'],t['red_desi']); db=b1-b0; R0=mag(t['red_desi'],t['far_desi'])-mag(t['red_sdss'],t['far_sdss'])
for q in('bright','faint','MgII_BAL'):
    j=(t['set']==q)&np.isfinite(db); a=abs(db[j]); put(f'{q}_spectra',int(j.sum())); put(f'  {q}_95_percent_within',r3(np.percentile(a,95))); put(f'  {q}_changed_more_than_J2204',int((a>=abs(dB)).sum())); u=np.argsort(-a)[:4]; put(f'  {q}_largest',[(t['name'][j][i],r3(db[j][i])) for i in u])
j=(t['set']!='MgII_BAL')&np.isfinite(R0); put('slope_above_break_95_percent_of_ordinary_within',r3(np.percentile(abs(R0[j]),95))); put('slope_above_break_change_J2204',r3(np.mean([mag(win(d,3150,3350),win(d,3700,3900)) for d in D[-2:]])-mag(win(D[0],3150,3350),win(D[0],3700,3900))))

j=(t['set']=='bright')&np.isfinite(b0)&np.isfinite(b1); q=np.median(b1[j]); put('break_depth_of_ordinary_quasars_median_DESI',r3(q)); put('  their_5_to_95_percent',[r3(x) for x in np.percentile(b1[j],[5,95])]); put('J2204_excess_over_ordinary_2000_and_2021',[r3(B(D[0])-q),r3(new-q)]); put('light_at_2350_A_against_ordinary_2000_and_2021',[r3(10**(-.4*(x-q))) for x in(B(D[0]),new)])
k=lambda b,y:np.median([v[1] for (sv,bb,q),v in C.items() if sv=='DECam' and bb==b and q==y]); put('DECam_change_2013_to_2018_g_i',[r3(k('g',2018)-k('g',2013)),r3(k('i',2018)-k('i',2013))])

print('--- 5. what a uniform dust screen would do (Pei 1992 laws, filter centres 4866 and 7545 A)')
def pei(l,a,L,b,n): x=l/1e4; return sum(A/((x/q)**m+(q/x)**m+c) for A,q,c,m in zip(a,L,b,n))
SMC=lambda l:pei(l,(185,27,.005,.01,.012,.03),(.042,.08,.22,9.7,18,25),(90,5.5,-1.95,-1.95,-1.8,0),(2,4,2,2,2,2)); MW=lambda l:pei(l,(165,14,.045,.002,.002,.012),(.047,.08,.22,9.7,18,25),(90,4,-1.95,-1.95,-1.8,0),(2,6.5,2,2,2,2))
for n,f in(('SMC',SMC),('Milky_Way',MW)): put(f'i_change_expected_from_g_change_{n}',r3(N['g_change_1999_2000_to_2025']*f(7545/(1+Z))/f(4866/(1+Z))))
json.dump(N,open('numbers.json','w'),indent=1)
with open('series.csv','w',newline='') as h: q=csv.writer(h); q.writerow('kind survey_or_set band_or_name year value n'.split()); q.writerows(SER)
