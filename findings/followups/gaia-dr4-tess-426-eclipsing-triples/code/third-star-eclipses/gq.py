"""ADQL query against the Gaia archive as an asynchronous job; caches CSV."""
import requests,time,os,re
U='https://gea.esac.esa.int/tap-server/tap/async'
def q(a,out=None,n=2,wait=400):
    if out and os.path.exists(out):return open(out).read()
    for i in range(n):
        try:
            r=requests.post(U,data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=a),timeout=60,allow_redirects=False);j=r.headers.get('Location')
            if not j:print(r.status_code,re.sub('<[^>]*>|\\s+',' ',r.text)[-200:]);time.sleep(20);continue
            t0=time.time()
            while time.time()-t0<wait:
                p=requests.get(j+'/phase',timeout=60).text.strip()
                if p in('COMPLETED','ERROR','ABORTED'):break
                time.sleep(5)
            if p=='COMPLETED':
                t=requests.get(j+'/results/result',timeout=170).text
                if out:open(out,'w').write(t)
                return t
            print(p,re.sub('<[^>]*>|\\s+',' ',requests.get(j+'/error',timeout=60).text)[-300:])
        except Exception as e:print(repr(e)[:100])
        time.sleep(10)
