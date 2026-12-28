"""Recomputes the numbers of the page from the tables in this folder. Run: uv run --with numpy,pandas python measure.py   (about a minute)
Rise = quiet median minus magnitude (positive = brighter). ZTF and ASAS-SN: one median per night, quiet level per field (or camera). MJD everywhere."""
import os,numpy as np,pandas as pd
from datetime import date,timedelta
rng=np.random.default_rng(1); D=lambda m:(date(1858,11,17)+timedelta(int(m))).isoformat()
S=pd.read_csv('stars.csv').set_index('star'); G=pd.read_csv('gaia_visits.csv'); G=G[(G.clean==1)&(G.eG<.05)]
Z=pd.concat([pd.read_csv('ztf_points_1.csv'),pd.read_csv('ztf_points_2.csv')]); N=pd.read_csv('asassn_nights.csv')
MID=dict(A=58710,B=58760,C=58700,D=58710,E=58430,F=58460,G=58730,H=57500,I=57375,X=57230)   # rough middle of each spell, read off the plot; only used to set the quiet level
quiet=lambda t,c:(t<c-300)|(t>c+450)
rob=lambda x:1.4826*np.median(np.abs(x-np.median(x)))
def ztf(s,b):
    z=Z[(Z.star==s)&(Z.band==b)]; c=MID[s]; m=z[quiet(z.mjd,c)].groupby('field').mag.agg(['median','size']); m=m[m['size']>=(10 if s=='E' else 20)]['median']
    z=z[z.field.isin(m.index)]; return (z.field.map(m).astype(float)-z.mag).groupby(np.floor(z.mjd)).median()
def asas(s,b):
    z=N[(N.star==s)&(N.band==b)]; c=MID[s]; m=z[quiet(z.night_mjd,c)].groupby('camera').relative_mag.agg(['median','size']); m=m[m['size']>=20]['median']
    z=z[z.camera.isin(m.index)]; return (z.camera.map(m).astype(float)-z.relative_mag).groupby(z.night_mjd).median() if len(z) else pd.Series(dtype=float)
R=[]; X={}
print('1. STRONGEST 100 DAYS (highest mean rise of the red nights; ZTF r, for H, I, X ASAS-SN V), against every other 100 days more than 150 d before or 300 d after')
for s in S.index:
    a=G[G.star==s].copy(); a['rise']=a.G[quiet(a.mjd,MID[s])].median()-a.G; r,g=(ztf(s,'r'),ztf(s,'g')) if s in 'ABCDEFG' else (asas(s,'V'),asas(s,'g'))
    mn=8 if s in 'ABCDEGHIX' else 6; W=[]
    for t in np.arange(np.floor(r.index.min()),r.index.max()-50,5):
        i=(r.index>=t)&(r.index<t+100)
        if i.sum()>=mn: W.append((r[i].mean(),t,int(i.sum())))
    b=max(w for w in W if abs(w[1]+50-MID[s])<200); t0=b[1]; oth=max(w for w in W if w[1]+100<t0-150 or w[1]>t0+400); assert b==max(W)
    inn=lambda x:x[(x.index>=t0)&(x.index<t0+100)]; far=lambda x:x[(x.index<t0-200)|(x.index>t0+400)]; ga=a[(a.mjd>=t0-50)&(a.mjd<t0+150)]; gq=a[(a.mjd<t0-200)|(a.mjd>t0+400)]
    X[s]=(a,r,g,t0); R.append(dict(star=s,gaia_dr4=S.gaia_dr4[s],start=D(t0),end=D(t0+99),start_mjd=t0,red_nights=b[2],red_rise=b[0],red_next_best=oth[0],red_sd_in=inn(r).std(),red_sd_out=far(r).std(),green_nights=len(inn(g)) if s in 'ABCDEFG' else 0,green_rise=inn(g).mean() if s in 'ABCDEFG' else np.nan,green_sd_in=inn(g).std() if s in 'ABCDEFG' else np.nan,green_sd_out=far(g).std() if s in 'ABCDEFG' else np.nan,gaia_visits=len(ga),gaia_rise=ga.rise.mean(),gaia_highest=ga.rise.max(),gaia_sd_in=ga.rise.std(),gaia_sd_out=gq.rise.std(),gaia_quiet_robust_sd=rob(gq.rise),gaia_quiet_highest=gq.rise.max()))
R=pd.DataFrame(R); R.round(4).to_csv('results.csv',index=False); pd.set_option('display.width',250); pd.set_option('display.max_columns',40); print(R.drop(columns=['gaia_dr4']).round(3).to_string(index=False))
for b in 'rg':
    x=ztf('H',b); w=max((x[(x.index>=t)&(x.index<t+100)].mean(),t) for t in np.arange(x.index.min(),x.index.max()-50,5) if ((x.index>=t)&(x.index<t+100)).sum()>=8); print('   star H in ZTF',b,'after its spell,',D(x.index.min()),'to',D(x.index.max()),len(x),'nights: highest 100-day mean',round(w[0],4))
print('\n2. LENGTH: 30-day steps in which G, r or g is raised by more than 0.012 mag and 3.5 standard errors, running on from the middle, one step may be missing')
for s in 'ABCDEFG':
    a,r,g,t0=X[s]; c=MID[s]; el=set()
    for x in (pd.Series(a.rise.values,index=a.mjd.values),r,g):
        sd=max(rob(x[quiet(x.index,c)]),.004); j=np.floor((x.index-c+15)/30).astype(int)
        for k in np.unique(j):
            v=x[j==k]
            if len(v)>=2 and v.mean()>max(.012,3.5*sd/len(v)**.5): el.add(int(k))
    run=[0]
    for st in (1,-1):
        k=gap=0
        while gap<2:
            k+=st; gap=0 if k in el else gap+1
            if not gap: run.append(k)
    print('  ',s,D(c-15+30*min(run)),'to',D(c+15+30*max(run)),30*(max(run)-min(run)+1),'d')
print('\n3. COLOUR: green rise / red rise on nights with both, in the strongest 100 days (E, F: 200 days), 68% range from 2,000 resamplings')
for s in 'ABCDEFG':
    a,r,g,t0=X[s]; e=pd.concat([r.rename('r'),g.rename('g')],axis=1).dropna(); lo,hi=(t0-50,t0+200) if s in 'EF' else (t0,t0+100); e=e[(e.index>=lo)&(e.index<hi)].values; b=[(lambda q:q[:,1].mean()/q[:,0].mean())(e[rng.integers(0,len(e),len(e))]) for _ in range(2000)]
    print('  ',s,len(e),'nights',round(e[:,1].mean()/e[:,0].mean(),2),np.percentile(b,[16,84]).round(2))
print('\n4. FAST CHANGES: Gaia visits 2.4 to 8.4 hours apart, root-mean-square difference in the spell (200 d) and in quiet years')
for s in S.index:
    a,r,g,t0=X[s]
    def pairs(q):
        t,y=q.mjd.values,q.rise.values; i,j=np.triu_indices(len(t),1); k=(t[j]-t[i]>.1)&(t[j]-t[i]<.35); return np.abs(y[j]-y[i])[k]
    p,q=pairs(a[(a.mjd>=t0-50)&(a.mjd<t0+150)]),pairs(a[(a.mjd<t0-200)|(a.mjd>t0+400)]); print('  ',s,f'in {np.sqrt((p**2).mean()):.3f} ({len(p)} pairs, largest {p.max():.3f}), quiet {np.sqrt((q**2).mean()):.3f} ({len(q)}), ratio {np.sqrt((p**2).mean()/(q**2).mean()):.1f}')
print('\n5. STAR A: one wave fitted to each data set, MJD 58675 to 58760; score = n ln(residual/variance), lower is better')
T=pd.read_csv('tess_star_A.csv'); fq=np.arange(.12,3.2,.001); fl=lambda d:10**(.4*d)-1; a=X['A'][0]; Q={'TESS, first reduction':T[['mjd','first']].dropna().values,'TESS, second reduction':T[['mjd','second']].dropna().values}
for b in 'rg':
    z=Z[(Z.star=='A')&(Z.band==b)&(Z.field==591)]; m=z.mag[quiet(z.mjd,58710)].median(); i=z.mjd.between(58675,58760); Q['ZTF '+b]=np.c_[z.mjd[i],fl(m-z.mag[i])]; Q['after '+b]=np.c_[z.mjd[z.mjd>59160],fl(m-z.mag[z.mjd>59160])]
i=a.mjd.between(58675,58760); Q['Gaia G']=np.c_[a.mjd[i],fl(a.rise[i])]
def fit(t,y,f): w=2*np.pi*f*(t-58700); A=np.c_[np.ones(len(t)),np.cos(w),np.sin(w)]; c=np.linalg.lstsq(A,y,rcond=None)[0]; return ((y-A@c)**2).sum(),c
def score(t,y): v=((y-y.mean())**2).sum(); return np.array([len(t)*np.log(fit(t,y,f)[0]/v) for f in fq])
P={}
for k in ('TESS, first reduction','TESS, second reduction','ZTF r','ZTF g','Gaia G'):
    t,y=Q[k].T; P[k]=score(t,y); c=fit(t,y,1/1.2605)[1]; print('  ',f'{k:24s} n {len(t):4d} best period {1/fq[np.argmin(P[k])]:.3f} d (score {P[k].min():.1f}); at 1.2605 d: half-height {np.hypot(c[1],c[2]):.3f}, mean {c[0]:.3f}, time of maximum {(np.arctan2(c[2],c[1])/2/np.pi)%1:.2f} of a turn after MJD 58700')
K=['ZTF r','ZTF g','Gaia G']; tot=sum(P[k] for k in K); print('   ZTF and Gaia together, without TESS: best',round(1/fq[np.argmin(tot)],3),'d, score',round(tot.min(),1)); u=np.unique(np.concatenate([np.floor(Q[k][:,0]) for k in K])); nul=[]; keep=fq; fq=fq[::2]
for _ in range(100): p=dict(zip(u,rng.permutation(u))); nul.append(min(sum(score(np.array([p[n] for n in np.floor(Q[k][:,0])])+Q[k][:,0]%1,Q[k][:,1]) for k in K)))
print('   same with the nights in random order, 100 times: median',round(np.median(nul),1),'lowest',round(min(nul),1))
for b in 'rg': t,y=Q['after '+b].T; print('   later years, ZTF',b,len(t),'points: largest half-height within 2% of 1.2605 d',round(max(np.hypot(*fit(t,y,f)[1][1:]) for f in np.arange(.98/1.2605,1.02/1.2605,1e-4)),4))
print('\n6. TEMPERATURES (Gaia GSP-Phot)'); q=S.loc[list('ABCDEFGHI')]; print('   the nine:',q.teff_gspphot.min(),'to',q.teff_gspphot.max(),'K, median',q.teff_gspphot.median())
p=S.loc[list('BCHI')]; print('   absolute G magnitude of the four with parallax errors under 5%:',(p.G+5*np.log10(p.parallax/100)-p.ag_gspphot).round(2).to_dict())
F=lambda t:t.between(6850,8000); c=pd.read_csv('steady_stars_matched.csv'); c=c[c.matched_to!='J']; print('   steady stars matched in brightness and distance from the Milky Way plane: in 6,850-8,000 K',F(c.teff_gspphot).sum(),'of',len(c),round(F(c.teff_gspphot).mean(),3),'median',round(c.teff_gspphot.median()))
c=pd.read_csv('candidates_judged_by_ztf.csv'); o=c.passes; print('   Gaia candidates that ZTF can judge in both colours:',len(c),'pass',o.sum(),'of these in the range',F(c.teff_gspphot)[o].sum(),'; not passing',(~o).sum(),'in the range',F(c.teff_gspphot)[~o].sum())
print('\n7. WEAKER RISES outside the main spell (more than 150 d before or 300 d after the strongest 100 days): nights or Gaia visits above 5 times the quiet scatter')
for s in 'ABCDEFGHI':
    a,r,g,t0=X[s]; o=[]
    v=a.assign(k=np.floor(a.mjd)).groupby('k').rise.mean(); 
    for n,x in (('Gaia',v),('r',r),('g',g)):
        sd=max(rob(x[quiet(x.index,MID[s])]),.004); y=x[(x.index<t0-150)|(x.index>t0+400)]; y=y[y>5*sd]; o.append(f"{n}: "+', '.join(f'{D(k)} +{q:.2f}' for k,q in y.items())[:230])
    print('  ',s,' | '.join(o))
for s,lo,hi in (('A',57826,57854),('H',57080,57081)): v=X[s][0]; v=v[v.mjd.between(lo,hi)]; print('   early Gaia visits of',s+':',', '.join(f'{D(k)} {q:+.3f}' for k,q in zip(v.mjd,v.rise)))
for s in 'EF': print('   first ZTF red night of',s+':',D(X[s][1].index.min()),'; strongest 100 days from',D(X[s][3]))
print('\n8. COMPARISON STARS')
for f,k in (('gaia_comparison.csv',2),('ztf_comparison.csv',1.5)):
    if not os.path.exists(f): continue
    c=pd.read_csv(f); c=c[c.star!='X']; y=c[c.kind!='target']; key=['star','band'] if 'band' in c else ['star']; t=c[c.kind=='target'].groupby(key).rise.mean().rename('target_rise'); y=y.merge(t,on=key); h=y.rise>y.target_rise/2; print('  ',f,len(y),'light curves; rise at least half the target\'s:',h.sum(),'; and scatter at least',k,'times the quiet one:',(h&(y.sd_in>k*y.sd_out)).sum(),'; median rise',round(y.rise.median(),4))
print('\n9. FIRM OR WEAKER. Firm = in ZTF red AND green light at least 20 nights before, in and after the strongest 100 days, mean rise at least twice that of any other 100 days (8 or more nights), and in Gaia fast changes (part 4) at least 3 times the quiet ones')
for s in 'ABCDEFGHI':
    a,r,g,t0=X[s]; o=[]; ok=s in 'ABCDEFG'
    for n,x in ((('red',r),('green',g)) if s in 'ABCDEFG' else (('V',r),)):
        t=x.index; i=(t>=t0)&(t<t0+100); k=(int((t<t0-150).sum()),int(i.sum()),int((t>t0+400).sum())); m=x[i].mean(); W=[x[(t>=q)&(t<q+100)].mean() for q in np.arange(np.floor(t.min()),t.max()-50,5) if ((t>=q)&(t<q+100)).sum()>=8 and (q+100<t0-150 or q>t0+400)]; f=m/max(W); ok&=min(k)>=20 and f>=2
        o.append(f'{n}: nights before/in/after {k[0]}/{k[1]}/{k[2]}, rise {m:.3f} = {m/(x[i].std()/k[1]**.5):.1f} times its error and {f:.1f} times the next best')
    P=[]
    for q in (a[(a.mjd>=t0-50)&(a.mjd<t0+150)],a[(a.mjd<t0-200)|(a.mjd>t0+400)]): t,y=q.mjd.values,q.rise.values; i,j=np.triu_indices(len(t),1); k=(t[j]-t[i]>.1)&(t[j]-t[i]<.35); P.append(np.sqrt(((y[j]-y[i])[k]**2).mean()))
    ok&=P[0]/P[1]>=3; print('  ',s,'FIRM  ' if ok else 'weaker',' | '.join(o),f'| Gaia fast changes {P[0]/P[1]:.1f} times quiet')
print('   star E, red nights from 2020 on:',', '.join(f'{D(k)} {v:+.2f}' for k,v in X['E'][1].items() if k>58849)); print('   star E, green nights from 2020 to 2022:',', '.join(f'{D(k)} {v:+.2f}' for k,v in X['E'][2].items() if 58849<k<59945),'; first green night',D(X['E'][2].index.min()))
print('\n10. MICROLENSING: best curve of a single lens (one shape for all data of a star, strength free in each colour), and the scatter it leaves in the spell, in units of the quiet scatter')
A=lambda t,p:(lambda u:(u*u+2)/(u*np.sqrt(u*u+4))-1)(np.sqrt(p[2]**2+((t-p[0])/p[1])**2))
for s in 'ABCDEFGHI':
    a,r,g,t0=X[s]; L=[]
    for n,x in (('Gaia',pd.Series(a.rise.values,index=a.mjd.values)),)+((('red',r),('green',g)) if s in 'ABCDEFG' else (('V',r),)):
        t=x.index.values+(0 if n=='Gaia' else .35); f=fl(x.values); q=quiet(t,MID[s]); L.append((n,t,f-f[q].mean(),q,max(rob(f[q]),.003),(t>=t0-50)&(t<t0+150) if n=='Gaia' else (t>=t0)&(t<t0+101)))
    def left(p):
        o=[]
        for n,t,f,q,e,i in L: m=A(t,p); m=m-m[q].mean(); o.append(f-max(0,(m*f).sum()/(m*m).sum())*m)
        return sum((d*d).sum()/l[4]**2 for d,l in zip(o,L)),o
    p=min(((left((c,w,u))[0],(c,w,u)) for c in np.arange(t0-60,t0+165,5.) for w in np.geomspace(5,400,16) for u in np.geomspace(.01,2,12)))[1]; o=left(p)[1]
    print('  ',s,f'peak {D(p[0])}, time scale {p[1]:.0f} d:',', '.join(f'{l[0]} {d[l[5]].std()/l[4]:.1f}' for l,d in zip(L,o)))
