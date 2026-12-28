"""Asteroids on the awkward plates only (year-end exceptions, hour angle disagreeing). Horizons at the plates' own dates."""
import sys,io,contextlib,re,json,csv,urllib.request,urllib.parse,math,time
from concurrent.futures import ThreadPoolExecutor
imp,lst,tab=sys.argv[1:4]; sys.argv=[imp,lst]
with contextlib.redirect_stdout(io.StringIO()): exec(open(imp).read())
T={r['plateID']:r for r in csv.DictReader(open(tab))}
def want(r):
    y=int(r['listed_UT'][:4]); return r['status'].startswith('epoch and') or (r['shift_days'] and (r['shift_days']=='0')!=(y%4==1))
P=sorted([x[4] for v in C.values() for x in v if x[4]['plateID'] in T and want(T[x[4]['plateID']])],key=lambda r:jd(r['UTobservation'])); print('plates',len(P))
J=sorted({round(jd(r['UTobservation'])+.5,3) for r in P})
def eph(n):
    o=[]
    for a in range(0,len(J),45):
        q=dict(format='text',COMMAND=f"'{n};'",EPHEM_TYPE='OBSERVER',CENTER="'675@399'",TLIST=' '.join(f"'{j}'" for j in J[a:a+45]),TLIST_TYPE='JD',QUANTITIES="'1,3,9'",ANG_FORMAT='DEG',CSV_FORMAT='YES',CAL_FORMAT='JD')
        for k in range(3):
            try:
                b=urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(q),timeout=40).read().decode().split('$$SOE')[1].split('$$EOE')[0]
                for l in b.strip().split('\n'):
                    c=l.split(','); o.append((round(float(c[0]),3),float(c[3]),float(c[4]),math.hypot(float(c[5]),float(c[6]))*24,float(c[7])))
                break
            except Exception as e: time.sleep(2)
    return n,{x[0]:x for x in o}
out=[]; ok=0
with ThreadPoolExecutor(3) as ex:
    for n,E_ in ex.map(eph,range(3,260)):
        ok+=len(E_)==len(J)
        for r in P:
            e=E_.get(round(jd(r['UTobservation'])+.5,3))
            if e and abs((e[1]-float(r['RightAscension'])+180)%360-180)*math.cos(r_(e[2]))<2.6 and abs(e[2]-float(r['Declination']))<2.6 and 9.5<e[4]<15 and e[3]>90: out.append(dict(ast=n,sv=r['Survey'],plate=r['plateID'],label=r['plateLabel'],ut=r['UTobservation'],mag=e[4],mot=round(e[3])))
json.dump(out,open('target_hits.json','w')); print('asteroids complete',ok,'pairs',len(out),'on plates',len({o['plate'] for o in out}))
