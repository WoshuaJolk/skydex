import numpy as np, pandas as pd
from scipy.spatial import cKDTree
def sph(ra,dec):
    r=np.radians(np.asarray(ra,float)); d=np.radians(np.asarray(dec,float))
    return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
def yr_of_mjd(mjd): return 2000.0+(np.asarray(mjd,float)-51544.5)/365.25
def match(roman,gaia,shift_ra_as=0.0,shift_dec_as=0.0):
    # per-Roman-source epoch (epoch_mjd); propagate gaia per matched source exactly (gaia4xp method)
    t0=roman.epoch_mjd.values.astype(float); med=np.nanmedian(t0); t0=np.where(np.isfinite(t0),t0,med)
    yr=yr_of_mjd(t0); medyr=float(np.median(yr))
    ref=np.where(np.isfinite(gaia.ref_epoch.values.astype(float)),gaia.ref_epoch.values.astype(float),2017.5)
    dmed=medyr-ref
    ra_p=gaia.ra.values+(np.nan_to_num(gaia.pmra.values.astype(float))*dmed/3.6e6)/np.cos(np.radians(gaia.dec.values))
    dec_p=gaia.dec.values+np.nan_to_num(gaia.pmdec.values.astype(float))*dmed/3.6e6
    tree=cKDTree(sph(ra_p,dec_p))
    qra=roman.ra.values+shift_ra_as/3600.0/np.cos(np.radians(roman.dec.values))
    qdec=roman.dec.values+shift_dec_as/3600.0
    dist,idx=tree.query(sph(qra,qdec),k=1); sep0=dist*206265.0
    gg=gaia.iloc[idx].reset_index(drop=True)
    gref=np.where(np.isfinite(gg.ref_epoch.values.astype(float)),gg.ref_epoch.values.astype(float),2017.5)
    dt_s=yr-gref
    gra=gg.ra.values+(np.nan_to_num(gg.pmra.values.astype(float))*dt_s/3.6e6)/np.cos(np.radians(gg.dec.values))
    gdec=gg.dec.values+np.nan_to_num(gg.pmdec.values.astype(float))*dt_s/3.6e6
    sep=np.hypot((gra-qra)*np.cos(np.radians(qdec)),gdec-qdec)*3600.0
    sep=np.where(np.isfinite(sep),sep,sep0)
    hit=(sep0<5.0)&(sep<2.0)
    return hit,sep,gg
def classify(df,ap,cl):
    df=df.copy()
    apd=ap.drop_duplicates("source_id").set_index("source_id") if len(ap) else pd.DataFrame()
    cld=cl.drop_duplicates("source_id").set_index("source_id") if len(cl) else pd.DataFrame()
    sid=df.gaia_source_id.astype(str); has=sid.isin(apd.index) if len(apd) else pd.Series(False,index=df.index)
    def mp(frame,col):
        return np.where(has, sid.map(frame[col]) if len(frame) and col in frame else np.nan, np.nan).astype(float)
    df["xp_teff"]=mp(apd,"teff_gspphot"); df["xp_logg"]=mp(apd,"logg_gspphot")
    df["xp_mh"]=mp(apd,"mh_gspphot"); df["xp_feh"]=mp(apd,"feh_gspphot")
    df["xp_absmag_g"]=mp(apd,"absmag_g_gspphot"); df["xp_radius"]=mp(apd,"radius_gspphot"); df["xp_distance"]=mp(apd,"distance_gspphot")
    df["xp_libname"]=np.where(has, sid.map(apd["libname_gspphot"]) if len(apd) and "libname_gspphot" in apd else "", "")
    df["xp_has_apxp"]=has.values
    def mpc(col): return np.where(sid.isin(cld.index), sid.map(cld[col]), np.nan).astype(float) if len(cld) else np.full(len(df),np.nan)
    df["cl_star"]=mpc("classprob_dsc_combmod_star"); df["cl_galaxy"]=mpc("classprob_dsc_combmod_galaxy"); df["cl_quasar"]=mpc("classprob_dsc_combmod_quasar")
    G=df.gaia_phot_g_mean_mag.values.astype(float); plx=df.gaia_parallax.values.astype(float); ple=df.gaia_parallax_error.values.astype(float)
    with np.errstate(invalid="ignore",divide="ignore"): plxsn=plx/ple; MG=G+5*np.log10(np.where(plx>0,plx,np.nan)/1000.0)+5
    df["plxsn"]=plxsn; df["MG_plx"]=MG
    bp=df.gaia_bp_rp.values.astype(float); df["bp_rp_val"]=bp
    P3=np.isfinite(plxsn)&(plxsn>=3)&np.isfinite(MG)
    T=df.xp_teff.values.astype(float); g=df.xp_logg.values.astype(float)
    xp_ok=np.isfinite(T)&np.isfinite(g)
    cls=np.full(len(df),"unclassified",dtype=object)
    dwarf=xp_ok&((P3&(MG>=2.5)&(MG<5.5))|(~P3&(g>3.5)&(g<=5.0)))
    subd=xp_ok&((P3&(MG>=5.5)&(MG<7.0)&(bp>=0.7))|(~P3&(g>=5.0)&(g<6.5)&(T<=7500)&(bp>=0.7)))
    giant=xp_ok&((g<=3.5)|(P3&(MG<=-0.5)&(bp>=0.7)))
    wd=xp_ok&((g>=7.0)|(P3&(MG>=7.0)&(bp<1.5)&(g>=6.0)))
    cls[dwarf]="dwarf-like"; cls[subd]="subdwarf-like"; cls[giant]="giant-like"; cls[wd]="WD-like"
    df["xp_class"]=cls; df["plx_tier"]=np.where(P3,"P3","noP3")
    df["roman_consistent"]=True  # 1087 single filter: neutral, frozen
    df["roman_discrepant"]=False
    badcl=(np.nan_to_num(df.cl_galaxy.values)>0.5)|(np.nan_to_num(df.cl_quasar.values)>0.5)
    df["claimed_unusual"]=df.xp_class.isin(["WD-like","subdwarf-like","giant-like"]).values&(~badcl)&xp_ok
    df["hr_wd_candidate"]=P3&(MG>=7.0)&(bp<1.5)
    df["hr_subdwarf_candidate"]=P3&(MG>=5.5)&(MG<7.0)&(bp>=0.7)
    df["hr_strong_wd"]=P3&(MG>=10.0)&(bp<=1.0)
    return df
