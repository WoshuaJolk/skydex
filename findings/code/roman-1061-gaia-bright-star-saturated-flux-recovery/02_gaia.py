import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import io, time, json, warnings, datetime
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests
W="work/muse_1061brightflux"; os.makedirs(W+"/cache",exist_ok=True)
HDR={"User-Agent":"brightflux1061/1.0"}
TAPS=["https://gea.esac.esa.int/tap-server/tap","https://gaia.aip.de/tap"]
log=[]
def L(s):
    line=f"{datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}\t{s}"; log.append(line); print(line,flush=True)
def tap(q,timeout=180):
    last=None
    for base in TAPS:
        try:
            r=requests.get(base+"/sync",params=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY=q),headers=HDR,timeout=timeout)
            r.raise_for_status()
            if r.text.lstrip().startswith("<"): raise RuntimeError(r.text[:300])
            return pd.read_csv(io.StringIO(r.text)),base
        except Exception as e:
            last=e; time.sleep(2)
    raise RuntimeError(repr(last)[:400])
# canary: Sirius-ish known bright? Use vari_rrlyrae top + a known G<2 star cone (Sirius 101.287,-16.716 G -1.46) like other agents
try:
    df,base=tap("SELECT TOP 3 source_id, phot_g_mean_mag FROM gaiadr4.gaia_source WHERE phot_g_mean_mag < 1")
    L(f"canary bright G<1 rows={len(df)} at {base} top={df.head(3).to_dict('records')}")
    CANARY=len(df)>0
except Exception as e:
    L(f"canary FAIL {e!r:.200}"); CANARY=False
RA0,DEC0=52.679173445502094,-52.53055612472424
cols="source_id,ra,dec,ref_epoch,pmra,pmdec,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp,phot_variable_flag,ruwe"
# try with cols, fallback minimal
queries=[
 f"SELECT {cols} FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{RA0},{DEC0},1.3)) AND phot_g_mean_mag < 18",
 f"SELECT source_id,ra,dec,ref_epoch,pmra,pmdec,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{RA0},{DEC0},1.3)) AND phot_g_mean_mag < 18",
]
df=None
for q in queries:
    try:
        df,base=tap(q); L(f"cone ok rows={len(df)} at {base} cols={list(df.columns)}"); break
    except Exception as e:
        L(f"cone FAIL {e!r:.300}")
if df is None: raise SystemExit("Gaia cone failed")
open(W+"/cache/gaia_cone_queries.log","w").write("\n".join(log)+"\ncanary_ok="+str(CANARY)+"\n"+(queries[0] if df is not None else ""))
df.to_csv(W+"/cache/gaia_cone_Glt18.csv",index=False)
print(df.describe(include='all').to_string())
g=df[df.phot_g_mean_mag<13]
print("G<13",len(g)); print(g.sort_values("phot_g_mean_mag").to_string(index=False))
print("G 13-14",(df.phot_g_mean_mag.between(13,14)).sum(),"14-17",df.phot_g_mean_mag.between(14,17).sum())
json.dump({"canary":bool(CANARY),"n_cone":int(len(df)),"n_Glt13":int(len(g))},open(W+"/results/gaia_counts.json","w"),indent=1)
