"""One piece of sky (HEALPix level 4, nested, 13.4 square degrees) of Gaia DR4 by ranges of source_id, from the data center GAVO in Heidelberg.
usage: python gaia_tile.py NUMBER OUT.csv     about 20,000 stars; please one at a time. For search.py name the file g<NUMBER>.csv"""
import sys,subprocess
def load(n,out,level=4,tmo=170):
    s=1<<(35+2*(12-level))
    q=f"""select ra,dec,round(pmra,3) as pa,round(pmdec,3) as pd,round(pmra_error,3) as ea,round(pmdec_error,3) as ed,round(parallax,2) as p,round(phot_g_mean_mag,3) as g,round(phot_bp_mean_mag-phot_rp_mean_mag,3) as c
from gaia.dr4lite where source_id between {n*s} and {(n+1)*s-1}
and phot_g_mean_mag between 13 and 20.9 and pmra_error<0.35 and pmdec_error<0.35 and ruwe<1.4 and parallax-2*parallax_error<0.1 and abs(pmra)<9.5 and abs(pmdec)<9.5"""
    a=["curl","-s","-m",str(tmo),"-A","python-client/1.0","-w","%{http_code} %{time_total}s %{size_download}B","-o",out]
    for k,v in dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",MAXREC="400000",QUERY=q).items(): a+=["--data-urlencode",f"{k}={v}"]
    r=subprocess.run(a+["https://dc.g-vo.org/tap/sync"],capture_output=True,text=True); return r.stdout if r.returncode==0 else "broken off (curl %d): %s"%(r.returncode,r.stdout)          # curl prints 200 even if the answer breaks off in the middle
if __name__=="__main__":
    print(load(int(sys.argv[1]),sys.argv[2]),flush=True)
