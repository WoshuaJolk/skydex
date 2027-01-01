"""Run one ADQL query as an async TAP job and save CSV. usage: tapjob.py BASE OUT QUERY [maxwait_s]"""
import sys,time,requests,re
base,out,q=sys.argv[1:4]; mw=float(sys.argv[4]) if len(sys.argv)>4 else 400
s=requests.Session(); s.headers['User-Agent']='tapjob-script'
for w in (0,60,120):
    time.sleep(w)
    r=s.post(base+'/async',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q,PHASE='RUN'),allow_redirects=False,timeout=90)
    if r.status_code in (200,303): break
    print('submit',r.status_code)
else: sys.exit('gave up')
u=r.headers.get('Location') or re.search(r'href="([^"]+)"',r.text).group(1)
t=time.time(); d=3
while time.time()-t<mw:
    try: p=s.get(u+'/phase',timeout=60).text.strip()
    except requests.RequestException: p='?'
    if p in('COMPLETED','ERROR','ABORTED'): break
    time.sleep(d); d=min(d*1.5,20)
print(out,p,round(time.time()-t),'s')
r=s.get(u+('/results/result' if p=='COMPLETED' else '/error'),timeout=120)
open(out,'wb').write(r.content); s.delete(u,timeout=60)
print(r.content.count(b'\n'),'lines',r.content[:600].decode('utf8','replace'))
