import json,sys,urllib.request,urllib.parse,time
num=sys.argv[1]
for t in range(5):
    try:
        req=urllib.request.Request('https://data.minorplanetcenter.net/api/get-obs',data=json.dumps({"desigs":[num],"output_format":["OBS80"]}).encode(),headers={'Content-Type':'application/json'},method='GET')
        d=json.loads(urllib.request.urlopen(req,timeout=300).read()); break
    except Exception as e: print('mpc retry',e); time.sleep(10)
json.dump(d,open(f'raw_{num}.json','w'))
q=urllib.parse.urlencode({'format':'json','COMMAND':f"'{num};'",'EPHEM_TYPE':'OBSERVER','CENTER':"'500@399'",'START_TIME':"'2014-01-01'",'STOP_TIME':"'2027-01-01'",'STEP_SIZE':"'1 d'",'QUANTITIES':"'19,20,24'",'CSV_FORMAT':'YES'})
for t in range(5):
    try: r=json.loads(urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+q,timeout=300).read())['result']; break
    except Exception as e: print('hz retry',e); time.sleep(10)
open(f'eph_{num}.txt','w').write(r)
print(num,'ok',len(d[0]['OBS80'].splitlines()))
