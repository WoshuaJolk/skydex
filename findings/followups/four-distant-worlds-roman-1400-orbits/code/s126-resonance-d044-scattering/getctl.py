# barycentric vectors of the control objects from JPL Horizons, epoch JD 2461398.8 TDB
import urllib.request,urllib.parse,json,time,re
N=['2011 US411','2013 UB17','2004 VU130','2013 SU100','1999 CX131','2001 YH140','2003 YW179','2013 UM17','2004 SB60','2012 UN177','2004 VH131','2015 RW245','2003 QW113','2007 LH38','2008 JO41','2007 TC434']; out={}
for n in N:
    time.sleep(1.5); p={'format':'json','COMMAND':f"'DES={n};'",'OBJ_DATA':"'YES'",'MAKE_EPHEM':"'YES'",'EPHEM_TYPE':"'VECTORS'",'CENTER':"'500@0'",'REF_PLANE':"'FRAME'",'REF_SYSTEM':"'ICRF'",'OUT_UNITS':"'AU-D'",'VEC_TABLE':"'2'",'CSV_FORMAT':"'YES'",'TLIST':"'2461398.8'",'TIME_TYPE':"'TDB'"}
    t=json.loads(urllib.request.urlopen(urllib.request.Request('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(p),headers={'User-Agent':'skydex-analysis'}),timeout=90).read())['result']
    if '$$SOE' not in t: print(n,'NO VECTORS',t[:300]); continue
    v=[x.strip() for x in t.split('$$SOE')[1].split('$$EOE')[0].split(',')]; out[n]=[float(x) for x in v[2:8]]; arc=re.findall(r'data arc.*?(\d{4}-\S+ to \d{4}-\S+)',t); ds=re.findall(r'# obs: *(\d+) *\(([^)]*)\)',t); print(n,re.findall(r'Target body name: *(.*?) *\{',t),ds,arc,v[0])
json.dump({'epoch_jd_tdb':2461398.8,'frame':'ICRF barycentre au au/day','source':'JPL Horizons','bodies':out},open('data/controls.json','w'),indent=1); print(len(out))
