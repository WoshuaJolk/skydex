from mpcb import *; from kep import radec; import concurrent.futures as cf,json,requests,pickle
f=pd.read_pickle('fast4.pkl'); o=pd.read_pickle('final19.pkl').reset_index(drop=True); lab={r.obj:f'NE{k+1:02d}' for k,r in o.iterrows()}
F='pdes,name,epoch,e,a,q,i,om,w,tp,H,condition_code,first_obs,data_arc'; N=requests.get('https://ssd-api.jpl.nasa.gov/sbdb_query.api',params={'fields':F,'sb-group':'neo'},timeout=100).json(); N=pd.DataFrame(N['data'],columns=N['fields'])
for k in ['epoch','e','a','q','i','om','w','tp','H']: N[k]=pd.to_numeric(N[k],errors='coerce')
N=N.dropna(subset=['e','q','tp','i','om','w']).reset_index(drop=True); N.to_pickle('neo_today.pkl'); print('NASA near-Earth list today',len(N),'newest first sighting',N.first_obs.max())
L=pd.read_csv('single-night-leads.csv',index_col=0); s=f[f.obj.isin(o.obj)|f.index.isin(L.index)].copy(); s['lab']=[lab.get(x,f'lead {i}') for i,x in zip(s.index,s.obj)]; print(len(s),'tracks incl. leads',len(L))
# recent controls: near-Earth asteroids first seen within 40 d before/after each night, observed near their orbit epoch
B=[]; ctl={}
for n,g in s.groupby('night'):
    m=n+1.2; t=pd.Timestamp('1858-11-17')+pd.Timedelta(days=m); fo=pd.to_datetime(N.first_obs,errors='coerce'); a,b,D=radec(N,m); c=N[(abs((fo-t).dt.days)<6)&(abs(N.epoch-2400000.5-m)<8)].head(400); 
    c=c.assign(ra=a[c.index],dec=b[c.index],D=D[c.index]).sort_values('first_obs').iloc[::max(1,len(c)//2)].head(2)
    a2,b2,_=radec(N.loc[c.index],m+.01)
    q=pd.DataFrame([dict(night=n,t=m,ra=r.ra,dec=r.dec,vx=((a2[j]-r.ra+180)%360-180)*np.cos(np.radians(r.dec))*100,vy=(b2[j]-r.dec)*100,mag=21.,lab='CONTROL '+r.pdes) for j,(_,r) in enumerate(c.iterrows())]); q.index=[90000+len(ctl)+j for j in range(len(q))]; ctl.update(dict(zip(q.index,c.pdes)))
    q['rate']=np.hypot(q.vx,q.vy)
    for k in range(0,len(g),9): B.append(pd.concat([g.iloc[k:k+9],q]))
def g(b):
    for k in range(3):
        try:
            r=parse(batch(b))
            if all(i in r for i in b.index): return b,r
        except Exception as e: print(str(e)[:80])
        time.sleep(3)
    return b,None
with cf.ThreadPoolExecutor(3) as ex: R=list(ex.map(g,B))
pickle.dump(R,open('recheck2.pkl','wb'))
for b,r in R:
    print('night',b.night.iloc[0],'NO ANSWER' if r is None else '')
    if r is None: continue
    for i,t in b.iterrows():
        m=sorted([a for a in r[i] if np.hypot(a[1],a[2])<12 and np.hypot(a[3]-t.vx*150,a[4]-t.vy*150)<.3*t.rate*150+6],key=lambda a:np.hypot(a[1],a[2]))
        if i>=90000 or m: print('   ',t.lab,'rows',len(r[i]),'->',[(a[0],round(float(np.hypot(a[1],a[2])),1)) for a in m[:2]] or 'not found')
done=[i for b,r in R if r for i in b.index if i<90000]; print('tracks answered',len(done),'of',len(s))
