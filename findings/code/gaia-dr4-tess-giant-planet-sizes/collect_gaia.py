"""Gaia DR4 epoch photometry -> visits.csv (every visit inside a transit) and zero_test.csv. Not needed to check the page: its output is attached.
usage: python collect_gaia.py FOLDER   (one parquet file per star, <TIC>.parquet, with the DR4 EpochPhotometry columns of that star)"""
import sys,os,numpy as np,pandas as pd; from transit import loss,separation
P=pd.read_csv('planets.csv',dtype={'gaia_dr4':str}); F=sys.argv[1]; V=[]; Z=[]; rg=np.random.default_rng(11); NZ=300
C=['source_id','g_n_obs','g_obs_time','g_flux','g_flux_error','rp_flux','rp_flux_error']; n_out=[]
for i,r in P.iterrows():
    f=f'{F}/{r.tic}.parquet'; d=pd.read_parquet(f,columns=C) if os.path.exists(f) else []; T=r.T14_h/24
    if not len(d) or not np.isfinite(r.b*T): n_out.append(0); continue
    assert (d.source_id==int(r.gaia_dr4)).all()
    jd=d.g_obs_time.values+2455197.5; tdb=jd-1.550519768e-8*(jd-2443144.5003725)          # Gaia's time scale (TCB) -> TDB, the scale of the transit times
    x=(tdb-r['T0']+r['P']/2)%r['P']-r['P']/2; far=abs(x)>.6*T+3*min(r.sig_t_d,T/4)
    for band,u in (('G',(r.u1_G,r.u2_G)),('RP',(r.u1_RP,r.u2_RP))):
        c=band.lower(); y=d[c+'_flux'].values.astype(float); e=d[c+'_flux_error'].values.astype(float); k=(y>0)&np.isfinite(e)&(d.g_n_obs.values>=5); o=far&k
        if band=='G': n_out.append(int(o.sum()))
        if o.sum()<10: continue
        f0=np.median(y[o]); l=1-y/f0; s=1.4826*np.median(abs(l[o]-np.median(l[o])))                                # star's own level and scatter, from visits outside transit
        for j in np.where(k&(abs(x)<T/2))[0]: V.append((r['name'],band,round(24*x[j],4),round(l[j],6),round(max(s,e[j]/y[j]),6)))
        if band=='G' and r.group in ('tess','control'):                                                            # same fold with the transit moved to random other phases
            D=loss(r.b,r.rp_published,*u)[0]
            if not(6<=r.G<=15 and D>.002 and s<D/2 and r.sig_t_d<T/4 and r.b+r.rp_published<1): continue
            for q in range(NZ):
                x2=(x+rg.uniform(1.3*T,r['P']-1.3*T)+r['P']/2)%r['P']-r['P']/2; w=o&(abs(x2)<T/2)
                if w.any(): m=loss(separation(24*x2[w],r.b,r.T14_h,r.rp_published),r.rp_published,*u); g=np.maximum(s,e[w]/y[w]); a=l[w]; h=np.minimum(1,3*g/np.maximum(abs(a),1e-9)); Z.append((r.group,q,(h*a*m/g**2).sum(),(h*m*m/g**2).sum()))
P['visits_outside']=n_out; P.to_csv('planets.csv',index=False)
pd.DataFrame(V,columns=['planet','band','hours_from_middle','loss','error']).to_csv('visits.csv',index=False)
Z=pd.DataFrame(Z,columns=['group','fold','a','b']).groupby(['group','fold'])[['a','b']].sum(); (Z.a/Z.b).round(5).rename('ratio').reset_index().to_csv('zero_test.csv',index=False)
