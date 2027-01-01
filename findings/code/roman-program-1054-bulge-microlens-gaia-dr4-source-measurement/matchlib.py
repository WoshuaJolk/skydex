import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd
def propagate(df, epoch=2026.75):
    df=df.copy()
    for c in ("ra","dec","ref_epoch","pmra","pmdec"):
        if c not in df.columns: df[c]=np.nan
    dt=df["ref_epoch"].map(lambda x: epoch-x if pd.notna(x) else np.nan)
    # pmra/pmdec may be NaN -> no propagation
    pmra=df["pmra"].fillna(0.0); pmdec=df["pmdec"].fillna(0.0)
    dtv=dt.fillna(0.0)
    df["ra_prop"]=df["ra"]+pmra*dtv/(3600000.0*np.cos(np.deg2rad(df["dec"])))
    df["dec_prop"]=df["dec"]+pmdec*dtv/3600000.0
    return df
def seps(df, ra0, dec0):
    df=df.copy()
    dra=(df["ra_prop"]-ra0)*np.cos(np.deg2rad(dec0))*3600.0
    ddec=(df["dec_prop"]-dec0)*3600.0
    df["sep_prop_as"]=np.hypot(dra,ddec)
    dra2=(df["ra"]-ra0)*np.cos(np.deg2rad(dec0))*3600.0
    ddec2=(df["dec"]-dec0)*3600.0
    df["sep_raw_as"]=np.hypot(dra2,ddec2)
    return df
def select_primary(df):
    """df must have sep_prop_as. Returns (primary_row_or_None, ambiguous_bool, n_le1)"""
    if df is None or len(df)==0: return None, False, 0
    le=df[df.sep_prop_as<=1.0].sort_values("sep_prop_as")
    if len(le)==0: return None, False, 0
    return le.iloc[0], bool(len(le)>=2), int(len(le))
