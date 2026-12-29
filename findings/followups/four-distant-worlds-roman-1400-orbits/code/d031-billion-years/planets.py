# barycentric ICRF vectors from JPL Horizons at the epoch of the published orbit, plus elements of the controls
import urllib.request,urllib.parse,json,time,re
E='2461398.8'
def q(cmd,extra):
    time.sleep(1.5); p={'format':'json','COMMAND':f"'{cmd}'",'OBJ_DATA':"'YES'",'MAKE_EPHEM':"'YES'",'EPHEM_TYPE':"'VECTORS'",'CENTER':"'500@0'",'REF_PLANE':"'FRAME'",'REF_SYSTEM':"'ICRF'",'OUT_UNITS':"'AU-D'",'VEC_TABLE':"'2'",'CSV_FORMAT':"'YES'",'TLIST':f"'{E}'",'TIME_TYPE':"'TDB'",**extra}
    return json.loads(urllib.request.urlopen(urllib.request.Request('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(p),headers={'User-Agent':'skydex-analysis'}),timeout=90).read())['result']
out={}
for n,c in (('Sun','10'),('Jupiter','5'),('Saturn','6'),('Uranus','7'),('Neptune','8'),('SY99','DES=2013 SY99;'),('Sedna','DES=90377;'),('VP113','DES=2012 VP113;'),('Pluto','9')):
    if not c: continue
    t=q(c,{})
    if '$$SOE' not in t: print(n,'NO VECTORS',t[:600]); continue
    v=[x.strip() for x in t.split('$$SOE')[1].split('$$EOE')[0].split(',')]; out[n]=[float(x) for x in v[2:8]]; print(n,v[0],out[n][:3],re.findall(r'Target body name:.*?\{?.*',t)[0][:70])
json.dump({'epoch_jd_tdb':float(E),'frame':'ICRF, solar-system barycentre, au, au/day','source':'JPL Horizons','bodies':out},open('data/bodies.json','w'),indent=1)
