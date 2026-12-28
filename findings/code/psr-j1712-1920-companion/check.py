"""Rebuilds the numbers quoted for PSR J1712-1920 from the files next to it (no download, about a minute) and writes numbers.json.
 pixels.json  small cut-outs of six public DECam r images: the star is measured again here by a fit of point sources to the pixels
 decam.csv    our full measurement of 15 public DECam images (measure.py), Pan-STARRS magnitudes as zero point
 ztf.csv      ZTF points of the bright neighbour (whose light includes the star) and three comparison stars
 gaia.csv     the five Gaia DR4 visits of the star"""
import csv,json,os,numpy as np
from scipy.optimize import least_squares
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FB0,T0=6.309608043e-5,60084.88545055      # ATNF catalogue 2.9.0: orbital frequency (Hz), ascending node (MJD, TDB, at the Solar System barycentre)
P=1/FB0/86400; PRINTED=.183439029          # days; second value: Table 3 of Thongmeearkom et al. (arXiv:2602.20811v2)
N={}; read=lambda f:list(csv.DictReader(open(f))); mag=lambda u:23.9-2.5*np.log10(u)
def phase(b,p=P): return ((b-T0)/p)%1
print('orbit %.10f d = %.4f h'%(P,24*P)); N['orbit_hours']=round(24*P,4)

print('\n1. DECam, full measurement. flux = microjansky at the Gaia DR4 position, minus the median of empty places; error = the larger of the formal one and the scatter of empty places')
D=read('decam.csv')
for r in D:
    r['b']=float(r['bjd_tdb']); r['ph']=phase(r['b']); r['F']=float(r['flux_uJy'])-float(r['blank_median']); r['e']=max(float(r['err_formal']),float(r['err_blank']))
for r in sorted(D,key=lambda r:('griz'.index(r['filter']),r['ph'])): print('  %s %s phase %.3f (printed period: %.3f)  %6.2f +- %.2f  %s   bright neighbour %s'%(r['frame'],r['filter'],r['ph'],phase(r['b'],PRINTED),r['F'],r['e'],'mag %.2f'%mag(r['F']) if r['F']>3*r['e'] else 'mag > %.2f (3 sigma)'%mag(max(r['F'],0)+3*r['e']),r['neighbour_uJy']))
g={r['frame']:r for r in D}; a,b=g['c4d_140630_024148'],g['c4d_140630_050025']
N['june2014']=dict(hours_apart=round(24*(b['b']-a['b']),2),phases=[round(a['ph'],3),round(b['ph'],3)],flux=[round(a['F'],2),round(b['F'],2)],err=[round(a['e'],2),round(b['e'],2)],mag_bright=round(mag(b['F']),2),mag_limit_3sigma=round(mag(max(a['F'],0)+3*a['e']),2))
c=[g[k] for k in ('c4d_240714_013040','c4d_240714_013342')]; d=[g[k] for k in ('c4d_240715_012932','c4d_240715_013233')]
w=lambda q:(sum(r['F']/r['e']**2 for r in q)/sum(1/r['e']**2 for r in q),sum(1/r['e']**2 for r in q)**-.5); C,E=w(c),w(d)
N['july2024']=dict(phases_bright=[round(r['ph'],3) for r in c],bright=[round(x,2) for x in C],mag_bright=round(mag(C[0]),2),phases_faint=[round(r['ph'],3) for r in d],faint=[round(x,2) for x in E],mag_faint=round(mag(E[0]),2),ratio=round(C[0]/E[0],1))
nb=[float(r['neighbour_uJy']) for r in D if r['filter']=='r']; N['neighbour_r_uJy']=[min(nb),max(nb)]
N['printed_period_phases']={r['frame']:round(phase(r['b'],PRINTED),3) for r in (a,b,*c,*d)}
print(json.dumps({k:N[k] for k in ('june2014','july2024','neighbour_r_uJy','printed_period_phases')},indent=1))

print('\n2. The same star from the cut-outs alone (one elliptical Moffat shape per image, fitted together with the two Gaia DR3 stars in the field; formal errors)')
O=json.load(open('pixels.json')); N['cutouts']={}
def fit(v):
    im=np.array(v['image'],float); s=np.sqrt(v['sky_noise']**2+np.clip(im,0,None)/4+(.01*np.clip(im,0,None))**2); Y,X=np.mgrid[:im.shape[0],:im.shape[1]]; J=np.linalg.inv(np.array(v['cd'])); yr=(v['mjd']-57388.5)/365.25; S=[(v['x'],v['y'])]
    for q in O['gaia_dr3_stars']: d=J@np.array([q['E']+q['pmE']*yr/1e3,q['N']+q['pmN']*yr/1e3]); S.append((v['x']+d[0],v['y']+d[1]))
    def lin(p):
        a,q,t,be,dx,dy=p; c,k=np.cos(t),np.sin(t); A=[]
        for x,y in S: u,w=X-x-dx,Y-y-dy; A.append(((be-1)/(np.pi*a*a*q)*(1+((u*c+w*k)/a)**2+((w*c-u*k)/a/q)**2)**(-be)/s).ravel())
        A.append((1/s).ravel()); M=np.array(A).T; b=(im/s).ravel(); C=np.linalg.pinv(M.T@M); z=C@(M.T@b); return z,C,b-M@z
    r=least_squares(lambda p:lin(p)[2],[3.5,1,.1,3,0,0],bounds=([1,.6,-4,1.5,-2,-2],[15,1.6,4,9,2,2]),x_scale=[1,.2,.5,1,.3,.3]); z,C,_=lin(r.x); i=[q['id'] for q in O['gaia_dr3_stars']].index('4128363246848267776')+1
    return z[0]*v['ujy'],C[0,0]**.5*v['ujy'],z[i]*v['ujy']
for f,v in O['frames'].items():
    F,e,n=fit(v); N['cutouts'][f]=[round(F,2),round(e,2),round(n,1)]; print('  %s phase %.3f star %6.2f +- %.2f microjansky, bright neighbour %.0f'%(f,v['phase'],F,e,n))

print('\n3. ZTF: one sine wave, periods from 2.4 to 12 hours (2 to 10 cycles a day)')
Z=read('ztf.csv')
def get(star,bands='gri'):
    out=[]
    for b in bands:
        a=np.array([[float(r['bjd_tdb_minus_2400000.5']),float(r['mag']),float(r['err'])] for r in Z if r['star']==star and r['band']==b]); f=10**(-.4*(a[:,1]-np.median(a[:,1]))); s=1.4826*np.median(abs(f-1)); k=abs(f-1)<5*s; e=np.hypot(.921*a[k,2],.005); f=f[k]; out.append(np.c_[a[k,0],f-np.average(f,weights=1/e**2),e])
    return np.concatenate(out)
def power(d,fr):   # drop in chi-square, in units of the reduced chi-square of constant light
    t,y,w=d[:,0]-59000,d[:,1],1/d[:,2]**2; w=w/w.sum(); y=y-(w*y).sum(); o=np.empty(len(fr)); YY=(w*y*y).sum()
    for i in range(0,len(fr),1500):
        a=2*np.pi*fr[i:i+1500,None]*t; c,s=np.cos(a),np.sin(a); C,S=c@w,s@w; yc,ys=c@(w*y),s@(w*y); cc=(c*c)@w-C*C; ss=(s*s)@w-S*S; cs=(c*s)@w-C*S; D_=cc*ss-cs*cs; o[i:i+1500]=(yc**2*ss+ys**2*cc-2*yc*ys*cs)/D_/YY
    return o*(len(t)-1)
def wave(d):
    u=2*np.pi*phase(d[:,0]); A=np.c_[np.ones(len(d)),np.cos(u),np.sin(u)]/d[:,2:3]; b=d[:,1]/d[:,2]; c=np.linalg.lstsq(A,b,rcond=None)[0]; V=np.linalg.inv(A.T@A)*((b-A@c)**2).sum()/(len(d)-3); am=np.hypot(c[1],c[2]); s=np.sqrt((V[1,1]+V[2,2])/2); return [round(float(x),3) for x in (100*am,100*s,(np.arctan2(c[2],c[1])/2/np.pi)%1,s/am/2/np.pi)]+[len(d)]
fr=np.arange(2,10,1/2727/5); N['ztf']={}
for s in ('blend','comp1','comp2','comp3'):
    d=get(s); p=power(d,fr); pk=[]
    for j in np.argsort(p)[::-1]:
        if all(abs(fr[j]-x)>.004 for x,_ in pk): pk.append((round(float(fr[j]),4),round(float(p[j]),1)))
        if len(pk)==3: break
    N['ztf'][s]=dict(wave_at_radio_orbit=wave(d),power_at_radio_orbit=round(float(power(d,np.array([1/P]))[0]),1),highest_peaks=pk); print('  %-6s half-size %.2f +- %.2f %%, maximum at phase %.2f +- %.2f, %d points;'%(s,*N['ztf'][s]['wave_at_radio_orbit']),'highest peaks (cycles a day, power)',pk,'radio orbit %.4f'%(1/P))
N['ztf']['blend_by_band']={b:wave(get('blend',b)) for b in 'gri'}; d=get('blend'); m=np.median(d[:,0]); N['ztf']['blend_halves']=[wave(d[d[:,0]<m]),wave(d[d[:,0]>=m])]; print('  bands',N['ztf']['blend_by_band'],'\n  halves',N['ztf']['blend_halves'])

print('\n4. Gaia DR4 visits'); G=read('gaia.csv'); N['gaia']=[]
for r in G: q=(round(phase(float(r['bjd_tdb'])),3),float(r['G']),float(r['err'])); N['gaia'].append(q); print('  phase %.3f G %.2f +- %.2f'%q)
print('\n5. Position'); s=np.hypot((258.00601432499127-258.005990991)*np.cos(np.radians(19.34)),-19.340109870080415+19.340147286)*3600; n=224; N['position']=dict(gaia_minus_radio_arcsec=round(s,3),gaia_dr3_stars_within_60_arcsec=n,chance_percent=round(100*n*(s/60)**2,2)); print('  Gaia minus radio %.3f arcsec; %d Gaia DR3 stars within 60 arcsec, so a chance neighbour this close: %.2f %%'%(s,n,100*n*(s/60)**2))
json.dump(N,open('numbers.json','w'),indent=1)
