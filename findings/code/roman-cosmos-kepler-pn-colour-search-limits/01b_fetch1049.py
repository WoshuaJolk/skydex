import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# Amendment A1: fetch FULL L4 for 1049 (48 exp x 18 det), slim to S/N>=3 &
# mag<=26 into own work/muse_pndeep/cat1049/. Raw held in memory only.
import io, requests, numpy as np, pandas as pd, pyarrow as pa, pyarrow.parquet as pq
ROOT="the project root"; W=f"{ROOT}/work/muse_pndeep"; OUT=f"{W}/cat1049"; os.makedirs(OUT,exist_ok=True)
COLS=["ra_psf","dec_psf","x_psf","y_psf","psf_flux","psf_flux_err","sharpness","fwhm",
      "nn_distance","is_extended","segment_area"]
B="https://stpubdata.s3.amazonaws.com/roman/public/1049/L4"
sess=requests.Session(); sess.headers.update({"User-Agent":"pn-deep-catalog-client/1.0"})
expos=pd.read_csv(f"{ROOT}/data/index/exposures_1049.csv")
n_ok=n_rows=0
for _,r in expos.iterrows():
    exp=str(r.exp); fl=str(r.filt).lower()
    for det in range(1,19):
        dest=f"{OUT}/{exp}_wfi{det:02d}_{fl}.parquet"
        if os.path.exists(dest): continue
        key=f"{B}/{exp}_wfi{det:02d}_{fl}_cat.parquet"
        try:
            resp=sess.get(key,timeout=300); resp.raise_for_status()
            t=pq.read_table(io.BytesIO(resp.content),columns=COLS)
        except Exception as e:
            print(f"FAIL {key} {e}",flush=True); continue
        d=t.to_pydict(); f=np.asarray(d["psf_flux"],float); e=np.asarray(d["psf_flux_err"],float)
        with np.errstate(divide="ignore",invalid="ignore"):
            mag=31.4-2.5*np.log10(np.where(f>0,f,np.nan)); s=np.where(e>0,f/e,np.nan)
        keep=np.isfinite(mag)&(mag<=26.0)&(s>=3)
        idx=np.where(keep)[0]
        sub={c:[d[c][i] for i in idx] for c in COLS}
        sub["mag"]=mag[idx].tolist(); sub["exp"]=[exp]*len(idx); sub["det"]=[f"wfi{det:02d}"]*len(idx)
        sub["filt"]=[fl]*len(idx); sub["start"]=[str(r.start)]*len(idx)
        pq.write_table(pa.table(sub),dest+".tmp"); os.replace(dest+".tmp",dest)
        n_ok+=1; n_rows+=len(idx)
    print(f"{exp} {fl} done files_ok={n_ok} rows={n_rows}",flush=True)
print(f"DONE01b files={n_ok} rows={n_rows}")
