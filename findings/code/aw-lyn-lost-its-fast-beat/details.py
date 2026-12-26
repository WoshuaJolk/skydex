"""Closer looks at AW Lyn. Writes details.csv (about a minute). Run: uv run --with numpy python details.py
shape  : dates the change. The one-beat curve of 2022.6-2025.4 (its own period, 12 waves) is laid over short stretches of 2021, free in size, phase and zero point;
         rms = what is left. Small: the star already had one beat. Large: it did not follow that curve yet
spring : both beats in ZTF from 30 March to 15 June 2021, periods held; the error comes from 200 repeats with the nights drawn at random (with replacement)
strict : the ZTF seasons after the change with 10 overtones of the slow beat (its wave has a sharp peak) and the fast period held near its old value
green  : the same seasons as in seasons.csv, ZTF green data alone
step   : ATLAS, last five nights (18 to 22 December 2026) against the later curve, free in size and phase, without and with a constant offset
limit  : how strong a fast beat could hide in the ATLAS data of autumn 2026: share of 40 planted ones that is found, with and without those five nights
split  : Gaia DR4 3086232798760817024 in ATLAS, autumn 2025 and January to June 2026 fitted apart
search : TESS, one sine at any frequency from 0.6 to 12 per day after the slow beat and its overtones are taken out; the strongest one away from multiples of the slow beat"""
import csv,os,sys,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import measure as M; from beats import fit,wrong,seasons,yr,solve
O=[]; keys='test,survey,start,end,points,slow_swing,slow_err,fast_swing,fast_err,wrong_99,fast_over_slow,note'.split(',')
def put(test,sv,R,w,note=''):
    O.append(dict(zip(keys,(test,sv,f"{R['t0']:.2f}",f"{R['t1']:.2f}",R['n'],f"{R['slow']:.3f}",f"{R['eslow']:.3f}",f"{R['fast']:.3f}",f"{R['efast']:.3f}",f"{w[1]:.3f}",f"{R['fast']/R['slow']:.3f}",note)))); print(*O[-1].values(),flush=True)
D=M.ztf('aw_lyn'); t,y,e,g=D; Y=yr(t)
j=(Y>=2021.24)&(Y<2021.46); k=dict(w0=.00005,w1=.00005,K=(6,1,True)); R=fit(t[j],y[j],e[j],g[j],.46444,.34486,**k); w=wrong(t[j],y[j],e[j],g[j],R); N=np.floor(t[j]); U=np.unique(N); rng=np.random.default_rng(3); B=[]
for _ in range(200): i=np.concatenate([np.flatnonzero(N==n) for n in rng.choice(U,len(U))]); r=solve(t[j][i]-t[j].mean(),y[j][i],e[j][i],g[j][i],1/R['P0'],1/R['P1'],6,1,True); q,ng=r[0],r[1]; B.append([2*np.hypot(q[ng],q[ng+1]),2*np.hypot(q[ng+12],q[ng+13])])
R['eslow'],R['efast']=np.std(B,0); put('spring','ZTF',R,w,f'MJD {t[j].min():.0f} to {t[j].max():.0f}, {len(U)} nights')
def curve(t,P,K=12): return np.array([h(2*np.pi*k*t/P) for k in range(1,K+1) for h in (np.cos,np.sin)]).T
def shape(sv,t,y,e,g,P=.464875):
    zero=lambda j: (g[j][:,None]==np.unique(g[j])).astype(float); Y=yr(t); j=(Y>2022.6)&(Y<2025.4); A=np.c_[zero(j),curve(t[j],P)]; ok=np.ones(j.sum(),bool)
    for _ in range(5): q=np.linalg.lstsq(A[ok]/e[j][ok,None],y[j][ok]/e[j][ok],rcond=1e-10)[0]; r=y[j]-A@q; ok=abs(r)<4*1.48*np.median(abs(r[ok]))
    z0=dict(zip(np.unique(g[j]),q)); q=q[zero(j).shape[1]:]; own=r[ok].std()
    j=t>=61392
    if sv=='ATLAS':   # the last five nights: is a constant enough?
        z=y[j]-np.array([z0[i] for i in g[j]]); n=[]
        for const in (0,1):
            b=[]
            for sh in np.arange(-.5,.5,.005): u=curve(t[j]-sh*P,P)@q; A=np.c_[u,np.ones(len(u))][:,:1+const]; c=np.linalg.lstsq(A/e[j][:,None],z/e[j],rcond=None)[0]; b.append((float(np.sqrt(np.mean((z-A@c)**2))),*c))
            n.append(min(b))
        O.append(dict(zip(keys,('step',sv,f'{yr(t[j]).min():.3f}',f'{yr(t[j]).max():.3f}',int(j.sum()),'','','','','','',f'MJD {t[j].min():.0f} to {t[j].max():.0f}: rms {n[0][0]:.0f} without an offset, {n[1][0]:.0f} with an offset of {n[1][2]:.0f} microjansky (size {n[1][1]:.2f} of the later curve)')))); print(*O[-1].values(),flush=True)
    for a,b in ((59303,59381),(59442,59466),(59466,59489),(59489,59506),(59506,59540),(59540,59640)):
        j=(t>=a)&(t<b)
        if j.sum()<12: continue
        best=None
        for sh in np.arange(0,1,.005):
            A=np.c_[zero(j),curve(t[j]-sh*P,P)@q]; c=np.linalg.lstsq(A/e[j][:,None],y[j]/e[j],rcond=1e-10)[0]; r=y[j]-A@c; v=float(np.sqrt(np.mean(r**2)))
            if best is None or v<best[0]: best=(v,c[-1])
        O.append(dict(zip(keys,('shape',sv,f'{yr(t[j]).min():.3f}',f'{yr(t[j]).max():.3f}',int(j.sum()),'','','','','','',f'MJD {t[j].min():.0f} to {t[j].max():.0f}: rms {best[0]:.3f}, size {best[1]:.2f} of the later curve; the later curve itself scatters by {own:.3f}')))); print(*O[-1].values(),flush=True)
shape('ZTF',*D); shape('ATLAS',*M.atlas('aw_lyn'))
se=seasons(t)
for s in np.unique(se):
    j=se==s
    if j.sum()<150 or Y[j].mean()<2021.6: continue
    q=(t[j],y[j],e[j],g[j]); R=fit(*q,.46487,.34486,w0=.0003,w1=.0003,K=(10,1,False)); put('strict','ZTF',R,wrong(*q,R))
r=M.rd('aw_lyn_ztf.csv'); band={(round(float(x['hmjd']),5),x['curve']):x['band'] for x in r}; k=np.array([band[(round(float(a),5),str(int(c)))]=='g' for a,c in zip(t,g)])
for s in np.unique(se):
    j=(se==s)&k
    if j.sum()<50: continue
    q=(t[j],y[j],e[j],g[j]); a=Y[j].mean()<2021.55; R=fit(*q,.46444 if a else .46487,.34486); put('green','ZTF',R,wrong(*q,R))
ta,ya,ea,ga=M.atlas('aw_lyn')
for end,extra in ((99999,''),(61392,' without the last five nights')):
    j=(yr(ta)>2026.55)&(ta<end); q=(ta[j],ya[j],ea[j],ga[j]); R=fit(*q,.46487,.34486,w0=.0003,w1=.0003); w=wrong(*q,R); rng=np.random.default_rng(7)
    for size in (100,125,140,155):
        got=[fit(q[0],q[1]+size/2*np.sin(2*np.pi*(q[0]/.34486+rng.random())),q[2],q[3],.46487,.34486,w0=.0003,w1=.0003)['fast'] for _ in range(40)]; put('limit','ATLAS',R,w,f'planted {size} microjansky: {np.mean(np.array(got)>w[1]):.2f} found{extra}')
tb,yb,eb,gb=M.atlas('gaia3086')
for a,b,lab in ((60888,61041,'autumn 2025'),(61041,61222,'January to June 2026')): j=(tb>=a)&(tb<b); q=(tb[j],yb[j],eb[j],gb[j]); R=fit(*q,.58943,.43855); put('split','ATLAS',R,wrong(*q,R),f'Gaia DR4 3086232798760817024, {lab}')
r_=M.rd('aw_lyn_tess.csv')
for s,P0 in (('47',.46487),('60',.46487)):
    r=[x for x in r_ if x['sector']==s]; T,Z,B=[np.array([float(x[c]) for x in r]) for c in ('bjd_minus_2457000','flux_e_per_s','sky_e_per_s_per_pixel')]; m=np.median(B); v=abs(B-m)<6*1.48*np.median(abs(B-m))+15; T,Z,B=T[v],Z[v],B[v]; N=[B-B.mean()]
    for q in np.split(np.arange(len(T)),np.flatnonzero(np.diff(T)>.7)+1):
        x=(T[q]-T[q].mean())/max(np.ptp(T[q])/2,.1)
        for p in range(3): c=np.zeros(len(T)); c[q]=x**p; N.append(c)
    A=np.array(N+[h(2*np.pi*i/P0*T) for i in range(1,11) for h in (np.cos,np.sin)]).T; ok=np.ones(len(T),bool)
    for _ in range(4): c=np.linalg.lstsq(A[ok],Z[ok],rcond=None)[0]; d=Z-A@c; ok=abs(d)<5*1.48*np.median(abs(d[ok]))
    slow=2*np.hypot(c[len(N)],c[len(N)+1]); F=np.arange(.6,12,.01); F=F[[min(abs(f-i/P0) for i in range(12))>.12 for f in F]]; S=[]
    for f in F: z=np.linalg.lstsq(np.c_[A[ok],np.cos(2*np.pi*f*T[ok]),np.sin(2*np.pi*f*T[ok])],Z[ok],rcond=None)[0]; S.append(2*np.hypot(z[-1],z[-2]))
    i=int(np.argmax(S)); d=yr(T+2457000-2400000.5); O.append(dict(zip(keys,('search','TESS',f'{d.min():.2f}',f'{d.max():.2f}',int(ok.sum()),f'{slow:.3f}','',f'{S[i]:.3f}','','',f'{S[i]/slow:.3f}',f'strongest elsewhere at {F[i]:.2f} per day')))); print(*O[-1].values(),flush=True)
with open(os.path.join(H,'details.csv'),'w',newline='') as f: w=csv.DictWriter(f,keys,lineterminator='\n'); w.writeheader(); w.writerows(O)
