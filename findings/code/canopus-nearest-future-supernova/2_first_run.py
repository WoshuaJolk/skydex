# joint simulation: when and where does each massive star explode?
from lib import *; import glob,sys; from tracks import sample; from path import distances,at; from scipy.spatial import cKDTree
rng=np.random.default_rng(11); N=1000
d=pd.read_csv('p2.csv'); g=pd.concat([pd.read_csv(f,dtype={'source_id':str}) for f in glob.glob('raw/q*.csv')]).drop_duplicates('source_id').reset_index(drop=True)
v=lambda r,x:np.stack([np.cos(np.radians(x))*np.cos(np.radians(r)),np.cos(np.radians(x))*np.sin(np.radians(r)),np.sin(np.radians(x))],-1)
L=cKDTree(v(g.ra.values,g.dec.values)).query_ball_point(v(d.r4.values,d.d4.values),2.5/206265); k=np.array([min(l,key=lambda i:g.phot_g_mean_mag[i]) if l else -1 for l in L]); 
for s in ('source_id','parallax','parallax_error','pmra','pmdec','pmra_error','pmdec_error','phot_g_mean_mag','ruwe','radial_velocity','radial_velocity_error'): d['g_'+s]=[g[s][i] if i>=0 else None for i in k]
for s in d.columns: 
    if s.startswith('g_') and s!='g_source_id': d[s]=pd.to_numeric(d[s])
d['eG']=np.hypot(d.g_parallax_error*np.maximum(d.g_ruwe.fillna(5),1),.02); good=d.g_parallax.notna()&(d.g_parallax/d.eG>5)&(d.eG<d.e_plx)&(d.g_phot_g_mean_mag>3.)
d['P']=np.where(good,d.g_parallax,d.plx); d['eP']=np.where(good,d.eG,d.e_plx); d['src']=np.where(good,'Gaia DR4','Hipparcos')
H=rd('hgca',['HIP','pmRAhg','pmDEhg','e_pmRAhg','e_pmDEhg','chi2']); d=d.merge(H,on='HIP',how='left'); lr=d.pmRAhg.notna()
d['A']=d.pmRAhg.where(lr,d.pm_ra); d['Bm']=d.pmDEhg.where(lr,d.pm_de); d['eA']=np.hypot(np.where(lr,d.e_pmRAhg,d.e_pm_ra),.1); d['eB']=np.hypot(np.where(lr,d.e_pmDEhg,d.e_pm_de),.1); d['pmsrc']=np.where(lr,'Hipparcos to Gaia','Hipparcos')
G=rd('gont',['HIP','RV','e_RV']).drop_duplicates('HIP').rename(columns={'RV':'RVg','e_RV':'e_RVg'}); d=d.merge(G[['HIP','RVg','e_RVg']],on='HIP',how='left')
d['V']=d.RVg.fillna(d.RVc).fillna(d.g_radial_velocity); d['eV']=np.hypot(d.e_RVg.where(d.RVg.notna(),d.e_RVc.where(d.RVc.notna(),d.g_radial_velocity_error)).fillna(3),2); d['norv']=d.V.isna()
from galaxy import TO_GAL; d['V']=d.V.fillna(pd.Series(-(v(d.ra.values,d.dec.values)@TO_GAL.T)@np.array([12.9,12.2,7.78]))); d.loc[d.norv,'eV']=12
d['lT']=np.log10(d['T']); d['eL']=.1; d['pub']=''
# published values for well-studied stars: distance (parallax), log temperature, log luminosity, speed
PUB={65474:dict(lT=4.403,eT=.012,lLa=4.31,eL=.05,V=0,eV=2,pub='Tkachenko 2016'),62434:dict(lT=4.431,eT=.012,lLa=4.41,eL=.05,pub='Cotton 2022'),30438:dict(lT=3.869,eT=.01,lLa=4.22,eL=.03,pub='Domiciano de Souza 2021'),
 80763:dict(lT=3.563,eT=.02,lLa=4.99,eL=.1,pub='Ohnaka 2013'),27989:dict(P=5.0,eP=.8,lT=3.556,eT=.012,lLa=5.05,eL=.1,V=21,eV=2,pub='Joyce 2020, Harper 2017'),18350:dict(V=1,eV=2),60718:dict(V=11.9,eV=3)}
d['lLa']=np.nan
for h,q in PUB.items():
    for a,b in q.items(): d.loc[d.HIP==h,a]=b
d=d[(d.P>.8)&(d.P/d.eP>3)].reset_index(drop=True); O=[]; TS=np.full((len(d),N),np.inf,np.float32); DS=np.full((len(d),N),np.inf,np.float32); MIN=[]
for i,r in enumerate(d.itertuples()):
    lL=r.lLa if r.lLa==r.lLa else -.4*(r.mb-5*np.log10(100/r.P)-4.73); eL=np.hypot(r.eL,0 if r.lLa==r.lLa else .87*r.eP/r.P)
    s=sample(r.lT,r.eT,lL,eL,N,rng)
    if s is None: O.append([lL]+[np.nan]*8); continue
    j=rng.permutation(N); M,rem=s[0][j],s[1][j]; sn=M>rng.normal(8.5,.4,N); psn=sn.mean()
    if psn<.02: O.append([lL,np.median(M),np.median(rem),psn]+[np.nan]*5); continue
    D=distances(np.full(N,r.ra),np.full(N,r.dec),np.maximum(rng.normal(r.P,r.eP,N),.3),rng.normal(r.A,r.eA,N),rng.normal(r.Bm,r.eB,N),rng.normal(r.V,r.eV,N),steps=int(min(rem[sn].max(),45)/.1)+2)
    x=at(D,np.minimum(rem,44)); TS[i,sn]=rem[sn]; DS[i,sn]=x[sn]; q=np.percentile(x[sn],[16,50,84]); O.append([lL,np.median(M[sn]),np.median(rem[sn]),psn,*q,(sn&(x<100)).mean(),(sn&(x<150)&(rem<10)).mean()])
d[['lL','M','rem','psn','d16','d50','d84','p100','p150_10']]=O; d['now']=1000/d.P; d.to_csv('stars.csv',index=False); np.savez('sim.npz',T=TS,D=DS)
