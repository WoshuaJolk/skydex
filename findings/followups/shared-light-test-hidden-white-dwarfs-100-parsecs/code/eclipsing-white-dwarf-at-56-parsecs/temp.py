# star 6803255276634099456: blue eclipse in ASAS-SN at the TESS timetable, white dwarf temperature, white dwarf size from its transit
import json,re,csv,numpy as np
from screen import prep,one,orbit
F=json.load(open('fit.json')); s='6803255276634099456'; o=orbit(s); P,T0,w=F['P'],F['T0'],F['w']; B=prep(s,P); mags={}
for b in B: mags[b]=np.median([float(r['mag']) for r in csv.DictReader(l for l in open(f'lc/{s}.csv') if l[0]!='#') if r['band']==b and r['detected']=='1'])
G,D=one(B,P,T0,w); print('ASAS-SN at the TESS eclipse times:',{b:'%.1f+-%.1f %% (%d points, mag %.2f)'%(100*d[0],100*d[1],d[2],mags[b]) for b,d in D.items()})
h=np.arange(.05,.96,.02); N={b:np.array([one(B,P,T0+x*P,w)[1][b][0] for x in h]) for b in D}; print('  45 other phases: scatter',{b:'%.1f %%, max %.1f %%'%(100*v.std(),100*v.max()) for b,v in N.items()})
def tab(M):
    q=[]
    for l in open(f'wd/T_{M:.2f}').read().splitlines()[2:]:
        try: v=[float(z) for z in l.split()]
        except ValueError: break
        if q and v[0]<=q[-1][0]: break
        q.append(v)
    return np.array(q)
H=open('wd/T_0.55').read().splitlines()[1].replace('log g','logg').split(); mod=5*np.log10(1000/17.997/10)
for M in(.55,.60):
    T=tab(M); te=np.arange(3500,8001,10.); f=lambda n:np.interp(te,T[:,0],T[:,H.index(n)])+mod; I=f('I'); RP=f('G3_RP'); gi=[i for i,z in enumerate(H) if z=='g'][0]; g=np.interp(te,T[:,0],T[:,gi])+mod; V=f('V')
    for nm,mt in(('I band',I),('Gaia RP',RP)):
        dep=10**(-.4*(mt-12.68)); d,e=F['depth'],np.hypot(F['edepth'],.07*F['depth']); k=lambda x:float(np.interp(x,dep,te)); t=k(d); j=abs(te-t).argmin(); print('  %.2f Msun, TESS depth read as %s: %.0f K (%.0f-%.0f); then expected g %.1f %%, V %.1f %%, NUV %.1f (GALEX 22.3+-0.4)'%(M,nm,t,k(d-e),k(d+e),100*10**(-.4*(g[j]-mags['g'])),100*10**(-.4*(V[j]-mags['V'])),f('NUV')[j]))
rng=np.random.default_rng(1); R=o['R']*(1+.04*rng.normal(size=20000)); re2=4*1.4766*o['m2']*o['a']/695700; tr=re.search(r'side: (\d+)\+-(\d+)',open('tr.txt').read()); d,e=float(tr[1])*1e-6,float(tr[2])*1.19e-6; x=(d+e*rng.normal(size=20000)); k2=(x+2*re2/R**2)/1.08; rw=R*np.sqrt(np.clip(k2,0,None)); x=min(o['m2'],1.4)/1.44; print('white dwarf radius from its transit: %.4f (%.4f-%.4f) solar radii; %.2f solar masses predict %.4f; silhouette %.0f ppm, lensing returns %.0f ppm'%(np.median(rw),*np.percentile(rw,[16,84]),o['m2'],.0114*np.sqrt(x**(-2/3)-x**(2/3)),1e6*(np.median(rw)/o['R'])**2,2e6*re2/o['R']**2))
L=P/np.pi*np.arcsin(o['R']/o['a'])*1440; i=np.linspace(80,90,2001); bb=o['a']*np.cos(np.radians(i)); ln=P/np.pi*1440*np.arcsin(np.sqrt(np.clip(o['R']**2-bb**2,0,None))/o['a']); print('longest eclipse %.1f min, seen %.1f+-%.1f; tilt %.1f (radius 4%% smaller/larger: %.1f / %.1f)'%(L,w*1440,F['ew']*1440,np.interp(w*1440,ln,i),*[np.interp(w*1440,P/np.pi*1440*np.arcsin(np.sqrt(np.clip((o['R']*q)**2-bb**2,0,None))/o['a']),i) for q in(.96,1.04)])); print(o)
