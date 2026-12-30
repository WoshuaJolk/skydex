"""tap.py out.csv "ADQL": Gaia archive query through the asynchronous queue (the synchronous one is often full)."""
import sys,time,requests
U='https://gea.esac.esa.int/tap-server/tap/async'
def tap(q,out,limit=100):
    t=time.time()
    while time.time()-t<limit:
        try:
            r=requests.post(U,data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=q),timeout=25,allow_redirects=False);u=r.headers['Location'];break
        except Exception as e:time.sleep(2)
    while time.time()-t<limit:
        p=requests.get(u+'/phase',timeout=20).text.strip()
        if p in('COMPLETED','ERROR','ABORTED'):break
        time.sleep(1.5)
    r=requests.get(u+('/results/result' if p=='COMPLETED' else '/error'),timeout=60);print(p,len(r.text.splitlines()),round(time.time()-t),'s')
    if p!='COMPLETED':print(r.text[:400]);return False
    open(out,'w').write(r.text);return True
if __name__=='__main__':tap(sys.argv[2],sys.argv[1])
