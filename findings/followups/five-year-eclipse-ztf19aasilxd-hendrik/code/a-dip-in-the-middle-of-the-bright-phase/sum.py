import json,numpy as np
O=json.load(open('two.json'));print(len(O),'images')
for b,ps in(('zr',('normal','dark1','bright','dark2','after')),('zi',('dark1','after'))):
    o=[x for x in O if x['b']==b];ids=[k for k in o[0]['ref'] if sum(k in x['ref'] for x in o)>.7*len(o)];med={k:np.median([x['ref'][k] for x in o if k in x['ref']]) for k in ids}
    for x in o:x['s']=np.median([x['ref'][k]/med[k] for k in ids if k in x['ref']])
    # total flux of the star shape: scale by peak value is enough only at one sharpness, so the scale s uses peaks too
    N=np.median([x['one']/x['s'] for x in o if x['ph']=='after']);NA=np.median([x['A']/x['s'] for x in o if x['ph']=='after'])
    print(b,'scale stars',len(ids),'normal A',round(NA,1))
    for p in ps:
        q=[x for x in o if x['ph']==p];st=lambda k:(np.mean if 0 else np.median)([(x[k] if isinstance(k,str) else k(x))/x['s']/N for x in q]);er=lambda k:1.25*np.std([(x[k] if isinstance(k,str) else k(x))/x['s']/N for x in q],ddof=1)/len(q)**.5
        print('  %-6s n %2d seeing %.1f | one point %.3f+-%.3f | A %.3f+-%.3f B %.3f+-%.3f | mirror place %.3f+-%.3f | north %.3f south %.3f | chi2 drop B %.0f, mirror %.0f'%(p,len(q),np.median([x['fw'] for x in q]),st('one'),er('one'),st('A'),er('A'),st('B'),er('B'),st('Bm'),er('Bm'),st(lambda x:x['others'][0]),st(lambda x:x['others'][1]),sum(x['c1']-x['c2'] for x in q),sum(x['c1']-x['c2m'] for x in q)))
    C={}
    for x in o:
        for k,v in x['ctl'].items():C.setdefault(k,[]).append((x['ph'],v[0]/x['s']/N,v[1]/x['s']/N))
    for k,v in C.items():print('  control',k,'A',np.round(np.median([a[1] for a in v]),3),'false B by phase',{p:round(float(np.median([a[2] for a in v if a[0]==p])),3) for p in ps if any(a[0]==p for a in v)},'light by phase',{p:round(float(np.median([a[1]+a[2] for a in v if a[0]==p])),3) for p in ps if any(a[0]==p for a in v)})
