import sys,json,csv; sys.argv=['x','all']; sys.path.insert(0,'code'); import numpy as np, analyse as A, young as Y, rvtest as V, shift as H
act,con=A.load('data/slices'); yid={r['source_id'] for r,k in zip(act,Y.young(act,con)) if k}; rng=np.random.default_rng(11); G={}
fl=A.fl; AP=V.apogee(); out={}
for r in csv.DictReader(open('data/galah.csv')):
    if fl(r['flag_red'])==0 and np.isfinite(fl(r['rv_comp_1'])): G[r['gaiadr3_source_id'].strip('"')]=r
def tab(R,ref,rv,er,sp0): return [r for r in R if r['source_id'] in ref and (not sp0 or fl(ref[r['source_id']].get('flag_sp','0'))==0)],rv,er
def arr(R,ref,rv,er): return np.array([[fl(r['radial_velocity']),fl(r['radial_velocity_error']),fl(ref[r['source_id']][rv]),fl(ref[r['source_id']][er]),fl(r['phot_g_mean_mag']),fl(r['teff']),fl(r['ruwe'])] for r in R])
def go(nm,Ra,Rb,ref,rv,er):
    for k,S in(('ACTIVE',Ra),('YOUNG',[r for r in Ra if r['source_id'] in yid]),('act>=0.06',[r for r in Ra if fl(r['activityindex'])>=.06])):
        if len(S)>=12: x,_=H.shift(arr(S,ref,rv,er),arr(Rb,ref,rv,er),rng); out[nm+' '+k]=x; print('%-34s n=%3d shift %+.2f +- %.2f (99%%: %+.2f..%+.2f) raw %+.2f matched %+.2f'%(nm+' '+k,x['n'],x['shift'],x['se'],x['lo99'],x['hi99'],x['raw'],x['matched']))
for sp,l in((True,'Gaia-GALAH flag_sp=0'),(False,'Gaia-GALAH any flag_sp')): go(l,tab(act,G,0,0,sp)[0],tab(con,G,0,0,sp)[0],G,'rv_comp_1','e_rv_comp_1')
go('Gaia-APOGEE',*[[r for r in R if r['source_id'] in AP] for R in(act,con)],AP,'vhelio_avg','verr')
both=[[r for r in R if r['source_id'] in G and r['source_id'] in AP] for R in(act,con)]; print('in all three',[len(b) for b in both])
d=[np.array([fl(G[r['source_id']]['rv_comp_1'])-float(AP[r['source_id']]['vhelio_avg']) for r in b]) for b in both]; g=[np.array([fl(r['radial_velocity'])-fl(G[r['source_id']]['rv_comp_1']) for r in b]) for b in both]
for n,z in(('GALAH-APOGEE',d),('Gaia-GALAH',g)): print(n,'active %+.2f inactive %+.2f'%tuple(np.median(q) if len(q) else np.nan for q in z),'se %.2f'%(1.25*V.mad(z[0])/max(len(z[0]),1)**.5))
json.dump(out,open('data/third.json','w'),indent=1,default=float)
