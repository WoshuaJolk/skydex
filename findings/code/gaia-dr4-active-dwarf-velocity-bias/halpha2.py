import sys,csv,json; sys.path.insert(0,'code'); import numpy as np, shift as H, analyse as A, tap
fl=A.fl; R=[r for r in csv.DictReader(open('data/galah_ha.csv')) if all(np.isfinite(fl(r[k])) for k in('res_h_alpha','rv_gaia_dr3','rv_comp_1','teff','phot_g_mean_mag'))]; g=lambda k:np.array([fl(r[k]) for r in R]); t,h=g('teff'),g('res_h_alpha'); o=np.argsort(t); pc=np.empty(len(t))
for i in range(len(o)): w=o[max(0,i-400):i+401]; w=w[np.abs(t[w]-t[o[i]])<200]; pc[o[i]]=(h[w]<h[o[i]]).mean()
ids=np.array([r['gaiadr3_source_id'] for r in R]); lo=np.where(pc<.03)[0]; D={}; q="select g.source_id,g.radial_velocity,g.radial_velocity_error,e.activityindex from gaiadr4.gaia_source as g join gaiadr4.ap_emission as e on e.source_id=g.source_id where g.source_id in ("
for k in range(0,len(lo),900): f=f'data/hb_dr4_{k//900}.csv'; tap.query(q+",".join(ids[lo[k:k+900]])+")",f); D.update({r['source_id']:r for r in csv.DictReader(open(f))})
for k in range(6):
    try: [D.setdefault(r['source_id'],r) for r in csv.DictReader(open(f'data/ha_dr4_{k}.csv'))]
    except FileNotFoundError: break
d4=np.array([fl(D[i]['radial_velocity']) if i in D and fl(D[i]['radial_velocity_error'])<=3 else np.nan for i in ids]); ai=np.array([fl(D[i].get('activityindex','')) if i in D else np.nan for i in ids]); rng=np.random.default_rng(8); base=(pc>.2)&(pc<.6)
mk=lambda m,rv:np.stack([rv[m],g('e_rv_gaia_dr3')[m],g('rv_comp_1')[m],g('e_rv_comp_1')[m],g('phot_g_mean_mag')[m],t[m],g('ruwe')[m]],1); out={}
fsp=g('flag_sp')==0; lowest=pc<.03
for n,m in {'bottom 3%':lowest,'bottom 1%':pc<.01,'bottom 0.5%':pc<.005,'1-3%':lowest&(pc>=.01),'bottom 3%, flag_sp=0':lowest&fsp,'bottom 3%, Gaia index >= .05':lowest&(ai>=.05),'bottom 3%, Gaia index .03-.05':lowest&(ai>=.03)&(ai<.05),'bottom 3%, Gaia index < .03':lowest&(ai<.03)}.items():
    k=np.isfinite(d4); x,_=H.shift(mk(m&k,d4),mk(base&k,d4),rng); out[n]=x; print('%-34s n=%4d shift %+.2f +- %.2f (99%%: %+.2f..%+.2f)'%(n,x['n'],x['shift'],x['se'],x['lo99'],x['hi99']))
json.dump(out,open('data/halpha2.json','w'),indent=1,default=float)
with open('entry/halpha.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow('source_id,halpha_percentile,g_mag,teff,rv_gaia_dr4,rv_galah,flag_sp,gaia_activityindex'.split(','))
    for i in np.where((lowest|base)&np.isfinite(d4))[0]: w.writerow([ids[i],round(pc[i],4),R[i]['phot_g_mean_mag'],R[i]['teff'],d4[i],R[i]['rv_comp_1'],R[i]['flag_sp'],ai[i] if np.isfinite(ai[i]) else ''])
