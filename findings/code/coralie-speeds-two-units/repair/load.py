"""Loads the tables of speeds, one star at a time, 6 s apart; stops at the first refusal. Prints no speed.   load.py TABLE ..."""
import csv,sys,os,time,shutil,urllib.request,urllib.parse,urllib.error
B='https://spectroscopy-webapp-pg.obsuksprd2.unige.ch/'; os.makedirs('tables',exist_ok=True); n=bad=0
for T in sys.argv[1:]:
    for r in csv.DictReader(open(T)):
        f='tables/'+r['file']
        if os.path.exists(f): continue
        u=B+'target/%s/timeseries/radial-velocities?'%urllib.parse.quote(r['name'],safe='')+urllib.parse.urlencode(dict(limit='20000',filters='{}',sort='{}'))
        try: raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'catalog-check/1.0','Accept':'application/json'}),timeout=120).read()
        except urllib.error.HTTPError as e:
            print(r['name'],'HTTP',e.code,flush=True)
            if e.code!=404: sys.exit('stop')
            raw=b'{}'
        except Exception as e:
            bad+=1; print(r['name'],type(e).__name__,flush=True); time.sleep(30)
            if bad>1: sys.exit('stop')
            continue
        open(f,'wb').write(raw); n+=1; time.sleep(6)
        if n%25==0: print(n,'loaded',time.strftime('%H:%M:%S',time.gmtime()),flush=True)
print('done',n)
