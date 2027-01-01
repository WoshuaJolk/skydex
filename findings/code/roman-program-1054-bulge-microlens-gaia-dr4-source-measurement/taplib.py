import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import io, time, datetime
import pandas as pd, requests
TAP="https://gea.esac.esa.int/tap-server/tap/sync"
HDR={"User-Agent":"sky-bulgemicrolensdr4/1.0 public-data read-only TAP"}
def log(cachedir,msg):
    line="["+datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")+"] "+msg
    print(line,flush=True)
    open(os.path.join(cachedir,"tap_log.txt"),"a").write(line+"\n")
def tap(cachedir,name,adql,tries=3,timeout=120,maxrec=500000):
    adql_path=os.path.join(cachedir,name+".adql.txt")
    csv_path=os.path.join(cachedir,name+".csv")
    if os.path.exists(csv_path):
        log(cachedir,name+" CACHE-HIT")
        try: return pd.read_csv(csv_path),"CACHE"
        except Exception as e: log(cachedir,name+" cache unreadable %s"%(e,))
    open(adql_path,"w").write(adql+"\n")
    last="not attempted"
    for a in range(tries):
        try:
            r=requests.post(TAP,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC=str(maxrec),QUERY=adql),headers=HDR,timeout=timeout)
            txt=r.text
            if r.status_code!=200 or txt.lstrip().startswith("<") or "QUERY_STATUS" in txt[:2000] and "ERROR" in txt[:2000]:
                last="HTTP %d head=%r"%(r.status_code,txt[:250]); log(cachedir,name+" attempt%d "%(a+1)+last); time.sleep(5*(a+1)); continue
            df=pd.read_csv(io.StringIO(txt))
            df.to_csv(csv_path,index=False)
            log(cachedir,"%s OK n=%d cols=%s"%(name,len(df),",".join(map(str,df.columns))))
            return df,"OK"
        except Exception as e:
            last="%s: %s"%(type(e).__name__,e); log(cachedir,name+" attempt%d FAIL "%(a+1)+last); time.sleep(5*(a+1))
    log(cachedir,name+" UNAVAILABLE after %d attempts :: %s"%(tries,last))
    return None,"UNAVAILABLE: "+last
