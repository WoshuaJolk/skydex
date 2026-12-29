import pandas as pd,numpy as np,requests; from kep import radec,GM; from orb import elements
F='pdes,epoch,e,a,q,i,om,w,tp,ma,n,H,condition_code,first_obs,data_arc,sigma_e,sigma_q,sigma_i,sigma_om,sigma_w,sigma_tp,sigma_n,sigma_ma,sigma_a'
r=requests.get('https://ssd-api.jpl.nasa.gov/sbdb_query.api',params={'fields':F,'sb-group':'neo'},timeout=110).json(); N=pd.DataFrame(r['data'],columns=r['fields']); 
for k in N.columns: 
    if k not in('pdes','first_obs','condition_code'): N[k]=pd.to_numeric(N[k],errors='coerce')
print(len(N),'with errors',N.sigma_q.notna().sum()); o=pd.read_pickle('final19.pkl').reset_index(drop=True); f=pd.read_pickle('fast4.pkl'); wrap=lambda x:(x+180)%360-180; tot=0; out=[]
for k,s in o.iterrows():
    E=pd.DataFrame([elements(np.array(y)) for y in s.Y]); el=elements(np.array(s.y)); m=dict(q=el['q'],e=el['e'],i=el['i'],om=el['om'],w=el['w'])
    X=np.c_[E.q-m['q'],E.e-m['e'],E.i-m['i'],wrap(E.om-m['om']),wrap(E.w-m['w'])]; Cm=X.T@X/len(X)
    d=np.c_[N.q-m['q'],N.e-m['e'],N.i-m['i'],wrap(N.om-m['om']),wrap(N.w-m['w'])]; fl=np.array([.01,.01,.3,1.,1.]); si=max(np.sin(np.radians(m['i'])),.02)
    fl[3]=fl[4]=max(1.,.3/ si); base=Cm+np.diag(fl**2); 
    # node and perihelion trade off at low tilt: add an anticorrelated floor
    g=np.zeros(5); g[3],g[4]=1,-1; base=base+np.outer(g,g)*(.5/si)**2
    S=np.nan_to_num(np.c_[N.sigma_q,N.sigma_e,N.sigma_i,N.sigma_om,N.sigma_w].astype(float),nan=0.); c=np.full(len(N),1e9); pre=np.where((abs(d[:,0])<.3)&(abs(d[:,1])<.35)&(abs(d[:,2])<12)&(abs(N.H-s.H)<2.5))[0]
    for j in pre:
        V=base+np.diag(S[j]**2); c[j]=d[j]@np.linalg.solve(V,d[j])
    ok=np.where(c<20.5)[0]  # 99.9% for 5 numbers
    t=f[f.obj==s.obj].sort_values('t').iloc[0]
    for j in ok:
        n=N.iloc[j]; dt=t.t+2400000.5-n.epoch; M=(n.ma+n.n*dt); a=el['a']; r0=np.linalg.norm(s.y[:3]); cE=(1-r0/a)/el['e']; sE=np.dot(s.y[:3],s.y[3:])/(el['e']*np.sqrt(GM*a)); x=np.arctan2(sE,cE); M0=np.degrees(x-el['e']*np.sin(x)); sM=np.hypot(np.nan_to_num(n.sigma_ma,nan=1),np.nan_to_num(n.sigma_n,nan=.01)*abs(dt)); dM=wrap(M-M0)
        out.append((f'NE{k+1:02d}',n.pdes,n.first_obs,'arc',n.data_arc,'code',n.condition_code,'chi2',round(c[j],1),'H',n.H,'mine',round(s.H,1),'phase off',round(dM,1),'error',round(sM,2),'POSSIBLE' if abs(dM)<4*sM+3 else 'excluded'))
P=[r for r in out if r[-1]=='POSSIBLE']; print('similar orbits within errors',len(out),'| also possible in phase',len(P)); 
for r in P: print(*r)
print('--- excluded, recent'); 
for r in out:
    if r[-1]!='POSSIBLE' and str(r[2])>'2025-06': print(*r)
L=pd.DataFrame([dict(label=r[0],asteroid=r[1],first_seen=r[2],days_seen=0 if pd.isna(r[4]) else r[4],H_known=r[10],H_here=r[12]) for r in P]); L.to_csv('lost-asteroids.csv',index=False); print('SUMMARY pairs',len(L),'asteroids',L.asteroid.nunique(),'objects touched',L.label.nunique(),'longest days',L.days_seen.max(),'first seen',L.first_seen.min(),L.first_seen.max(),'untouched',[f'NE{k:02d}' for k in range(1,20) if f'NE{k:02d}' not in set(L.label)])
