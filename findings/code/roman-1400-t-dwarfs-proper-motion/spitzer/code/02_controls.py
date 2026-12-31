"""Controls and planted dwarfs in the region of each test source. No candidate is measured here."""
import sys,json,numpy as np,pandas as pd
from multiprocessing import Pool
from sp import *
def near(cat,ra,dec): return np.hypot((cat.RA2000-ra)*np.cos(np.radians(dec)),cat.DEC2000-dec)*3600
def run(k):
    T=targets(); cat=load_video(); mos={1:Mosaic(1),2:Mosaic(2)}; t=T[T.test].reset_index(drop=True); rng=np.random.default_rng(100+k); rows=[]
    o=t.iloc[k]; R=Region(o.ra,o.dec,cat,mos); blanks=R.noise(rng,within=3/60 if LOCAL else None); q=R.cat
    far=np.ones(len(q),bool)
    for _,p in T.iterrows(): far&=near(q,p.ra,p.dec)>2.0            # no candidate is ever measured in this step
    info=dict(name=o['name'],j_ab=round(float(o.j_ab),3))
    for ch in (1,2):
        b=R.b[ch]; info.update({f'{a}{ch}':round(float(b[a]),4) for a in('dx','dy','frame_scatter','fwhm','n_psf','k1','k2','sig','zero','zero2')})
    def put(kind,ra,dec,jab,ej,m,types=GT,**x):
        v=verdict(jab,ej,m['f1'],m['s1'],m['f2'],m['s2'],types); v2=verdict(jab,ej,m['a1'],m['t1'],m['a2'],m['t2'],types)
        rows.append(dict(region=o['name'],kind=kind,ra=ra,dec=dec,j_ab=jab,**m,**v,verdict2=v2['verdict'],**x))
    J=q.J_MAG_AUTO; base=far&(near(q,o.ra,o.dec)<5.2*60)&q.J_FLAGS.lt(4)
    g=np.where(base&(abs(J-o.j_ab)<0.5)&(q.J_CLASS_STAR<0.5))[0]; g=rng.permutation(g)[:400]
    jt=q.J_MAG_APER_2-JOFF; s=np.where(base&(abs(jt-o.j_ab)<0.5)&(q.J_CLASS_STAR>0.9)&((q.Z_MAG_APER_2-0.0-q.J_MAG_APER_2)>0.8))[0][:300]
    for kind,ii,jj in(('galaxy',g,J),('star',s,jt)):
        for i in ii: put(kind,q.RA2000[i],q.DEC2000[i],jj[i],max(0.03,q.J_MAGERR_APER_2[i]),R.both(q.RA2000[i],q.DEC2000[i],self_id=q.ID[i]),class_star=q.J_CLASS_STAR[i],zj=q.Z_MAG_APER_2[i]-q.J_MAG_APER_2[i],jk=q.J_MAG_APER_2[i]-q.KS_MAG_APER_2[i])
    for (ra,dec) in blanks[:200]: put('blank',ra,dec,o.j_ab,0.03,R.both(ra,dec))
    # places for planted dwarfs
    n=300; P=[p for p in R.blank(rng,2*n,within=3/60,gap=1.0) if all(np.hypot((p[0]-c.ra)*np.cos(np.radians(c.dec)),p[1]-c.dec)*3600>12 for _,c in T.iterrows())][:n]
    d=near(q,o.ra_deg_video,o.dec_deg_video); me=d.idxmin(); info['match']=round(float(d.min()),3); nb=d[(d<4)&(d.index!=me)].sort_values(); info['neighbors']=[[round(float(x),2),round(float(q.KS_MAG_APER_2[i]),2),round(float(q.J_MAG_APER_2[i]),2)] for i,x in nb.items()]
    sets=[('',P)]
    if len(nb):
        i=nb.index[0]; sim=np.where(far&(abs(q.KS_MAG_APER_2-q.KS_MAG_APER_2[i])<0.5)&((abs(q.J_MAG_APER_2-q.J_MAG_APER_2[i])<0.5)|~np.isfinite(q.J_MAG_APER_2[i]))&(near(q,o.ra,o.dec)<5*60)&(near(q,o.ra,o.dec)>14))[0]
        tr=cKDTree(np.c_[q.RA2000*np.cos(np.radians(o.dec)),q.DEC2000]); B=[]; info['similar']=len(sim)
        for _ in range(20000):
            if len(B)>=n or not len(sim): break
            j=rng.choice(sim); a=rng.uniform(0,2*np.pi); ra=q.RA2000[j]+nb.iloc[0]*np.cos(a)/3600/np.cos(np.radians(o.dec)); dec=q.DEC2000[j]+nb.iloc[0]*np.sin(a)/3600
            if tr.query([ra*np.cos(np.radians(o.dec)),dec])[0]*3600>min(1.0,nb.iloc[0]-0.05): B.append((ra,dec))
        sets.append(('_blend',B))
    T23='J022138.82' in o['name']; types=GT2 if T23 else GT
    for tag,PP in sets:
        kinds=[('T5_average',lambda:(5,0,0)),('T5',lambda:(5,rng.normal(0,SJ),rng.normal(0,SC))),('T4-T8',lambda:(rng.uniform(4,8),rng.normal(0,SJ),rng.normal(0,SC)))]
        if T23: kinds.append(('T3',lambda:(3,rng.normal(0,SJ),rng.normal(0,SC))))
        for kind,dr in kinds:
            for ra,dec in PP:
                ty,dj,dc=dr(); f=flux_of(o.j_ab,ty,dj,dc); u=[R.add(ch,ra,dec,f[ch-1]) for ch in(1,2)]; m=R.both(ra,dec); [z() for z in u]
                put(kind+tag,ra,dec,o.j_ab,0.03,m,types,true1=f[0],true2=f[1])
    if k==0:                                                       # the known T2, in its own region
        z=cat[near(cat,T2['ra'],T2['dec'])<1.5]; z=z.iloc[np.argmin(near(z,T2['ra'],T2['dec']))]; Q=Region(z.RA2000,z.DEC2000,cat,mos); Q.noise(rng,200,3/60 if LOCAL else None)
        info['T2_pos']=[z.RA2000,z.DEC2000]; R2=Q; m=Q.both(z.RA2000,z.DEC2000,self_id=z.ID); put('known_T2',z.RA2000,z.DEC2000,z.J_MAG_APER_2-JOFF,0.03,m,GT2)
    return info,rows
if __name__=='__main__':
    with Pool(4) as p: r=p.map(run,range(8),chunksize=1)
    json.dump([a for a,_ in r],open(os.path.join(OUT,'regions.json'),'w'),indent=1,default=float)
    pd.concat([pd.DataFrame(b) for _,b in r]).round(5).to_csv(os.path.join(OUT,'controls.csv.gz'),index=False)
