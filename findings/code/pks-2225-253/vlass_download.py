import requests,concurrent.futures as cf
uris=[l.split(',')[0] for l in open('uris.csv') if '.tt0.subim.fits' in l]
def f(i):
 for host in ('https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync','https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync'):
  try:
   r=requests.get(host,params=dict(ID=uris[i],CIRCLE='337.1294 -25.13185 0.012'),timeout=20)
   print(i,r.status_code,len(r.content),r.content[:150],flush=True)
   if r.content.startswith(b'SIMPLE'):
    open(f'v{i+1}.fits','wb').write(r.content);return
   break
  except Exception as e:print(e)
list(cf.ThreadPoolExecutor().map(f,range(len(uris))))
