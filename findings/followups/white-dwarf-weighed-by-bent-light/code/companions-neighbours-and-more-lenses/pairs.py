#!/usr/bin/env python3
"""The recipe of the parent entry (weigh.py, unchanged) on more stars.
python3 pairs.py distant [n]    pairs of distant stars that cannot bend light: is the light correction right?      (distant_pairs.csv, 80 pairs, about 25 minutes, mostly downloads)
python3 pairs.py lenses  [n]    every usable faint lens that Gaia saw passing a star: measured against expected mass  (lenses.csv, 21 lenses, about 8 minutes)
Needs numpy, scipy, astropy, requests. Gaia files are kept in ./gaia_cache. Catalogue values come from Gaia DR4 at ESA."""
import sys,os,csv,io,time; HERE=os.path.dirname(os.path.abspath(__file__)); PARENT=os.path.join(HERE,'../../../../code/white-dwarf-weighed-by-bent-light/'); sys.path.insert(0,PARENT)
import numpy as np,requests,weigh as W
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
_lib=None
def lib():
    global _lib
    if _lib is None: _lib=W.Library()
    return _lib
def visits(pair):
    """returns T (one row per passage, same cuts as published), ra0, dec0"""
    L=lib(); ra0,dec0,V=W.read_visits(pair['star']); ids=sorted(V); flat={k:np.concatenate([[r[k] for r in V[i]['rows']] for i in ids]) for k in('t','psi')}; cut=np.cumsum([0]+[len(V[i]['rows']) for i in ids])
    pe,pn=W.parallax_vector(ra0,dec0,flat['t']); s,c=np.sin(flat['psi']),np.cos(flat['psi']); pos={k:W.track(pair[k],ra0,dec0,flat['t'],pe,pn) for k in('lens','back')}
    off={k:((q[0]-pos['back'][0])*s+(q[1]-pos['back'][1])*c,(q[0]-pos['back'][0])*c-(q[1]-pos['back'][1])*s) for k,q in pos.items()}; across=-(pos['back'][0]*c-pos['back'][1]*s); rec=[]
    for j,i in enumerate(ids):
        m,v,ac=slice(cut[j],cut[j+1]),V[i],np.array([r['ac'] for r in V[i]['rows']])
        z=W.correct_visit(L,v,off['lens'][0][m],off['lens'][1][m],np.where(np.isfinite(ac),across[m]-ac,0.),pair,None)
        if z is None: continue
        raw,cor=W.visit_mean(v['rows'],0.),W.visit_mean(v['rows'],z[0]); rec.append((flat['t'][m].mean(),np.arctan2(s[m].mean(),c[m].mean()),v['pf'],*raw,*cor,z[1],z[2],z[3],z[4],v['multi'],v['fov'],i,np.median(off['lens'][0][m]),np.median(off['lens'][1][m])))
    T=np.array(rec,dtype=[(k,'f8') for k in('t','psi','pf','w0','e0','w1','e1','sys','chi','near','ok','multi','fov')]+[('tid','i8'),('a','f8'),('b','f8')])
    far=T['near']==0; ref=np.median(T['chi'][far]) if far.sum()>8 else np.median(T['chi']); T=T[(T['chi']<6*ref)&(T['ok']==1)&np.isfinite(T['w0'])&np.isfinite(T['w1'])]; bad=np.where(T['near']==1,np.sqrt(np.clip(T['chi']/ref,1,None)),1.)
    return T,ra0,dec0,T['e0']*bad,np.hypot(T['e1']*bad,T['sys'])
def masses(pair,T,ra0,dec0,e0,e1):
    q=W.parallax_vector(ra0,dec0,T['t']); return W.weigh(T['w0'],e0,T,pair,(ra0,dec0,*q)),W.weigh(T['w1'],e1,T,pair,(ra0,dec0,*q))
def catalogue(ids):
    """ra, dec, parallax, motion, G, BP-RP of each star (0 or 1 where Gaia has none)"""
    q='select source_id,ra,dec,parallax,pmra,pmdec,phot_g_mean_mag,bp_rp from gaiadr4.gaia_source where source_id in ('+','.join(ids)+')'
    for k in range(12):
        r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=300)
        if r.status_code==200 and r.text.startswith('source_id'): break
        time.sleep(8)
    else: raise SystemExit('Gaia archive is busy: '+r.text[:300])
    f=lambda s,d:float(s) if s not in('','null') else d
    return {x['source_id']:(float(x['ra']),float(x['dec']),f(x['parallax'],0.),f(x['pmra'],0.),f(x['pmdec'],0.),float(x['phot_g_mean_mag']),f(x['bp_rp'],1.)) for x in csv.DictReader(io.StringIO(r.text))}
def path(T): s,c=np.sin(T['psi']),np.cos(T['psi']); return np.array([s,c,s*T['t'],c*T['t'],T['pf']]).T
def fit(y,e,A):
    """last parameter with noise added to chi2/dof=1, 4.5 sigma clip"""
    use=np.ones(len(y),bool)
    while True:
        lo,hi,x=0.,10.,0.
        for i in range(36):
            E=np.hypot(e,x); B=A[use]/E[use,None]; p=np.linalg.lstsq(B,(y/E)[use],rcond=None)[0]; r=(y-A@p)/E; big=(r[use]**2).sum()>use.sum()-A.shape[1]
            if i==0:
                if not big: break
            else: lo,hi=(x,hi) if big else (lo,x)
            x=(lo+hi)/2
        z=abs(r)*use
        if z.max()<4.5 or use.sum()<20: C=np.linalg.inv(B.T@B); return p[-1],np.sqrt(C[-1,-1]),x,use.sum()
        use[z.argmax()]=False
def distant(a):
    s,n,cat,sep=a; p=dict(name=s,star=int(s),lens=cat[n],back=cat[s],third=None); T,ra0,dec0,e0,e1=visits(p)
    if len(T)<35: return None
    A=path(T); B=T['w0']-T['w1']; k=fit(T['w0'],e0,np.c_[A,B]); j=fit(T['w1'],e1,np.c_[A,B]); P0=W.PAIRS[0]; q=W.parallax_vector(ra0,dec0,T['t'])
    X,Y=(a-b for a,b in zip(W.track(P0['back'],P0['back'][0],P0['back'][1],T['t'],*q),W.track(P0['lens'],P0['back'][0],P0['back'][1],T['t'],*q)))      # path of PM J08503-5848
    g=W.K*(P0['lens'][2]-P0['back'][2])*(X*np.sin(T['psi'])+Y*np.cos(T['psi']))/(X**2+Y**2); m0,m1=fit(T['w0'],e0,np.c_[A,g]),fit(T['w1'],e1,np.c_[A,g]); return s,k[0],k[1],j[0],j[1],m0[0],m0[1],m1[0],m1[1]
def lens(a):
    l,s,cat=a; p=next((q for q in W.PAIRS if q['star']==int(s)),dict(name=l,star=int(s),lens=cat[l],back=cat[s],third=None))
    T,ra0,dec0,e0,e1=visits(p); x,y=masses(p,T,ra0,dec0,e0,e1); return l,x[0],x[1],y[0],y[1]
def mean(v,e): w=1/e**2; return (w*v).sum()/w.sum(),w.sum()**-.5
if __name__=='__main__':
    os.makedirs(W.CACHE,exist_ok=True); lib(); kind=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 999
    R=list(csv.DictReader(open(f'{HERE}/distant_pairs.csv' if kind=='distant' else f'{HERE}/lenses.csv')))
    # the lens 5389590533737966208 has a companion that passes the same star; its mass is taken from the parent entry (weigh.py)
    if kind=='lenses': R=[r for r in R if r['recipe'].startswith('faint') and r['lens']!='5389590533737966208']
    R=R[:n]; key=('star','neighbour') if kind=='distant' else ('star_behind','lens'); cat=catalogue(sorted({r[k] for r in R for k in key}))
    with ThreadPoolExecutor(6) as p: list(p.map(lambda a:W.download(*a),[(int(r[key[0]]),t) for r in R for t in ('EPOCH_ASTROMETRY','EPOCH_IMAGE')]))
    with ProcessPoolExecutor(4) as p: O=[o for o in p.map(distant,[(r['star'],r['neighbour'],cat,0) for r in R]) if o] if kind=='distant' else list(p.map(lens,[(r['lens'],r['star_behind'],cat) for r in R]))
    for o in O: print(o[0],*('%.3f'%v for v in o[1:]))
    A=np.array([o[1:] for o in O])
    if kind=='distant': print('pull in published positions %.2f +- %.2f'%mean(A[:,0],A[:,1]),'| left after correction %.2f +- %.2f'%mean(A[:,2],A[:,3]),'| fake mass %.3f +- %.3f'%mean(A[:,6],A[:,7]))
