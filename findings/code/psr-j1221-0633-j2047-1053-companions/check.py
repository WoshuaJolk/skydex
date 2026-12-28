"""Rebuilds the numbers quoted for PSR J1221-0633 and PSR J2047+1053 from decam.csv (one row per public DECam image, made by measure.py) and pixels.json (four cut-outs); no download, a few seconds. Writes numbers.json."""
import csv,json,os,numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); N={}; mag=lambda u:23.9-2.5*np.log10(u)
LB=1.550519768e-8; tdb=lambda m:m-(m-43144.0003725)*LB     # the catalogue gives both orbits in TCB
EPH={'J1221-0633':(.3863495385*(1-LB),tdb(57906.1230476)),'J2047+1053':(.1242894711*(1-LB),tdb(55582.4535832))}   # ATNF catalogue 2.9.0: orbital period (d), ascending node (MJD)
D=[]
for r in csv.DictReader(open('decam.csv')):
    P,T=EPH[r['psr']]; r['b']=float(r['bjd_tdb']); r['ph']=((r['b']-T)/P)%1; r['F']=float(r['flux_uJy'])-float(r['blank_median']); r['e']=max(float(r['err_formal']),float(r['err_blank']))
    if not np.isfinite(r['F']) or float(r['chi'])>5: print('left out:',r['psr'],r['frame'],r['filter'],'(no zero point)' if not np.isfinite(r['F']) else '(bad pixels at the position)'); continue
    D.append(r)
def pick(p,f,a=0,b=1,d=''): return [r for r in D if r['psr']==p and r['filter']==f and a<=r['ph']<b and r['frame'][4:].startswith(d)]
def mean(q): w=np.array([1/r['e']**2 for r in q]); return round(float((w*[r['F'] for r in q]).sum()/w.sum()),2),round(float(w.sum()**-.5),2)
def show(k,q):
    m=mean(q); N[k]=dict(images=len(q),phases=[round(min(r['ph'] for r in q),3),round(max(r['ph'] for r in q),3)],flux_uJy=m[0],err=m[1],mag=round(float(mag(m[0])),2) if m[0]>3*m[1] else None,limit_3sigma=None if m[0]>3*m[1] else round(float(mag(max(m[0],0)+3*m[1])),2)); print('  %-42s'%k,N[k])
def wave(q,P,T,free=True):
    F=np.array([r['F'] for r in q]); e=np.array([r['e'] for r in q]); u=2*np.pi*(np.array([r['b'] for r in q])-T)/P; A=np.c_[np.ones(len(F)),np.cos(u),np.sin(u)]/e[:,None]; C=np.linalg.inv(A.T@A); c=C@(A.T@(F/e)); am=np.hypot(c[1],c[2]); return ((F/e-A@c)**2).sum(),c[0],am,(np.arctan2(c[2],c[1])/2/np.pi)%1,np.sqrt((C[1,1]+C[2,2])/2)/am/2/np.pi
rng=np.random.default_rng(1)
for p,f in (('J1221-0633','VR'),('J2047+1053','r')):
    P,T=EPH[p]; q=pick(p,f); F=np.array([r['F'] for r in q]); e=np.array([r['e'] for r in q]); m=mean(q)[0]; c0=(((F-(F/e**2).sum()/(1/e**2).sum())/e)**2).sum(); c1,me,am,mx,se=wave(q,P,T); span=np.ptp([r['b'] for r in q]); n=0; W=[]
    while len(W)<5000:
        fr=1/P*(1+rng.uniform(-.15,.15))
        if abs(fr-1/P)>5/span: x=wave(q,1/fr,T); W.append((x[0],abs((x[3]-.75+.5)%1-.5)<.05))
    W=np.array(W); G=W[:,0]<=c1; N[f'{p} {f} wave']=dict(images=len(q),nights=len({r['frame'][4:10] for r in q}),chi2_constant=round(float(c0),1),chi2_wave_at_radio_period=round(float(c1),1),orbit_mean_uJy=round(float(me),2),orbit_mean_mag=round(float(mag(me)),2),maximum_at_phase=round(float(mx),3),err=round(float(se),3),wrong_periods_as_good=int(G.sum()),of_these_with_maximum_within_0p05_of_0p75=int((G&(W[:,1]>0)).sum()),wrong_periods=len(W)); print(p,f,N[f'{p} {f} wave'])
print('PSR J1221-0633'); show('J1221 VR 2019-04-02, 600 s',pick('J1221-0633','VR',d='190402')); show('J1221 VR 2019-04-03, 550 s',pick('J1221-0633','VR',d='190403')); show('J1221 VR 2016-03-31, 5 x 40 s',pick('J1221-0633','VR',d='160331')); show('J1221 VR 2016-04-01, 5 x 40 s',pick('J1221-0633','VR',d='160401')); show('J1221 z 0.70-0.76',pick('J1221-0633','z',.7,.76)); show('J1221 r 0.20-0.32',pick('J1221-0633','r',.2,.32))
show('J1221 VR 2014-03-25, 340 s',pick('J1221-0633','VR',.7,.8,'140325')); show('J1221 VR 2014-03-25, 420 s',pick('J1221-0633','VR',.9,.92,'140325')); show('J1221 i 2015-03-02, 5 x 110 s',pick('J1221-0633','i',.9,.98,'150302')); show('J1221 z 2015-03-02, 4 x 100 s',pick('J1221-0633','z',.9,.98,'150302'))
_,me,am,mx,_=wave(pick('J1221-0633','VR'),*EPH['J1221-0633'])   # the r images at phases 0.54 to 0.63 against the curve of the VR images
for k,q in (('J1221 r 0.54-0.63, three images of 40 to 50 s, 2015 and 2025',pick('J1221-0633','r',.54,.63,'15')+pick('J1221-0633','r',.54,.63,'25')),('J1221 r 0.54-0.63, two images of 67 and 117 s, 2017',pick('J1221-0633','r',.54,.63,'17'))):
    show(k,q); w=np.array([1/r['e']**2 for r in q]); x=float((w*[me+am*np.cos(2*np.pi*(r['ph']-mx)) for r in q]).sum()/w.sum()); f,e=mean(q); N[k].update(VR_curve_uJy=round(x,2),sigma_from_curve=round((f-x)/e,1)); print('     the VR curve gives %.2f there: %+.1f sigma'%(x,(f-x)/e))
print('PSR J2047+1053'); P,T=EPH['J2047+1053']; me=[float(mag(wave(pick('J2047+1053',f),P,T)[1])) for f in 'ri']; N['J2047 orbit mean on the R scale']=dict(r=round(me[0],2),i=round(me[1],2),R=round(me[0]-.2936*(me[0]-me[1])-.1439,2)); print('   orbit mean, R from r and i (Lupton 2005):',N['J2047 orbit mean on the R scale']); show('J2047 r 0.70-0.79',pick('J2047+1053','r',.7,.79)); show('J2047 r 0.11-0.35',pick('J2047+1053','r',.11,.35)); show('J2047 r 0.01-0.04',pick('J2047+1053','r',.01,.04)); show('J2047 i 0.68-0.71',pick('J2047+1053','i',.68,.71)); show('J2047 i 0.35-0.44',pick('J2047+1053','i',.35,.44))
print('Distance of the light from the radio position, images above 8 sigma (arcsec east, north)')
for p in EPH:
    q=[r for r in D if r['psr']==p and r['F']>8*r['e']]; o=np.array([[float(r['off_E']),float(r['off_N'])] for r in q]); w=np.array([(r['F']/r['e']/float(r['fwhm_arcsec']))**2 for r in q]); m=(o*w[:,None]).sum(0)/w.sum(); N[p+' offset_arcsec']=dict(images=len(q),E=round(float(m[0]),2),N=round(float(m[1]),2),distance=round(float(np.hypot(*m)),2)); print('  ',p,N[p+' offset_arcsec'])
    if p=='J2047+1053':   # the catalogue gives this pulsar a proper motion (-2.1 east, -17.0 north, mas/yr) and no date for its position; here the date of the spin solution, MJD 56414.31, is used
        t=np.array([(float(r['mjd_utc_mid'])-56414.31)/365.25 for r in q]); m=((o-np.c_[-2.1*t,-17.*t]/1e3)*w[:,None]).sum(0)/w.sum(); N[p+' offset_with_pulsar_moved_arcsec']=dict(E=round(float(m[0]),2),N=round(float(m[1]),2),distance=round(float(np.hypot(*m)),2)); print('   the same, pulsar moved to the date of each image',N[p+' offset_with_pulsar_moved_arcsec'])
for p,n in (('J1221-0633',185),('J2047+1053',143)): N[p+' chance_within_0p2_arcsec_percent']=round(100*n*.2**2/(90**2-1.5**2),2); print('   %s: %d sources between 1.5 and 90 arcsec in a deep image, chance of one within 0.2 arcsec %.2f %%'%(p,n,N[p+' chance_within_0p2_arcsec_percent']))
print('From the cut-outs alone: light in a 1.1 arcsec circle at the radio position minus the median of 1.1 arcsec circles 1.8 to 5 arcsec away without a star; error = scatter of those circles')
for v in json.load(open('pixels.json'))['frames']:
    im=np.array(v['image']); Y,X=np.mgrid[:49,:49]; s=lambda x,y:im[np.hypot(X-x,Y-y)<1.1/.263].sum(); T=s(v['x'],v['y']); B=[]
    for a in np.radians(np.arange(0,360,15)):
        for r in (1.9,3.2,4.5):
            x,y=v['x']+r/.263*np.cos(a),v['y']+r/.263*np.sin(a); k=np.hypot(X-x,Y-y)<1.6/.263
            if im[k].max()<6*v['sky_noise']: B.append(s(x,y))
    B=np.array(B); m=np.median(B); e=1.4826*np.median(abs(B-m)); f=1-2**(-(2*1.1/v['fwhm_arcsec'])**2); N['cutout '+v['frame']]=[round(float((T-m)*v['ujy']/f),2),round(float(e*v['ujy']/f),2)]; print('  ',v['psr'],v['frame'],v['filter'],'phase %.2f'%v['phase'],'%.2f +- %.2f microjansky (%d empty circles)'%(*N['cutout '+v['frame']],len(B)))
json.dump(N,open('numbers.json','w'),indent=1)
