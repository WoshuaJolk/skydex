import sys,time,glob; from risk import *
obs=load(); k,m=int(sys.argv[1]),int(sys.argv[2]); fs=sorted(glob.glob('vi_*.json')); fs=[f for f in fs if f[3:-5].replace('_',' ') in obs]
fs.sort(key=lambda f:-float(json.load(open(f))['summary']['ip'])); T=time.time()
for f in fs[k::m]:
    if time.time()-T>40: break
    d=f[3:-5].replace('_',' '); j=json.load(open(f)); vi={}
    for v in j['data']: vi[v['date'][:7]]=vi.get(v['date'][:7],0)+float(v['ip'])
    try: o=Obj(obs[d]); t=time.time(); res=analyse(o,b=5,cut=3e-6)
    except Exception as e: print(d,'ERR',repr(e)); continue
    L=[d+' arc %s d, %.1fs'%(j['summary']['darc'][:6],time.time()-t)]
    for y in sorted(vi,key=lambda y:-vi[y])[:2]:
        if int(y[:4])<=2100 and vi[y]>3e-6: q=sum(r['P'] for r in res if abs(r['t']-jd(int(y[:4]),int(y[5:]),15))<20); L.append('   %s NASA %.2e  mine %.2e  ratio %.2f'%(y,vi[y],q,q/vi[y]))
    print('\n'.join(L),flush=True)
