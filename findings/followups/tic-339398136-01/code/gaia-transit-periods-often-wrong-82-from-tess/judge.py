# TESS periods against Gaia's own measurements: do Gaia's faint points fall into the transits that TESS predicts?
import json,csv,os,sys,numpy as np
def gaia(i):
    t,y,e=[],[],[]
    for r in csv.DictReader(open(f'ep/{i}.csv')):
        try: a,b,c=float(r['g_obs_time']),float(r['g_flux']),float(r['g_flux_error'])
        except ValueError: continue
        if b>0: t.append(a+2455197.5); y.append(b); e.append(c)
    t,y,e=map(np.array,(t,y,e)); m=np.median(y); y=y/m-1; e=e/m; s=1.4826*np.median(abs(y-np.median(y))); return t,y*1e6,np.hypot(e,max(s*.7,3e-4))*1e6
def check(i,P,T0,dur,rng):
    if not os.path.exists(f'ep/{i}.csv'): return None
    t,y,e=gaia(i); y=np.maximum(y,-3e5); w=1/e**2; h=dur/48*.9
    def d(T): m=abs((t-T+P/2)%P-P/2)<h; return (m.sum(),-(y*w)[m].sum()/w[m].sum()) if m.any() else (0,0)
    n,a=d(T0); N=[d(T0+x*P) for x in rng.uniform(.05,.95,2000)]; s=np.array([k**.5*b for k,b in N]); return n,a,float(np.mean(s>=n**.5*a)),len(t)
def run(fz,ft):
    Z=json.load(open(fz)); R={r['g']['source_id']:r for r in json.load(open(ft))}; rng=np.random.default_rng(5); o=[]
    for i,q in Z.items():
        if not isinstance(q,dict): continue
        g=R[i]['g']; c=check(i,q['P'],q['T0'],q['dur'],rng); dg=float(g['transit_depth'])*1e3; pg=float(g['transit_period']); good=q['z']>=8 and q['z2']>=6 and q['n']>=3 and q['pos']>=.7 and abs(q['oe'])<4 and .25<q['depth']/dg<1.7
        o.append(dict(id=i,tic=R[i]['tic'],G=float(g['phot_g_mean_mag']),Pg=pg,npt=int(g['num_in_transit']),dg=dg,good=bool(good),same=abs(q['P']/pg-1)<2e-3,ng=c[0] if c else None,ag=c[1] if c else None,p=c[2] if c else None,**{k:q[k] for k in('P','T0','dur','depth','z','z2','n','pos','oe','sectors')}))
    return o
if __name__=='__main__':
    from match import O
    TR={x[0]:x for x in O}
    if os.path.exists('zK.json'):
        k=run('zK.json','ticK.json'); g=[x for x in k if x['good']]; r=lambda x:TR[x['id']][8]; ok=lambda x:any(abs(x['P']/r(x)-1)<2e-3 for _ in(0,)); ha=lambda x:min(abs(x['P']/r(x)/q-1) for q in(.5,2,1/3,3))<2e-3
        print('CONTROL: known planets searched',len(k),'pass',len(g),'right',sum(map(ok,g)),'half/double/third',sum(map(ha,g)),'wrong',[(TR[x['id']][6],round(x['P'],4),round(r(x),4),round(x['z'],1)) for x in g if not ok(x) and not ha(x)]); t=[x for x in g if x['p'] is not None]; print('  Gaia check p<0.01: right periods %d of %d; others %s'%(sum(x['p']<.01 for x in t if ok(x)),sum(map(ok,t)),[(TR[x['id']][6],x['p'],x['ng']) for x in t if not ok(x)]))
    a=run('z.json','tic.json'); g=[x for x in a if x['good']]; t=[x for x in g if x['p'] is not None]; print('GAIA-ONLY: searched',len(a),'pass',len(g),'| same period as Gaia',sum(x['same'] for x in g),'| with Gaia check',len(t),'p<0.01:',sum(x['p']<.01 for x in t)); json.dump(a,open('judged.json','w'),default=float)
    for x in sorted(g,key=lambda x:-x['z'])[:12]: print(x['tic'],'G %.1f Gaia P %.4f n %d | TESS P %.5f z %.0f n %d depth %.0f/%.0f | Gaia check n %s p %s'%(x['G'],x['Pg'],x['npt'],x['P'],x['z'],x['n'],x['depth'],x['dg'],x['ng'],x['p']))
