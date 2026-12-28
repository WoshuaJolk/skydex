import json,urllib.request,urllib.parse,time,sys,os
des={}
for r in json.load(open('sentry.json'))['data']: des[r['des']]='sentry'
d=json.load(open('cad_earth_near.json')); f=d['fields'].index('des')
for r in d['data']: des.setdefault(r[f],'cad')
d=json.load(open('cad_moon_hit.json'))
for r in d['data']: des[r[0]]='moon' 
order=sorted(des,key=lambda k:{'moon':0,'cad':1,'sentry':2}[des[k]])
done=set()
if os.path.exists('orbits.jsonl'):
    for l in open('orbits.jsonl'): done.add(json.loads(l)['des'])
S={r['des']:float(r['ip']) for r in json.load(open('sentry.json'))['data']}
for d in sorted([d for d in done if d in S],key=lambda d:-S[d])[:40]:
    f='vi_'+d.replace(' ','_')+'.json'
    if os.path.exists(f) and os.path.getsize(f)>200: continue
    time.sleep(0.6)
    try: open(f,'w').write(urllib.request.urlopen('https://ssd-api.jpl.nasa.gov/sentry.api?des='+urllib.parse.quote(d),timeout=30).read().decode())
    except Exception as e: print('vi',d,e,flush=True); os.path.exists(f) and os.remove(f); time.sleep(8)
out=open('orbits.jsonl','a'); print(len(order),'objects',flush=True)
for i,k in enumerate(order):
    if k in done: continue
    time.sleep(0.3)
    u='https://ssd-api.jpl.nasa.gov/sbdb.api?'+urllib.parse.urlencode({'des':k,'cov':'mat','full-prec':1,'phys-par':1})
    for t in range(4):
        try:
            j=json.load(urllib.request.urlopen(u,timeout=30)); break
        except Exception as e: err=str(e); j=None; time.sleep(3*(t+1))
    if j is None or 'orbit' not in j: out.write(json.dumps({'des':k,'error':err if j is None else str(j)[:200]})+'\n'); continue
    o=j['orbit']; H=[p['value'] for p in j.get('phys_par',[]) if p['name']=='H']
    out.write(json.dumps({'des':k,'src':des[k],'full':j['object']['fullname'],'orbit_id':o['orbit_id'],'first':o['first_obs'],'last':o['last_obs'],'arc':o['data_arc'],'n':o['n_obs_used'],'cc':o['condition_code'],'moid':o['moid'],'H':H[0] if H else None,'epoch':o['epoch'],'elements':{e['name']:e['value'] for e in o['elements']},'model_pars':o.get('model_pars'),'cov':o.get('covariance')})+'\n'); out.flush()
    if i%200==0: print(i,k,flush=True)
print('done',flush=True)
