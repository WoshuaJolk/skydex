import json,urllib.request,time
for d in ("C/2026 W1","C/2026 X2","C/2026 X2-B"):
    rq=urllib.request.Request('https://data.minorplanetcenter.net/api/get-obs',data=json.dumps({"desigs":[d],"output_format":["ADES_DF"]}).encode(),headers={'Content-Type':'application/json'},method='GET')
    try:
        j=json.load(urllib.request.urlopen(rq,timeout=60)); x=j[0]['ADES_DF']; json.dump(x,open('obs_'+d.split()[-1]+'.json','w')); print(d,len(x),x[0]['obstime'],x[-1]['obstime'])
    except Exception as e: print(d,e, getattr(e,'read',lambda:b'')()[:300])
    time.sleep(1)
c=json.load(urllib.request.urlopen(urllib.request.Request('https://data.minorplanetcenter.net/api/obscodes',data=b'{}',headers={'Content-Type':'application/json'},method='GET'),timeout=60)); json.dump(c,open('obscodes.json','w')); print(len(c))
