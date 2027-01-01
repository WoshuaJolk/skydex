import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import csv, math, collections, subprocess
ROOT="the project root"; W=ROOT+"/work/muse_1061persistence/"
os.makedirs(W, exist_ok=True)
def shift(a,b):
    return math.hypot((float(b["ra_ref"])-float(a["ra_ref"]))*3600*math.cos(math.radians(float(a["dec_ref"]))), (float(b["dec_ref"])-float(a["dec_ref"]))*3600)
rows=list(csv.DictReader(open(ROOT+"/data/index/exposures_1061.csv")))
rows.sort(key=lambda r: float(r["mjd_mid"]))
print("1061 rows", len(rows), collections.Counter(r["filt"] for r in rows), collections.Counter(r["exptime"] for r in rows))
print("dates", rows[0]["start"], rows[-1]["start"], "span_d", float(rows[-1]["mjd_mid"])-float(rows[0]["mjd_mid"]))
for pat in ["roman/public/1061/L4/.*_f213_cat.parquet","roman/public/1061/L4/.*_f062_cat.parquet","roman/public/1061/L4/.*_f106_cat.parquet","roman/public/1061/L4/.*_f158_cat.parquet","roman/public/1061/L4/.*_f146_cat.parquet","roman/public/1061/L4/.*_grism_cat.parquet"]:
    rc=subprocess.run(["grep","-c",pat,ROOT+"/data/index/keys.tsv"],capture_output=True,text=True)
    print(pat, rc.stdout.strip())
lines=[]
lines.append("1061 rows %d filters %s exptimes %s" % (len(rows), dict(collections.Counter(r["filt"] for r in rows)), dict(collections.Counter(r["exptime"] for r in rows))))
lines.append("dates %s to %s span_d %.4f" % (rows[0]["start"], rows[-1]["start"], float(rows[-1]["mjd_mid"])-float(rows[0]["mjd_mid"])))
for i,(a,b) in enumerate(zip(rows,rows[1:])):
    gap=(float(b["mjd_mid"])-float(a["mjd_mid"]))*1440; s=shift(a,b)
    lines.append("%d %s -> %s %s->%s gap=%.2fmin shift=%.1farcsec expt %s->%s" % (i,a["exp"],b["exp"],a["filt"],b["filt"],gap,s,a["exptime"],b["exptime"]))
open(W+"inventory_summary.txt","w").write("\n".join(lines)+"\n")
trans=[(a,b) for a,b in zip(rows,rows[1:]) if a["filt"]!=b["filt"]]
print("filter transitions")
for a,b in trans:
    print(a["exp"],"->",b["exp"],a["filt"],"->",b["filt"],"gap=%.2f"%( (float(b["mjd_mid"])-float(a["mjd_mid"]))*1440),"shift=%.1f"%shift(a,b))
sep=[i for i,(a,b) in enumerate(zip(rows,rows[1:])) if shift(a,b)>60]
print("separated steps (>60arcsec):", len(sep), "of", len(rows)-1)
