import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, json, re
from common import http_range, cal_key
from calcut import _block_header, _read_chunks, _read_block_all, NX, CHUNK
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
RES=os.path.join(ROOT,"work/muse_m13brightflux/results")
log=[]
def p(s=""): print(s,flush=True); log.append(str(s))
# fetch_multi: logic copied (read-only) from code/m13/pixlib.py, half=16 use
def fetch_multi(key, xy, half=16):
    head=http_range(key,0,120000); i=head.find(b"\xd3BLK"); tail=None
    if i<0:
        tail=http_range(key,suffix=4096); j0=tail.find(b"#ASDF BLOCK INDEX"); first=int(re.findall(rb"\n- (\d+)",tail[j0:])[0])
        head=http_range(key,0,first+3); i=first
    yaml=head[:i].decode("utf8","replace"); src={}
    for m in re.finditer(r"\n  (\w+): !core/ndarray-[\d.]+\s*\n?\s*\{?([^\n]*(?:\n    [^\n]*){0,6})",yaml):
        mm=re.search(r"source: (\d+)",m.group(2))
        if mm: src[m.group(1)]=int(mm.group(1))
    conv=float(re.search(r"conversion_megajanskys: ([-\d.eE+]+)",yaml).group(1)); parea=float(re.search(r"pixel_area: ([-\d.eE+]+)",yaml).group(1))
    st=re.search(r"start_time: !time/time-[\d.]+ [\x27\"]?([\dT:\.\-]+)",yaml)
    if tail is None: tail=http_range(key,suffix=4096)
    j=tail.find(b"#ASDF BLOCK INDEX"); offs=[int(v) for v in re.findall(rb"\n- (\d+)",tail[j:])]
    S=2*half+1; n=len(xy); data=np.full((n,S,S),np.nan,"f4"); dq=np.zeros((n,S,S),"u4")
    start,comp,used,datasz=_block_header(key,offs[src["data"]]); RB=NX*4; need=set()
    for xc,yc in xy:
        y0,y1=max(0,yc-half),min(NX-1,yc+half)
        for k in range((y0*RB)//CHUNK,((y1+1)*RB-1)//CHUNK+1): need.add(k)
    ks=sorted(need); runs=[]
    for k in ks:
        if runs and k==runs[-1][1]+1: runs[-1][1]+=1
        else: runs.append([k,k])
    bufs=[]
    for k0,k1 in runs:
        if comp[:3]==b"lz4": raw=_read_chunks(key,start,used,datasz,k0,k1)
        else: raw=http_range(key,start+k0*CHUNK,min(start+(k1+1)*CHUNK,start+datasz)-1)
        bufs.append((k0*CHUNK,raw))
    full_dq=np.frombuffer(_read_block_all(key,offs[src["dq"]]),"<u4").reshape(NX,NX)
    for t,(xc,yc) in enumerate(xy):
        x0,x1=max(0,xc-half),min(NX-1,xc+half)
        for yy in range(max(0,yc-half),min(NX-1,yc+half)+1):
            b=yy*RB
            for b0,raw in bufs:
                if b0<=b and b+RB<=b0+len(raw):
                    row=np.frombuffer(raw,"<f4",count=NX,offset=b-b0); break
            else: raise IOError("row not in chunks")
            data[t,yy-(yc-half),x0-(xc-half):x1-(xc-half)+1]=row[x0:x1+1]
        y0,y1=max(0,yc-half),min(NX-1,yc+half)
        dq[t,y0-(yc-half):y1-(yc-half)+1,x0-(xc-half):x1-(xc-half)+1]=full_dq[y0:y1+1,x0:x1+1]
    return dict(data=data,dq=dq,njy_per_dn=conv*parea*1e15,start_time=st.group(1) if st else None)
def ap_weights(n,cx,cy,r,sub=3):
    o=(np.arange(sub)+0.5)/sub-0.5; yy,xx=np.mgrid[0:n,0:n]; w=np.zeros((n,n))
    for dy in o:
        for dx in o: w+=((xx+dx-cx)**2+(yy+dy-cy)**2)<=r*r
    return w/sub**2
# targets
info=json.load(open(RES+"/catalogue_info.json")); sig=info["sigma_ctrl"]
P=pd.read_csv(RES+"/bright_parent.csv"); C=pd.read_csv(RES+"/control_pool.csv")
strata=[(0,2),(2,5),(5,8),(8,15),(15,30),(30,45)]
def stratum(r):
    for i,(lo,hi) in enumerate(strata):
        if lo<=r<hi: return i
    return -1
targets={}
def add(df,lab):
    for _,row in df.iterrows():
        k=(row["det"],int(row["sid"]))
        targets.setdefault(k,dict(det=row["det"],sid=int(row["sid"]),labels=set()))
        targets[k]["labels"].add(lab)
        targets[k]["row"]=row.to_dict()
for si,(lo,hi) in enumerate(strata):
    sub=P[(P.r_arcmin>=lo)&(P.r_arcmin<hi)&(P.nn>=1.5)].sort_values(["G","sid"]).head(10)
    add(sub,"S1"); p("S1 stratum %s-%s n=%d"%(lo,hi,len(sub)))
outl=P[P.outlier&(P.nn>=1.5)].copy(); outl["absdm_sig"]=outl.dm.abs()/sig
sub2=outl.sort_values("absdm_sig",ascending=False).head(30); add(sub2,"S2"); p("S2 outliers nn>=1.5 total=%d taken=%d"%(len(outl),len(sub2)))
sub3=C[C.nn>=2.5].sort_values("sid").head(36); add(sub3,"S3"); p("S3 controls nn>=2.5 available=%d taken=%d"%(int((C.nn>=2.5).sum()),len(sub3)))
# C rows need m_pred/F_pred columns (control_pool saved before? it is C from M after pred? C saved from earlier C copy - check columns; recompute if missing)
if "m_pred" not in C.columns:
    coef=np.array(info["coef_mf146"]); C["m_pred"]=coef[0]+coef[1]*C.G+coef[2]*C.bp_rp
    C["F_pred"]=10**((31.4-C.m_pred)/2.5)
    # patch stored rows for S3
    for k,v in targets.items():
        if "S3" in v["labels"]:
            r=C[(C.det==v["det"])&(C.sid==v["sid"])]
            if len(r): v["row"].update(r.iloc[0].to_dict())
T=list(targets.values())
for v in T: v["set"]=";".join(sorted(v["labels"]))
p("union stamp targets n=%d by det %s"%(len(T),pd.Series([v["det"] for v in T]).value_counts().to_dict()))
# group by det
HALF=16; Ssz=2*HALF+1; RADII=[1.5,3.0,5.0,8.0]
meas=[]; medstamps={}
bydet={}
for v in T: bydet.setdefault(v["det"],[]).append(v)
for det,vs in sorted(bydet.items()):
    ref=pd.read_parquet(os.path.join(ROOT,"work/m13/lc/%s_d1_ref.parquet"%det))
    inf=pd.read_csv(os.path.join(ROOT,"work/m13/lc/%s_d1_exposures.csv"%det))
    sid2row={int(s):i for i,s in enumerate(ref.sid.values)}
    rows=np.array([sid2row[v["sid"]] for v in vs]); xr=ref.x_psf.values[rows].astype(float); yr=ref.y_psf.values[rows].astype(float)
    ne=len(inf); sel=sorted(set([0,ne//4,ne//2,3*ne//4,ne-1]))
    p("det %s targets=%d exposures sel=%s"%(det,len(vs),[inf.exp.values[i] for i in sel]))
    stacks={v["sid"]:[] for v in vs}
    for ei in sel:
        e=inf.iloc[ei]
        X=(e.sx+2044)+e.axx*(xr-2044)+e.axy*(yr-2044); Y=(e.sy+2044)+e.ayx*(xr-2044)+e.ayy*(yr-2044)
        xc=np.round(X).astype(int); yc=np.round(Y).astype(int)
        try:
            c=fetch_multi(cal_key(e.exp,det),[(int(xc[t]),int(yc[t])) for t in range(len(vs))],half=HALF)
        except Exception as ex:
            p(" fetch FAIL %s %s %r"%(det,e.exp,ex)); continue
        zp=c["njy_per_dn"]
        for t,v in enumerate(vs):
            im=c["data"][t].astype(float)*zp; dq=c["dq"][t]
            cx=float(X[t]-(xc[t]-HALF)); cy=float(Y[t]-(yc[t]-HALF))
            yy,xx=np.mgrid[0:Ssz,0:Ssz]; rr=np.hypot(xx-cx,yy-cy)
            ann=(rr>=10)&(rr<15)&np.isfinite(im)
            if ann.sum()<20: 
                meas.append(dict(det=det,sid=v["sid"],exp_=e.exp,ok=False,err="annulus")); continue
            bkg=float(np.median(im[ann])); im0=np.where(np.isfinite(im),im-bkg,0.0)
            rec=dict(det=det,sid=v["sid"],exp_=str(e.exp),ok=True,bkg=bkg,njy_per_pix=zp,peak3=float(np.nanmax(im0[rr<=3])) if np.isfinite(im[rr<=3]).any() else np.nan,
                     nsat3=int(((dq&2)!=0)[rr<=3].sum()),nsat8=int(((dq&2)!=0)[rr<=8].sum()))
            for R in RADII:
                w=ap_weights(Ssz,cx,cy,R); disc=rr<=R
                rec["F%s"%R]=float((im0*w).sum()); rec["nanfrac%s"%R]=float((~np.isfinite(im[disc])).mean())
            w=ap_weights(Ssz,cx+11,cy+11,8.0); rec["Fshift8"]=float((im0*w).sum())
            meas.append(rec); stacks[v["sid"]].append(im-bkg)
    for v in vs:
        if stacks[v["sid"]]: medstamps[(det,v["sid"])]=np.nanmedian(np.stack(stacks[v["sid"]]),axis=0)
Mdf=pd.DataFrame(meas); Mdf.to_csv(RES+"/stamp_measurements.csv",index=False)
p("measurements rows=%d ok=%d"%(len(Mdf),int(Mdf.ok.sum()) if len(Mdf) else 0))
# per-target medians over usable (nanfrac8<=0.5)
rows=[]
for v in T:
    sub=Mdf[(Mdf.det==v["det"])&(Mdf.sid==v["sid"])&(Mdf.ok==True)]
    subu=sub[sub["nanfrac8.0"]<=0.5] if len(sub) and "nanfrac8.0" in sub else sub.iloc[0:0]
    r=dict(v["row"]); r["set"]=v["set"]; r["n_exp_ok"]=len(sub); r["n_exp_usable"]=len(subu)
    for R in RADII:
        col="F%s"%R; r[col+"_med"]=float(np.nanmedian(subu[col])) if len(subu) else np.nan
        r[col+"_mad"]=float(1.4826*np.nanmedian(np.abs(subu[col]-np.nanmedian(subu[col])))) if len(subu) else np.nan
    r["nanfrac8_med"]=float(np.nanmedian(subu["nanfrac8.0"])) if len(subu) else np.nan
    r["nsat3_med"]=float(np.nanmedian(subu["nsat3"])) if len(subu) else np.nan
    r["nsat8_med"]=float(np.nanmedian(subu["nsat8"])) if len(subu) else np.nan
    r["peak3_med"]=float(np.nanmedian(subu["peak3"])) if len(subu) else np.nan
    r["Fshift8_med"]=float(np.nanmedian(subu["Fshift8"])) if len(subu) else np.nan
    if "F_pred" not in r or not np.isfinite(r.get("F_pred",np.nan)):
        coef=np.array(info["coef_mf146"]); mp=coef[0]+coef[1]*r["G"]+coef[2]*r["bp_rp"]; r["m_pred"]=mp; r["F_pred"]=10**((31.4-mp)/2.5)
    rows.append(r)
S=pd.DataFrame(rows)
s3=S[S["set"].str.contains("S3")]
Acorr=float(np.nanmedian(s3["F8.0_med"]/s3["F_pred"])) if len(s3) else np.nan
p("S3 n=%d Acorr(F8/Fpred median)=%.4f"%(len(s3),Acorr))
S["R_stamp"]=(S["F8.0_med"]/S["F_pred"])/Acorr
S["growth83"]=S["F8.0_med"]/S["F3.0_med"]; S["growth53"]=S["F5.0_med"]/S["F3.0_med"]
S["stamp_outlier"]=(S["n_exp_usable"]>=3)&((S.R_stamp<0.75)|(S.R_stamp>1.33))
S.to_csv(RES+"/stamp_summary.csv",index=False)
np.savez_compressed(RES+"/median_stamps.npz",**{"%s_%s"%(k[0],k[1]):v for k,v in medstamps.items()})
info["Acorr"]=Acorr; info["n_stamp_targets"]=len(S); info["n_S3"]=int(len(s3))
json.dump(info,open(RES+"/catalogue_info.json","w"),indent=1)
p(S.groupby("set").agg(n=("sid","size"),medR=("R_stamp","median"),nout=("stamp_outlier","sum")).to_string())
p("stamp outliers n=%d"%int(S.stamp_outlier.sum()))
open(RES+"/stamps_log.txt","w").write("\n".join(log)+"\n")
