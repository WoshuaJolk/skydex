"""Known changing-look cases (Guo et al. 2025) through the same measurement and cuts: SDSS spectrum vs DESI spectrum."""
import sys,io,numpy as np,requests,concurrent.futures as cf
sys.path.insert(0,'.')
import fcol,meas,joint,cand
from meas import *;from astropy.io import fits
def tab():
    H=None;n='';D={}
    for l in open('data/J_ApJS_278_28.tsv',encoding='latin1'):
        if l.startswith('#Name:'): n=l.split()[1].split('/')[-1]
        if l[0]=='#' or not l.strip(): continue
        p=[x.strip() for x in l.rstrip('\n').split('\t')]
        if '_RAJ2000' in p: H=p;continue
        if H and len(p)==len(H) and p[0][:1].isdigit(): D.setdefault(n,[]).append(dict(zip(H,p)))
    a={(r['recno']):r for r in D['spdesi']}; 
    out=[]
    for s in D['spsdss']:
        d=min(D['spdesi'],key=lambda r:abs(float(r['_RAJ2000'])-float(s['_RAJ2000']))+abs(float(r['_DEJ2000'])-float(s['_DEJ2000'])))
        if abs(float(d['_RAJ2000'])-float(s['_RAJ2000']))<.001: out.append((s,d))
    return out
ses=requests.Session();ses.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=8,max_retries=requests.adapters.Retry(total=6,connect=6,read=6,backoff_factor=1)))
def sdss(s):
    p,m,f=int(s['Plate']),int(s['MJD']),int(s['Fiber'])
    for rt,rr in((('sdss','26'),('sdss','103'),('sdss','104')) if p<3500 else (('eboss','v5_13_2'),)):
        r=ses.get(f'https://data.sdss.org/sas/dr17/{rt}/spectro/redux/{rr}/spectra/lite/{p:04d}/spec-{p:04d}-{m}-{f:04d}.fits',timeout=60)
        if r.ok: break
    else: return None
    d=fits.open(io.BytesIO(r.content))[1].data;lam=10**d['loglam'].astype(float)
    fl=np.interp(W,lam,d['flux'],left=0,right=0).astype(float);v=np.interp(W,lam,d['ivar'],left=0,right=0).astype(float)*.55;v[(W<lam[0])|(W>lam[-1])]=0
    return fl,v
def desi(d):
    h=int(d['Healpix']);k=f"dr1/spectro/redux/iron/healpix/{d['Survey']}/{d['Prog']}/{h//100}/{h}/coadd-{d['Survey']}-{d['Prog']}-{h}.fits"
    H=fcol.hdus(k,fcol.size(k),'Z_IVAR');T={n:(hd,o) for n,hd,o in H};hd,o=T['FIBERMAP'];n=hd['NAXIS2'];w=hd['NAXIS1']
    ids=np.frombuffer(fcol.rng(k,o,o+n*w),np.uint8).reshape(n,w)[:,:8].copy().view('>i8').ravel();i=int(np.where(ids==int(d['TargetID']))[0][0]);f=np.zeros(7781);v=np.zeros(7781)
    for b,off in(('B',0),('R',iR),('Z',iZ)):
        m=T[b+'_FLUX'][0]['NAXIS1'];a,c=[np.frombuffer(fcol.rng(k,T[f'{b}_{q}'][1]+i*m*4,T[f'{b}_{q}'][1]+(i+1)*m*4),'>f4').astype(float) for q in('FLUX','IVAR')];f[off:off+m]+=a*c;v[off:off+m]+=c
    return np.divide(f,v,out=np.zeros(7781),where=v>0),v
def get(x):
    try: return sdss(x[0]),desi(x[1]),None
    except Exception as e: return None,None,repr(e)[:80]
if __name__=='__main__':
    P=tab();print('pairs',len(P));r=np.random.default_rng(11);P=[P[i] for i in r.choice(len(P),80,False)]
    with cf.ThreadPoolExecutor(8) as ex: G=list(ex.map(get,P))
    ok=[(p,g) for p,g in zip(P,G) if g[0] is not None and g[1] is not None];print('spectra for',len(ok),[g[2] for g in G if g[2]][:3])
    n=sc=rec=dirok=0
    for (s,d),(a,b,_) in ok:
        spx={0:a,1:b};fn=lambda i:spx[int(i)];meas.spec=fn;joint.spec=fn;z=float(d['zspec'])
        try: q=meas.pair(0,1,z)
        except Exception as e: continue
        R=np.rec.fromrecords([(0,1,7000.,z,0,*q)],names=['i','j','dt','z','lab']+COL);n+=1
        if not np.isfinite(R.k[0]): continue
        sc+=1;hit=False
        for L in LINES:
            if cand.robust(R,L)[0][0]:
                u,v=joint.jfit(R[0],L),joint.jfit(R[0],L,1.0)
                if (u[2]>u[0])==(v[2]>v[0]) and min(joint.ratio(*u[:4])[1],joint.ratio(*v[:4])[1])>1.5: hit=True;D='on' if u[2]>u[0] else 'off'
        rec+=hit;dirok+=hit and D==s['Trans'].lower().replace('turn-','')
    print('measured',n,'with usable [O III] scale',sc,'recovered',rec,'of which direction matches the published one',dirok)
