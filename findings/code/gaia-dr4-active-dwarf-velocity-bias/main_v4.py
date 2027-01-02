"""The single frozen run. Output: data/results_v4.json, data/cand_past.csv, data/cand_future.csv"""
import sys,json,pickle,csv,time; sys.path.insert(0,'code'); import numpy as np, analyse as A, young as Y, trace as T, search as S, clusters as C
def mc(r,c,sg,rng,scale,n=2000):
    f=lambda k:A.fl(r[k]); nm=['ra','dec','parallax','pmra','pmdec']; R=np.eye(3)
    for i,j in((0,1),(0,2),(1,2)): R[i,j]=R[j,i]=f(f'{nm[i+2]}_{nm[j+2]}_corr')
    z=rng.multivariate_normal(np.zeros(3),R,n)*np.array([f('parallax_error'),f('pmra_error'),f('pmdec_error')]); o=np.ones(n)
    xs,vs=T.to_gal(f('ra')*o,f('dec')*o,f('parallax')-np.nan_to_num(f('tentative_parallax_bias'))+z[:,0],f('pmra')+z[:,1],f('pmdec')+z[:,2],f('radial_velocity')+rng.normal(0,np.hypot(f('radial_velocity_error'),.5),n))
    xc,vc=T.to_gal(c['ra']*o,c['dec']*o,o/c['d'],c['pmra']*o,c['pmdec']*o,c['rv']+rng.normal(0,c['erv'],n)); k=int(round(min(c['age'],S.TMAX)/S.DT))+1
    X,V=T.orbit(xs,vs,sg*S.TMAX,S.DT,scale); Xc,Vc=T.orbit(xc,vc,sg*S.TMAX,S.DT,scale); D=((X[:k]-Xc[:k])**2).sum(-1); i=D.argmin(0); d=np.sqrt(D.min(0))*1e3
    return float((d<=20).mean()),[float(q) for q in np.percentile(d,[16,50,84])],[float(q) for q in np.percentile(i*S.DT,[16,50,84])]
if __name__=='__main__':
    t0=time.time(); act,con=A.load('data/slices'); cl=C.load('data/hunt_all.tsv',7.7,1000,5,3.0); pa,pb=A.phase(act),A.phase(con); ok=~A.grouped(pa,pa); okb=~A.grouped(pb,pa); y=Y.young(act,con)
    sub=lambda p,m:(p[0][m],p[1][m]); iy=np.where(y&ok)[0]; rng=np.random.default_rng(20270104); res=dict(n=dict(active=len(act),control=len(con),active_ungrouped=int(ok.sum()),control_ungrouped=int(okb.sum()),young=int(y.sum()),young_ungrouped=len(iy),clusters=len(cl))); print(res,flush=True)
    with A.Pool(9) as pool:
        pc=sub(pb,okb); R,O,Q=A.run(pool,[sub(pa,iy),pc],cl,(200,5),rng,keep=True); res['YOUNG']=R; print(json.dumps(R),flush=True)
        for sg,nm in((-1,'past'),(1,'future')):
            B,so,q=A.qvals(O[0][sg],Q[0][sg],len(cl)); rows=[]
            for b,s,qq in zip(B,so,q):
                r,c=act[iy[b['s']]],cl[b['c']]; P=[mc(r,c,sg,rng,z) for z in(1.,.97,1.03)]
                rows.append(dict(source_id=r['source_id'],cluster=c['name'],age=round(c['age'],1),d_min=round(b['d'],2),t=round(b['t'],2),v=round(b['v'],1),d_now=round(b['now'],1),score=s,q=qq,p20=P[0][0],p20_min=min(x[0] for x in P),d16_50_84=P[0][1],t16_50_84=P[0][2],passes=bool(qq<=.1 and min(x[0] for x in P)>=.5)))
            rows.sort(key=lambda r:r['score'])
            if rows: w=csv.DictWriter(open(f'data/cand_{nm}.csv','w',newline=''),rows[0].keys()); w.writeheader(); w.writerows(rows)
            res['cand_'+nm]=dict(encounters=len(rows),passing=[r['source_id'] for r in rows if r['passes']]); print(nm,res['cand_'+nm],flush=True)
        R=A.run(pool,[sub(pa,ok),pc],cl,(10,5),rng); res['ALL_ACTIVE']=R; print(json.dumps(R),flush=True)
    json.dump(res,open('data/results_v4.json','w'),indent=1); print('done',round(time.time()-t0),'s')
