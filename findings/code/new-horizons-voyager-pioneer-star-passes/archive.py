# Runs queries on the public Gaia archive, several at once. Each result is saved as a CSV file.
import time,urllib.request,urllib.parse,urllib.error,concurrent.futures as cf
B='https://gea.esac.esa.int/tap-server/tap/async'
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
op=urllib.request.build_opener(NoRedirect)
def submit(q):
    d=urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=q)).encode()
    for k in range(12):
        try: return op.open(B,d,timeout=60).headers['Location']
        except urllib.error.HTTPError as e:
            if e.code in(301,302,303): return e.headers['Location']
            time.sleep(3+2*k)
        except Exception: time.sleep(3+2*k)
    raise RuntimeError('the archive did not accept the query')
def run(name,q,limit=600):
    t=time.time(); u=submit(q); p='?'
    while time.time()-t<limit:
        try: p=urllib.request.urlopen(u+'/phase',timeout=30).read().decode().strip()
        except Exception: p='?'
        if p in('COMPLETED','ERROR','ABORTED'): break
        time.sleep(2)
    if p!='COMPLETED': return name,p,0
    for k in range(4):
        try: b=urllib.request.urlopen(u+'/results/result',timeout=300).read(); break
        except Exception: time.sleep(3)
    open(name+'.csv','wb').write(b); return name,p,b.count(b'\n')-1
def many(Q,w=8):
    out={}
    with cf.ThreadPoolExecutor(w) as ex:
        for r in ex.map(lambda kv:run(*kv),Q.items()): out[r[0]]=r[1:]; print(*r,flush=True)
    if any(v[0]!='COMPLETED' for v in out.values()): raise SystemExit('some queries failed: '+str([k for k,v in out.items() if v[0]!='COMPLETED']))
    return out
