import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Amendment A1 gap fill: west-edge CIRCLE tiles for DR4+DR3, sequential ESA
# TAP sync, canary-first, cached in own folder. Columns identical to caches.
import io, time, datetime, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests
EP="https://gea.esac.esa.int/tap-server/tap/sync"; UA={"User-Agent":"sky-lmcdr4new/1.0"}
COLS="source_id,ra,dec,pmra,pmra_error,pmdec,pmdec_error,parallax,parallax_error,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,ref_epoch"
W="work/muse_lmcdr4new"; os.makedirs(W+"/gaia",exist_ok=True)
log=open(W+"/00b_westfill.log","a")
def lm(m):
    s="["+datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")+"] "+m
    print(s,flush=True); log.write(s+"\n"); log.flush()
def query(adql):
    last=""
    for a in range(3):
        try:
            r=requests.post(EP,data={"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","MAXREC":"500000","QUERY":adql},headers=UA,timeout=180)
            if r.status_code==200 and "source_id" in r.text[:300]:
                return r.text
            last=f"HTTP {r.status_code} head={r.text[:160]!r}"
        except Exception as e:
            last=f"{type(e).__name__}: {e}"
        lm(f" retry{a+1} fail {last}"); time.sleep(5)
    raise RuntimeError(last)
def cone(table,ra,dec,rad,cols=COLS):
    return (f"SELECT {cols} FROM {table} WHERE CONTAINS(POINT('ICRS',ra,dec), "
            f"CIRCLE('ICRS',{ra:.6f},{dec:.6f},{rad:.6f}))=1")
for table,tag in [("gaiadr4.gaia_source","DR4"),("gaiadr3.gaia_source","DR3")]:
    txt=query(cone(table,101.287,-16.716,0.1,"TOP 5 source_id,ra,dec,phot_g_mean_mag"))
    n=len(txt.strip().splitlines())-1
    lm(f"{tag} CANARY Sirius cone rows={n} (must be >0)")
    assert n>0, f"{tag} canary failed: stop NOT CHECKED"
lm("CANARIES PASS DR4+DR3")
ras=[79.46,79.70]; decs=np.arange(-69.99,-69.139,0.20)
for table,tag in [("gaiadr4.gaia_source","DR4"),("gaiadr3.gaia_source","DR3")]:
    parts=[]
    for r0 in ras:
        for d0 in decs:
            t0=time.time()
            txt=query(cone(table,float(r0),float(d0),0.15))
            df=pd.read_csv(io.StringIO(txt),dtype={"source_id":np.int64})
            lm(f"{tag} tile ra={r0:.2f} dec={d0:.2f} rows={len(df)} dt={time.time()-t0:.0f}s")
            assert len(df)<490000, "TAP row cap suspected"
            parts.append(df); time.sleep(0.5)
    G=pd.concat(parts,ignore_index=True).drop_duplicates("source_id")
    G=G[(G.ra>=79.44)&(G.ra<=79.72)&(G.dec>=-69.995)&(G.dec<=-69.135)]
    G.to_csv(f"{W}/gaia/gaia_{tag}_LMC_westfill.csv",index=False)
    lm(f"{tag} WESTFILL TOTAL unique in-box rows={len(G)} ra[{G.ra.min():.3f},{G.ra.max():.3f}] dec[{G.dec.min():.3f},{G.dec.max():.3f}]")
lm("WESTFILL DONE")
