import sys,time; from detail import *
import urllib.request,urllib.parse
def line(des,T,b=4):
    o=Obj(load()[des]); o.split(max(T,o.t0+400)); keep=[k for k in range(o.res.shape[1]) if np.abs(o.res[:,k]).max()>0]; o.B=np.c_[o.dir,o.res[:,keep]]; z=np.linspace(-4.5,4.5,400); s,A=o.states(z); r=run(s,o.t0,A,tstart=T-32,t1=T+32,nth=1); best=None
    for g in sorted(segments(r,z,b,1e-8),key=lambda g:g[1])[:6]:
        q=home(o,b,g)
        if q and (best is None or q['d0']<best['d0']): best=q
    return o,best
def ask(el,ep,t0,t1,step,center):
    q={'format':'json','COMMAND':"';'",'OBJECT':"'TEST'",'EPOCH':"'%.6f'"%ep,'ECLIP':"'J2000'",'EC':"'%.15f'"%el[0],'QR':"'%.15f'"%el[1],'TP':"'%.12f'"%el[2],'OM':"'%.13f'"%el[3],'W':"'%.13f'"%el[4],'IN':"'%.13f'"%el[5],'H':"'25.3'",'G':"'0.15'",'OBJ_DATA':"'NO'",'MAKE_EPHEM':"'YES'",'EPHEM_TYPE':"'VECTORS'",'CENTER':"'%s'"%center,'START_TIME':"'JD%.6f'"%t0,'STOP_TIME':"'JD%.6f'"%t1,'STEP_SIZE':"'%s'"%step,'REF_PLANE':"'FRAME'",'OUT_UNITS':"'KM-S'",'VEC_TABLE':"'2'",'CSV_FORMAT':"'YES'"}
    j=json.load(urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(q),timeout=50)); r=j.get('result','')
    if '$$SOE' not in r: print(r[-700:]); return None
    return np.array([[float(x) for x in (l.split(',')[:1]+l.split(',')[2:8])] for l in r.split('$$SOE')[1].split('$$EOE')[0].strip().split('\n')])
if __name__=='__main__':
    import glob; X=[]
    for f in glob.glob('deep_?.jsonl'):
        for l in open(f): X+=[x for x in json.loads(l)['res'] if x['P']>0]
    X.sort(key=lambda x:-x['P']); have={json.loads(l)['des'] for l in open('horizons_check.jsonl')} if os.path.exists('horizons_check.jsonl') else set(); T0=time.time(); out=open('horizons_check.jsonl','a')
    for x in X[:int(sys.argv[1])]:
        if x['des'] in have: continue
        if time.time()-T0>42: break
        des=x['des']; o,q=line(des,x['best']['t'])
        if q is None: print(des,'no line'); continue
        el=(o.x0+o.B@(q['c']*q['e']))[:6]; s,A=par2state(o,el[None] if len(o.x0)==6 else (o.x0+o.B@(q['c']*q['e']))[None]); m=run(s,o.t0,A,tstart=q['t']-2,t1=q['t']+2,thr=2e6); m=m[m['body']==4]
        h=ask(el,o.t0,q['t']-.03,q['t']+.03,'86','500@301'); time.sleep(.6)
        if h is None: continue
        d=np.linalg.norm(h[:,1:4],axis=1); i=d.argmin(); r=dict(des=des,mine=float(m['dmin'].min()),nasa=float(d[i]),t=cal(h[i,0]),A2=bool(A.any())); out.write(json.dumps(r)+'\n'); out.flush(); print('%-10s mine %.0f km, NASA Horizons %.0f km from Moon centre, %s %s'%(des,r['mine'],r['nasa'],r['t'],'(has sunlight push)' if r['A2'] else ''),flush=True)
