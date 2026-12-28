"""aq(sql): one query to the Gaia archive copy at AIP (no account), as a list of dicts"""
import io,re,time,requests
from astropy.io.votable import parse_single_table
U='https://gaia.aip.de/tap/async'
def aq(s,tries=3):
    for k in range(tries):
        try:
            r=requests.post(U,data=dict(REQUEST='doQuery',LANG='ADQL',QUERY=s,PHASE='RUN'),timeout=60);r.raise_for_status();u=r.url
            while True:
                p=re.search(r'<uws:phase>(\w+)',requests.get(u,timeout=60).text)[1]
                if p=='COMPLETED':break
                if p in('ERROR','ABORTED'):raise RuntimeError(p)
                time.sleep(1.5)
            t=parse_single_table(io.BytesIO(requests.get(u.rstrip('/')+'/results/votable',timeout=300).content)).to_table(use_names_over_ids=True)
            return [{n:('' if str(r[n]) in('--','nan','None','masked') else str(r[n])) for n in t.colnames} for r in t]
        except Exception as e:err=e;time.sleep(3)
    raise RuntimeError(repr(err)[:300])
