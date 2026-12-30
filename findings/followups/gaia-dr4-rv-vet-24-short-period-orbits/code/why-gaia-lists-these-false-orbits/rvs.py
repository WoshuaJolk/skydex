# Gaia's own speeds: slope; CORALIE speeds against the swing of the published orbit; Hipparcos-Gaia direction
import json,re,csv,numpy as np
from scan import N
d=json.load(open('dr4_24_epochs.json')); x=next(iter(d.values()))['pts']; print('pts',x[:2])
for i,nm in(('4735187463722707968','HIP 15255'),('31251045334952960','HIP 14614'),('2359289449102200192','HIP 4801'),('6610000744953155456','HIP 113161'),('1491634483976350720','TOI-1416')):
    if i not in d: print(nm,'no speeds'); continue
    a=np.array([[float(z) for z in (p.values() if isinstance(p,dict) else p)][:3] for p in d[i]['pts']]); t,v,e=a.T
    c=[]
    X=np.c_[np.ones(len(t)),(t-t.mean())/365.25]; s=e.copy()
    for _ in range(40):
        w=1/s; q=np.linalg.lstsq(X*w[:,None],v*w,rcond=None)[0]; ch=(((v-X@q)*w)**2).sum()/(len(t)-2)
        if ch<=1.02: break
        s=np.hypot(s,.05*np.median(e))
    C=np.linalg.inv((X*w[:,None]).T@(X*w[:,None])); print(nm,'n',len(t),'span d %.0f'%np.ptp(t),'slope %.0f+-%.0f m/s/yr'%(1e3*q[1],1e3*C[1,1]**.5),'median err %.0f m/s'%(1e3*np.median(e)))
def curve(P,e,w,tp,t):
    import orbit as O; E=O.kepler(2*np.pi*(((t-tp)/P)%1),e); nu=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2)); return np.cos(nu+w)+e*np.cos(w)
K={r['source_id']:float(r['two_k1_3sig_ms'])/2 for r in csv.DictReader(open('dr4_31_flagged.csv'))}; out=open('coralie.csv','w'); out.write('star,bjd,rv_ms,err_ms\n')
for i,nm in(('4879850208590379904','HD 31560'),('5038817840251308288','HD 9540')):
    a=[]
    for l in open('grd.txt'):
        if l.startswith(i) and 'CORALIE' in l and "'ESO QC CCF RV': '-11" not in l: a.append([float(re.search(k+r"': '([-0-9.]+)",l)[1]) for k in('ESO QC BJD','ESO QC CCF RV','ESO QC CCF RV ERROR')])
    a=np.array(a); t=a[:,0]; v=a[:,1]*1e3; e=a[:,2]*1e3; v=v-np.where(t<2454272,0,47.5); [out.write(f'{nm},{x:.4f},{y:.1f},{z:.1f}\n') for x,y,z in zip(t,v,e)]
    r=N[i]; P,ec=float(r['period']),float(r['eccentricity']); s=np.hypot(e,9); w=1/s; o=(t<2454272)*1.
    best=max((lambda X:(lambda q,C:abs(q[2])+3*C[2,2]**.5)(np.linalg.lstsq(X*w[:,None],v*w,rcond=None)[0],np.linalg.pinv((X*w[:,None]).T@(X*w[:,None]))))(np.c_[np.ones(len(t)),o,curve(p,ec,om,ph*p,t-2457936.875)]) for p in np.linspace(P-3*float(r['period_error']),P+3*float(r['period_error']),41) for ph in np.arange(0,1,1/18) for om in np.arange(0,2*np.pi,np.pi/4))
    print(nm,'CORALIE n',len(t),'scatter %.1f'%np.std(v),'range %.0f m/s'%np.ptp(v),'expected K %.0f m/s; largest K+3sigma allowed %.0f'%(K[i],best))
for nm,hg,g,eh,eg,cv in(('HIP 15255',(-38.775,-105.115),(-37.143,-105.995),(.026,.027),(.020,.023),(.187,-.126)),('HIP 113161',(193.458,-53.238),(193.045,-53.341),(.087,.063),(.020,.020),(-.022,-.014)),('HIP 4801',(71.577,-91.018),(71.462,-91.093),(.027,.018),(.035,.031),(-.010,.036))):
    D=np.array(g)-hg; print(nm,'Gaia minus long-term motion',np.round(D,3),'+-',np.round(np.hypot(eh,eg),3),'direction %.0f deg; Gaia curve direction %.0f deg'%(np.degrees(np.arctan2(*D))%360,np.degrees(np.arctan2(*cv))%360))
