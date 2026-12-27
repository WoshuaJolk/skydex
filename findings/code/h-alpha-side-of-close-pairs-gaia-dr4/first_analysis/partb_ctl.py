"""Control pairs for part B: the same kind of close pair (colour, brightness, separation, brightness ratio) but WITHOUT H-alpha emission in Gaia's own measurement.  -> dl/partb_ctl.csv, dl/b5_ctlpairs.csv
Greedy nearest match in (bp_rp/0.1, g/0.7, rho/25, log f/0.35), one control per emission pair with bp_rp < 1.7, taken from pairs absent from the emission lists."""
import duckdb,pandas as pd,numpy as np
c=duckdb.connect(); c.execute("SET memory_limit='600MB'; SET threads=1")
t=pd.read_csv('dl/partb.csv',dtype={'source_id':str}).drop_duplicates('source_id'); t=t[t.bp_rp<1.7]; ha=pd.concat([pd.read_csv(f,usecols=['source_id'],dtype=str) for f in ('dl/ha13_weak.csv','dl/ha13_hot.csv')]).source_id.unique()
p=c.sql("select source_id::varchar source_id,g,ruwe,bp_rp,rho,pa,dra,ddec,mu_ra,mu_dec,f,e_dra,e_ddec,e_rho,e_pa,e_f,q,cls,flag,warn,tref,n_tr,parallax,nss_type,nss_period,ra,dec from 'dl/pairs/gaia_pairs.parquet' where cls in ('pair','near_floor') and bp_rp<1.8 and f>0 and rho<260 and g>5").df()
p=p[~p.source_id.isin(ha)&~p.warn.fillna('').str.contains('dr4_secondary|near_neigh')]; X=lambda d:np.c_[d.bp_rp/.1,d.g/.7,d.rho/25,np.log(d.f.clip(.01))/.35]; A=X(t); B=X(p); used=np.zeros(len(p),bool); I=[]
for a in A: r=((B-a)**2).sum(1); r[used]=1e9; k=int(r.argmin()); used[k]=True; I.append((k,r[k]**.5))
d=p.iloc[[k for k,_ in I]].copy(); d['match']=t.source_id.values; d['mdist']=[x for _,x in I]; d['ew']=np.nan; d['eew']=np.nan; d.to_csv('dl/partb_ctl.csv',index=False); print(len(p),'candidates',len(d),'chosen; match distance median %.2f, 90%% %.2f'%(d.mdist.median(),d.mdist.quantile(.9))); open('dl/b5_ctlpairs.csv','w').write('source_id\n'+'\n'.join(sorted(d.source_id,key=int))+'\n')
