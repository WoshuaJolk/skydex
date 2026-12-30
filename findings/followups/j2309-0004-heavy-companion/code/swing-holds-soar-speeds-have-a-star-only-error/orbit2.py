"""Orbit from velocities: SDSS (entry's table) and SOAR (published / re-reduced), with and without light lost at the slit."""
import csv,json,numpy as np
from scipy.optimize import brentq
F0,PH,T0=2.045216,.16,9000.
sd=json.load(open('entry/numbers.json'))['velocities']; ex={r['exposure']:float(r['bjd_tdb_minus_2450000']) for r in csv.DictReader(open('entry/exposures.csv'))}
ts=np.array([ex[k] for k in sd]); vs=np.array([sd[k][0] for k in sd]); es=np.array([sd[k][1] for k in sd])
S=list(csv.DictReader(open('soar_v.csv'))); t=np.array([float(r['bjd']) for r in S]); v=np.array([float(r['v']) for r in S]); e=np.array([float(r['err']) for r in S]); pv=np.array([float(r['published']) for r in S]); pe=np.array([float(r['published_err']) for r in S]); L=np.array([float(r['light']) for r in S]); sg=np.array([float(r['seeing']) for r in S])/2.355; aug=np.array([r['night']=='Aug' for r in S])
c1=lambda t:np.cos(2*np.pi*(F0*(t-T0)-PH)); s1=lambda t:np.sin(2*np.pi*(F0*(t-T0)-PH))
def lsq(A,y,e): A=np.array(A).T/e[:,None]; C=np.linalg.inv(A.T@A); c=C@(A.T@(y/e)); return c,np.sqrt(np.diag(C)),((A@c-y/e)**2).sum()
def show(n,c,s,x,k): print(f'{n:58s} K {c[0]:6.1f}±{s[0]:4.1f}  mean {c[1]:6.1f}±{s[1]:4.1f}  chi2 {x:5.1f} / {k} points')
print('--- clock and phase of the entry held')
show('SDSS (entry)',*lsq([-c1(ts),1+0*ts],vs,es),len(ts))
show('SOAR published',*lsq([-c1(t),1+0*t],pv,pe),len(t)); show('SOAR re-reduced',*lsq([-c1(t),1+0*t],v,e),len(t))
b=L>.4*np.where(aug,L[aug].max(),L[~aug].max()); show('SOAR re-reduced, only frames with > 40% of the light',*lsq([-c1(t[b]),1+0*t[b]],v[b],e[b]),b.sum())
for n,q in(('Aug',aug),('Sep',~aug)): show('SOAR re-reduced '+n+', SDSS mean speed -71.4 held',*lsq([-c1(t[q]),1e-9+0*t[q]],v[q]+71.4,e[q]),q.sum()) if 0 else print(f'   {n}: K with mean speed -71.4 held:',np.round([(-c1(t[q])*(v[q]+71.4)/e[q]**2).sum()/(c1(t[q])**2/e[q]**2).sum(),1/np.sqrt((c1(t[q])**2/e[q]**2).sum())],1),' published values:',np.round((-c1(t[q])*(pv[q]+71.4)/pe[q]**2).sum()/(c1(t[q])**2/pe[q]**2).sum(),1))
print('--- phase free')
for n,y,ee in(('published',pv,pe),('re-reduced',v,e)):
    c,s,x=lsq([-c1(t),s1(t),1+0*t],y,ee); print(f'SOAR {n}: K {np.hypot(c[0],c[1]):.0f}, late by {np.degrees(np.arctan2(-c[1],c[0]))/360/F0*1440:+.0f} min (±{s[1]/np.hypot(c[0],c[1])/2/np.pi/F0*1440:.0f}), chi2 {x:.1f}')
print('--- slit: star drifts off a 1.0 arcsec slit; peak light of each night taken as centred; sign fitted per night')
x=np.linspace(-.5,.5,401)
def slit(d,s): w=np.exp(-.5*((x-d)/s)**2); return w.mean()/np.exp(-.5*(x/s)**2).mean(),(w*x).sum()/w.sum()
KMS=1/.30*.652/4250*299792.458  # km/s per arcsec across the slit, at 4250 A
print('  km/s per arcsec %.0f'%KMS)
def shifts(top=1.):
    o=[]
    for i in range(len(t)):
        rel=min(L[i]/(top*L[aug==aug[i]].max()),1.); d=0 if rel>=.9999 else brentq(lambda d:slit(d,sg[i])[0]-rel,0,6); o.append(slit(d,sg[i])[1]*KMS)
    return np.array(o)
for top in(1.,1.1,1.3):
    z=shifts(top); print('  centred light = %.1f x the best frame; largest false speed'%top,np.round(z).astype(int))
    for n,y,ee in(('published',pv,pe),('re-reduced',v,e)):
        best=[]
        for a in(-1,1):
            for q in(-1,1): y2=y-np.where(aug,a,q)*z; c,s,xx=lsq([-c1(t),1+0*t],y2,ee); best.append((xx,a,q,round(c[0]),round(s[0]),round(c[1])))
        print('   ',n,'chi2, sign Aug, sign Sep, K, err, mean:',[tuple(np.round(b,1).tolist()) for b in sorted(best)])
print('--- all velocities, free period: re-reduced SOAR + SDSS, offset of SOAR free')
F=np.arange(1.2,9,2e-5); T=np.r_[ts,t]; V=np.r_[vs,v]; E=np.r_[es,np.hypot(e,10)]; so=np.r_[0*ts,0*t+1]
def scan(T,V,E,cols,F):
    o=np.empty(len(F))
    for i,f in enumerate(F): a=2*np.pi*f*(T-T0); A=np.c_[np.cos(a),np.sin(a),cols]/E[:,None]; c,r,_,_=np.linalg.lstsq(A,V/E,rcond=None); o[i]=((A@c-V/E)**2).sum()
    return o
F=np.arange(1.2,9,1.5e-4); import sys
if 'scan' in sys.argv:
    # nights only: coarse period from within-night slopes, SOAR two nights + SDSS
    for nm,m in(('SOAR alone',so>0),('SOAR+SDSS',so>=0)):
        G=np.arange(1.2,9,.002) if m.sum()==len(t) else np.arange(1.2,9,6e-5); col=np.c_[np.ones(m.sum())] if m.sum()==len(t) else np.c_[1-so,so]; o=scan(T[m],V[m],E[m],col[:],G); i=np.argsort(o); pk=[]
        for j in i:
            if all(abs(G[j]-G[k])>.02 for k in pk): pk.append(j)
            if len(pk)==8: break
        print(nm,m.sum(),'points; best frequencies (per day), chi2:',[(round(float(G[k]),4),round(float(o[k]),1)) for k in pk],' at the entry frequency',round(float(o[abs(G-F0)<.01].min()),1),' at twice',round(float(o[abs(G-2*F0)<.01].min()),1))
