from cal import *; import urllib.request,urllib.parse
RR=roads(); print('roads',list(RR))
def hor(el,ep,days):
    q={'format':'json','COMMAND':"';'",'OBJECT':"'TEST'",'EPOCH':"'%.6f'"%ep,'ECLIP':"'J2000'",'EC':"'%.12f'"%el[0],'QR':"'%.12f'"%el[1],'TP':"'%.9f'"%el[2],'OM':"'%.10f'"%el[3],'W':"'%.10f'"%el[4],'IN':"'%.10f'"%el[5],'H':"'15'",'G':"'0.15'",'OBJ_DATA':"'NO'",'MAKE_EPHEM':"'YES'",'EPHEM_TYPE':"'OBSERVER'",'CENTER':"'500@399'",'TLIST':"'"+"' '".join('%.6f'%x for x in days)+"'",'TIME_TYPE':"'TT'",'QUANTITIES':"'1,20,23'",'ANG_FORMAT':"'DEG'",'CSV_FORMAT':"'YES'"}
    r=json.load(urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(q),timeout=50))['result']
    if '$$SOE' not in r: print(r[-500:]); return []
    return [[p.strip() for p in l.split(',')] for l in r.split('$$SOE')[1].split('$$EOE')[0].strip().split('\n')]
b,R=RR['X2_1200_1']
for T,days in ((jd(2027,4,15),[jd(2027,2,15),jd(2027,3,16)]),(jd(2028,1,1),[jd(2027,3,15),jd(2027,5,15)])):
    S,T0=start(b,np.array([b['ia']]),np.array([T]),None,R); t=jd(2026,12,28); s=goto(S,T0[0],np.zeros(3),t)[0]
    a2=back(S[0],T0[0],t); print('piece arriving',cal(T)[:10],'| my code vs ASSIST after %.0f years: %.0f km'%((t-T0[0])/365.25,np.linalg.norm(s[:3]-a2[:3])))
    e,q,w,om,i=osc(s,t); y=s-sun(t); r=np.linalg.norm(y[:3]); 
    if e<1: aa=q*AU/(1-e); E=2*np.pi-np.arccos((1-r/aa)/e); tp=t+(2*np.pi-(E-e*np.sin(E)))*np.sqrt(aa**3/GMS)
    H=hor((e,q,tp,om,w,i),t,days)
    for dd,l in zip(days,H):
        x=sky(goto(s,t,np.zeros(3),dd)[None][:,0],dd); num=[p for p in l if p.replace('.','').replace('-','').replace('+','').isdigit()]; print('  ',cal(dd)[:10],'mine %.4f %+.4f sun %.1f'%(x[0][0],x[1][0],x[4][0]),'| Horizons',l[1:])
