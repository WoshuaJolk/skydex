import json,sys,urllib.request,urllib.parse,numpy as np
num=sys.argv[1]; d=json.load(open(sys.argv[2])); o=d[0]['OBS80'].splitlines()
ST={'T05','T08','W68','M22','R17','I41'}
rows=[]
for l in o:
    st=l[77:80]; m=l[65:70].strip(); b=l[70]
    if st not in ST or not m or b not in 'ocrg' or l[14] in 'sSvVrR': continue
    y=int(l[15:19]); mo=int(l[20:22]); day=float(l[23:32])
    if y<2014: continue
    from datetime import datetime,timedelta
    jd=(datetime(y,mo,1)-datetime(2000,1,1,12)).total_seconds()/86400+2451545.0+day-1
    prec=len(m.split('.')[1]) if '.' in m else 0
    rows.append((jd,float(m),b,st,prec))
print(len(rows))
jds=[r[0] for r in rows]; geo=[]
for i in range(0,len(jds),60):
    tl=' '.join(f'{x:.6f}' for x in jds[i:i+60])
    q=urllib.parse.urlencode({'format':'json','COMMAND':f"'{num};'",'EPHEM_TYPE':'OBSERVER','CENTER':"'500@399'",'TLIST':tl,'TLIST_TYPE':'JD','TIME_TYPE':'UT','QUANTITIES':"'19,20,24'",'CSV_FORMAT':'YES'})
    import time
    for _try in range(5):
        try: t=json.loads(urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+q,timeout=120).read())['result']; break
        except Exception: time.sleep(5)
    for ln in t.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines():
        p=[x.strip() for x in ln.split(',')]
        nums=[x for x in p[1:] if x.replace('.','',1).replace('-','',1).replace('E','',1).replace('+','',1).isdigit()]
        geo.append([float(x) for x in nums[-6:]])
print(len(geo),geo[0])
json.dump({'rows':rows,'geo':geo},open(f'obs_{num}.json','w'))
