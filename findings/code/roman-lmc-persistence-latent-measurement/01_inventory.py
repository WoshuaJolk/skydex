import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import csv, math, collections, sys
ROOT="the project root"; W=ROOT+"/work/muse_lmcpersistence/"
os.makedirs(W, exist_ok=True)
def shift(a,b):
    dra=(b[0]-a[0])*3600*math.cos(math.radians(a[1])); ddec=(b[1]-a[1])*3600
    return math.hypot(dra,ddec)
def load1018():
    rows=list(csv.DictReader(open(ROOT+"/data/index/exposures_1018.csv")))
    out=[]
    for r in rows:
        out.append(dict(prog="1018",exp=r["exp"],filt=r["filt"].lower(),mjd=float(r["mjd_mid"]),start=r["start"],exptime=float(r["exptime"]),ra=float(r["ra_ref"]),dec=float(r["dec_ref"]),roll=float(r["roll_ref"])))
    return sorted(out,key=lambda r:r["mjd"])
def load1006():
    rows=[r for r in csv.DictReader(open(ROOT+"/work/transients/followup/CT1_third_roman_visits.csv")) if r["prog"]=="1006"]
    out=[]
    for r in rows:
        out.append(dict(prog="1006",exp=r["exp"],filt=r["filt"].lower(),mjd=float(r["mjd_mid"]),start=r["start"],exptime=float(r["exptime"]),ra=float(r["ra_ref"]),dec=float(r["dec_ref"]),roll=float(r["roll_ref"])))
    return sorted(out,key=lambda r:r["mjd"])
# verify 1006 cat keys exist (18 per exposure) from keys.tsv
keys=set()
try:
    import subprocess
    txt=subprocess.check_output(["grep","roman/public/1006/L4/",ROOT+"/data/index/keys.tsv"],text=True)
    for line in txt.splitlines():
        p=line.split("\t")[0].split("/")[-1]
        if "_wfi" in p and p.endswith("_cat.parquet") and p.startswith("r0100601"):
            keys.add(p.rsplit("_wfi",1)[0])
except Exception as e:
    print("keys grep failed",e)
allpairs=[]; summary=[]
for prog,rows in (("1018",load1018()),("1006",load1006())):
    gaps=[]; shifts=[]
    for i,(a,b) in enumerate(zip(rows,rows[1:])):
        gap=(b["mjd"]-a["mjd"])*1440.0; sh=shift((a["ra"],a["dec"]),(b["ra"],b["dec"]))
        gaps.append(gap); shifts.append(sh)
        allpairs.append(dict(prog=prog,pred_exp=a["exp"],succ_exp=b["exp"],filt_pred=a["filt"],filt_succ=b["filt"],exptime_pred=a["exptime"],exptime_succ=b["exptime"],gap_min=gap,shift_arcsec=sh,pred_mjd=a["mjd"],pred_ra=a["ra"],pred_dec=a["dec"],succ_ra=b["ra"],succ_dec=b["dec"],roll_diff=abs(b["roll"]-a["roll"])))
    def q(v,qs): 
        s=sorted(v); return [round(float(s[min(len(s)-1,int(x*len(s)))]),3) for x in qs]
    summary.append(f"PROG {prog} n_exp={len(rows)} dates {rows[0]['start']} .. {rows[-1]['start']} filters={collections.Counter(r['filt'] for r in rows)} exptimes={collections.Counter(r['exptime'] for r in rows)}")
    summary.append(f"  ra range {min(r['ra'] for r in rows):.3f}..{max(r['ra'] for r in rows):.3f} dec {min(r['dec'] for r in rows):.3f}..{max(r['dec'] for r in rows):.3f}")
    summary.append(f"  gap_min pct[0,25,50,75,90,99]={q(gaps,[0,.25,.5,.75,.9,.99])} max={max(gaps):.1f}")
    summary.append(f"  shift_arcsec pct={q(shifts,[0,.25,.5,.75,.9,.99])} max={max(shifts):.1f}")
    summary.append(f"  pairs shift>60: {sum(s>60 for s in shifts)}  shift>60&gap<15: {sum(1 for s,g in zip(shifts,gaps) if s>60 and g<15)}  shift>60&gap<180: {sum(1 for s,g in zip(shifts,gaps) if s>60 and g<180)}")
    if prog=="1006":
        summary.append(f"  1006 exp ids with L4 cat keys: {len(keys & set(r['exp'] for r in rows))} / {len(rows)}")
    # transitions of interest
    summary.append(f"  transitions shift>60 or gap>60min:")
    for a,b,g,s in zip(rows,rows[1:],gaps,shifts):
        if s>60 or g>60:
            summary.append(f"    {a['exp']} -> {b['exp']} gap={g:.1f}min shift={s:.1f}arcsec filt {a['filt']}->{b['filt']} expt {a['exptime']}->{b['exptime']} rolldiff={abs(b['roll']-a['roll']):.3f}deg start {a['start']}")
    # segment drift for 1018: segment = exp id without last 4 digits before _
    if prog=="1018":
        segs=collections.defaultdict(list)
        for r in rows: segs[r["exp"][:13]].append(r)
        for k,v in sorted(segs.items()):
            summary.append(f"  1018 segment {k} n={len(v)} {v[0]['start']}..{v[-1]['start']} first-last shift={shift((v[0]['ra'],v[0]['dec']),(v[-1]['ra'],v[-1]['dec'])):.2f}arcsec roll {v[0]['roll']:.3f}->{v[-1]['roll']:.3f}")
with open(W+"pairs_consecutive.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(allpairs[0].keys())); w.writeheader(); w.writerows(allpairs)
open(W+"inventory_summary.txt","w").write("\n".join(summary)+"\n")
print("\n".join(summary))
