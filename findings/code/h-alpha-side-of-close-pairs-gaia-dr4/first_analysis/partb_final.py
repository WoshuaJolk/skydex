"""Part B result: which star of each close pair carries the H-alpha line.  partb_final.py LSF_ALL.csv LSFBP.csv -> dl/partb_result.csv"""
import sys,pandas as pd,numpy as np,duckdb
from math import comb
d=pd.read_csv(sys.argv[1],dtype={'id':str}); d=d[d.z.notna()].copy(); bp=pd.read_csv(sys.argv[2],dtype={'id':str})[['id','b','sb','z']].rename(columns=dict(b='b_bp',sb='sb_bp',z='z_bp')); d=d.merge(bp,on='id',how='left'); d['source_id']=d.id.astype('int64')
c=duckdb.connect(); c.execute("SET memory_limit='500MB'; SET threads=1"); c.register('d',d[['source_id']]); m=c.sql("select d.source_id,p.f,p.mirror_dchi2_win*p.n_win mirror,p.warn,p.cls,p.e_f,p.parallax from d join 'dl/pairs/gaia_pairs.parquet' p using(source_id)").df(); d=d.merge(m,on='source_id'); em=d.group.str.contains('emis'); C,E=d[~em],d[em]
print('control pairs %d: along the pair beyond 4 sigma %d (%.1f%%), turned %d'%(len(C),(abs(C.z)>4).sum(),100*(abs(C.z)>4).mean(),(abs(C.z2)>4).sum())); bm=abs(C.b[abs(C.z)>4]).max(); print('emission pairs %d: toward the brighter star %d, toward the fainter %d, turned %d'%(len(E),(E.z<-4).sum(),(E.z>4).sum(),(abs(E.z2)>4).sum())); print('largest |b| of a control pair beyond 4 sigma %.4f'%bm)
G=E[(abs(E.z)>4)&(abs(E.z2)<4)&(abs(E.b)>bm)].copy(); print('single claims (|b| above that, turned pair clean): %d; brighter %d, fainter %d'%(len(G),(G.b<0).sum(),(G.b>0).sum()))
for lo,nm in ((100,'sure'),(25,'probable')):
    g=G[(G.mirror>lo)&(G.f>.5)]; k=(g.b>0).sum(); n=len(g); print('orientation chi2 over %d (%s), f over 0.5: brighter %d, fainter %d; chance of so few at 50:50 %.4f'%(lo,nm,n-k,k,sum(comb(n,i) for i in range(k+1))/2**n)); g=G[(G.mirror>lo)&(G.f<=.5)]; print('    f up to 0.5: brighter %d, fainter %d'%((g.b<0).sum(),(g.b>0).sum()))
# physical consistency: b = q0 (1-q0) (H2-H1); if only the brighter star glows, H1-H2 grows with Gaia's own line width
G['dH']=G.b/(G.q0*(1-G.q0)); s=G[(G.f<.5)&(G.b<0)&(G.cls=='pair')]; from scipy.stats import spearmanr
r,p=spearmanr(-s.ew/(1-s.q0),-s.dH); k=np.median(-s.dH/(-s.ew/(1-s.q0))); print('H1-H2 against the line width of the pair: %d pairs, Spearman %.2f, p %.1e'%(len(s),r,p)); A=np.c_[-s.ew/(1-s.q0),np.ones(len(s))]; w=1/np.hypot(s.sb/(s.q0*(1-s.q0)),.03); co=np.linalg.lstsq(A*w.values[:,None],-s.dH*w,rcond=None)[0]; print('   line height difference = %.3f x width(nm) + %.3f'%tuple(co))
kk,h0=co; G['Hnet']=kk*-G.ew-0; G['H_bright']=G.Hnet-G.q0*G.dH; G['H_faint']=G.Hnet+(1-G.q0)*G.dH
G['who']=np.where(G.b<0,'brighter','fainter'); G.sort_values('z').to_csv('dl/partb_result.csv',index=False)
print(G[G.b>0][['id','g','bp_rp','rho','f','mirror','ew','b','sb','z','z2','b_bp','sb_bp','H_bright','H_faint','p','pb','c_time','c_tel']].round(4).to_string())
for t in ('c_time','c_tel'): print(t,'over 11.8 among claims:',(G[t]>11.8).sum(),'of',len(G))
print('BP offset along the pair: controls positive %d of %d; the fainter-star pairs positive %d of %d, mean z %.2f against %.2f in the controls'%((C.b_bp>0).sum(),C.b_bp.notna().sum(),(G[G.b>0].b_bp>0).sum(),(G.b>0).sum(),G[G.b>0].z_bp.mean(),C.z_bp.mean()))
