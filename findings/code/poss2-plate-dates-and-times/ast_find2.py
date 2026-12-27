"""Which bright asteroids fell on which POSS-II red plates (Horizons daily positions from Palomar, 675)."""
import sys,io,contextlib,re,json,urllib.request,urllib.parse,math,time
from concurrent.futures import ThreadPoolExecutor
a2=sys.argv[2]
with contextlib.redirect_stdout(io.StringIO()): exec(open(a2).read())
P=[x[4] for k,v in C.items() if k[1].startswith('POSSII') and 'Oschin' in k[0] for x in v]
def eph(n):
    q=dict(format='text',COMMAND=f"'{n};'",EPHEM_TYPE='OBSERVER',CENTER="'675@399'",START_TIME="'1986-01-01'",STOP_TIME="'1999-12-31'",STEP_SIZE="'2d'",QUANTITIES="'1,9'",ANG_FORMAT='DEG',CSV_FORMAT='YES',CAL_FORMAT='JD')
    for k in range(3):
        try:
            t=urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(q),timeout=40).read().decode(); b=t.split('$$SOE')[1].split('$$EOE')[0]
            return n,[(float(c[0]),float(c[3]),float(c[4]),float(c[5])) for c in (l.split(',') for l in b.strip().split('\n'))]
        except Exception as e: err=e; time.sleep(2)
    print(n,'FAILED',err); return n,[]
out=[]
with ThreadPoolExecutor(3) as ex:
    for n,E_ in ex.map(eph,range(136,236)):
        if not E_: continue
        for r in P:
            j=jd(r['UTobservation']); i=int((j-E_[0][0])/2)
            if not 0<=i<len(E_)-1: continue
            f=(j-E_[i][0])/2; dr=(E_[i+1][1]-E_[i][1]+180)%360-180; ra=E_[i][1]+f*dr; de=E_[i][2]+f*(E_[i+1][2]-E_[i][2]); c=math.cos(r_(de))
            x=((ra-float(r['RightAscension'])+180)%360-180)*c; y=de-float(r['Declination']); mot=math.hypot(dr*c,E_[i+1][2]-E_[i][2])/2*3600
            if max(abs(x),abs(y))<2.7: out.append(dict(ast=n,sv=r['Survey'],plate=r['plateID'],label=r['plateLabel'],ut=r['UTobservation'],mag=E_[i][3],mot=round(mot)))
json.dump(out,open('fresh_hits.json','w')); print(len(out)); 
import collections; print(collections.Counter((o["sv"],o["ut"][:4]) for o in out))
