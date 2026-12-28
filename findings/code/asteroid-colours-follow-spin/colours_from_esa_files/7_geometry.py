"""Own geometry from ESA columns; per-visit table for all asteroids of groups A+B. Writes data/visits.npz (all bodies) and prints checks."""
import duckdb,numpy as np
import os; T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
c=duckdb.connect(); c.execute("set threads=1; set memory_limit='700MB'")
D=c.execute(f"""select c.sid,c.tid,c.epoch,c.fov::int fov,c."row"::int cr,c.g,c.bg,c.rg,c.bce,c.rce,c.bad,c.ra,c."dec" de,c.x,c.yg y,c.z,c.dist,c.y1,c.y2,c.y3,c.e1,c.e2,c.e3,c.y1a,c.y2a,c.y3a,s.num,s.nm,s.grp,s.lam,s.bet,s.p,s.jd0,s.phi0
 from '{T}data/cal.parquet' c join '{T}data/spins.parquet' s using(sid) where s.grp in ('A','B') order by s.num,c.epoch""").fetchnumpy()
D={k:(np.ma.filled(v.astype(float),np.nan) if np.ma.isMaskedArray(v) and v.dtype.kind=='f' else np.ma.filled(v) if np.ma.isMaskedArray(v) else v) for k,v in D.items()}
ob=np.radians(23.4392911); LT=499.004784/86400
a,d=np.radians(D['ra']),np.radians(D['de']); u=np.stack([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]) # Gaia->asteroid
G=np.stack([D['x'],D['y'],D['z']]); A=G+D['dist']*u; rh=np.linalg.norm(A,axis=0); toS=-A/rh; toG=-u
b=toS+toG; b/=np.linalg.norm(b,axis=0); ph=np.degrees(np.arccos(np.clip((toS*toG).sum(0),-1,1)))
def ecl(v): return np.stack([v[0],np.cos(ob)*v[1]+np.sin(ob)*v[2],-np.sin(ob)*v[1]+np.cos(ob)*v[2]])
e=ecl(b); l,q=np.radians(D['lam']),np.radians(90-D['bet'])
x=np.cos(l)*e[0]+np.sin(l)*e[1]; y=-np.sin(l)*e[0]+np.cos(l)*e[1]; z=e[2]; X=np.cos(q)*x-np.sin(q)*z; Z=np.sin(q)*x+np.cos(q)*z
t=2455197.5+D['epoch']-LT*D['dist']; f0=24/D['p']; lon=(np.degrees(np.arctan2(y,X))-D['phi0']-360*((t-D['jd0'])*f0))%360; lat=np.degrees(np.arcsin(np.clip(Z,-1,1)))
print('rows',len(t),'bodies',len(np.unique(D['num'])),'gaia dist from sun',np.nanmin(np.linalg.norm(G,axis=0)),np.nanmax(np.linalg.norm(G,axis=0)),'phase',np.nanpercentile(ph,[0,50,100]))
np.savez(T+'data/visits.npz',t=t,lon=lon,lat=lat,ph=ph,rh=rh,**{k:D[k] for k in ('sid','num','nm','grp','fov','cr','g','bg','rg','bce','rce','bad','dist','p','lam','bet','jd0','phi0','y1','y2','y3','e1','e2','e3','y1a','y2a','y3a','tid','epoch')})
