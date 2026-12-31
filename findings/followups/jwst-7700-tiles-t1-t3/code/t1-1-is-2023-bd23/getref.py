import urllib.request,urllib.parse,time
def hz(cmd,start,stop,step):
    q=dict(format="text",COMMAND=f"'{cmd}'",OBJ_DATA="'NO'",MAKE_EPHEM="'YES'",EPHEM_TYPE="'VECTORS'",CENTER="'500@0'",START_TIME=f"'{start}'",STOP_TIME=f"'{stop}'",STEP_SIZE=f"'{step}'",OUT_UNITS="'AU-D'",REF_PLANE="'FRAME'",VEC_TABLE="'2'",CSV_FORMAT="'YES'",TIME_TYPE="'TDB'")
    t=urllib.request.urlopen(urllib.request.Request("https://ssd.jpl.nasa.gov/api/horizons.api?"+urllib.parse.urlencode(q),headers={"User-Agent":"skydex-analysis"}),timeout=120).read().decode()
    if "$$SOE" not in t: print(cmd,t[-600:]); return []
    return [[c.strip() for c in l.split(",")][:8] for l in t.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()]
for n,c,s in (("sun","10","5d"),("jupiter","5","10d"),("saturn","6","10d"),("uranus","7","10d"),("neptune","8","10d"),("earth","399","1d")):
    R=hz(c,"2022-12-01","2027-10-01",s); open(f"ref/{n}.csv","w").write("jd,x,y,z,vx,vy,vz\n"+"\n".join(",".join([r[0]]+r[2:8]) for r in R)); print(n,len(R)); time.sleep(1)
J=[]
for a,b in (("2023-01-15","2023-02-15"),("2026-07-01","2026-07-25")): J+=hz("-170",a,b,"3h"); time.sleep(1)
F=hz("-170","2027-07-01","2027-08-05","1d"); J+=F; open("ref/roman.csv","w").write("jd,x,y,z,vx,vy,vz\n"+"\n".join(",".join([r[0]]+r[2:8]) for r in J)); print("jwst",len(J),"of 2027:",len(F))
