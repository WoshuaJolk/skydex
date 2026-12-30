"""The eight other ATLAS pictures: one at a time, loaded, measured, overwritten by the next one. usage: eight_pictures.py FOLDER (FOLDER holds list.json: [{"source": telescope, "list": [{"id", "url", "date"}, ...]}, ...]; the first usable picture of each list is taken; writes pics.jsonl)"""
import json,os,re,sys,time,subprocess,warnings; warnings.filterwarnings('ignore')
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.spatial import cKDTree
S=O=sys.argv[1].rstrip('/')+'/'
def get(u,to,*more):
    time.sleep(5); c=subprocess.run(['curl','-s','-L','-m','900','-A','catalog-check/1.0','-w','%{http_code}','-o',to,*more,u],capture_output=True,text=True).stdout
    if c!='200': print('HTTP',c,u[:90],flush=True); sys.exit(1)
def gaia(ra,de,to):
    get('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',to,'-G','--data-urlencode','-source=I/355/gaiadr3','--data-urlencode','-c=%.4f %+.4f'%(ra,de),'--data-urlencode','-c.bd=5.6x5.6','--data-urlencode','Gmag=<16','--data-urlencode','-out=RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,RUWE','--data-urlencode','-out.max=300000')
    L=[l.rstrip('\n').split('\t') for l in open(to) if l.strip() and l[0]!='#']; i=next(k for k,x in enumerate(L) if set(''.join(x))<=set('- ')); return np.array([[float(v) if v.strip() else np.nan for v in x] for x in L[i+1:] if len(x)==6])
def gauss(Z,s):
    """round Gauss curve on a flat ground, six numbers would be too many: height, ground, x, y, width; Gauss-Newton"""
    h=Z.shape[0]//2; y,x=np.mgrid[-h:h+1,-h:h+1].astype(float); b=np.median(np.r_[Z[0],Z[-1],Z[:,0],Z[:,-1]]); p=np.array([Z[h,h]-b,b,0.,0.,s])
    for _ in range(25):
        e=np.exp(-((x-p[2])**2+(y-p[3])**2)/2/p[4]**2); m=p[0]*e+p[1]; J=np.stack([e,np.ones_like(e),p[0]*e*(x-p[2])/p[4]**2,p[0]*e*(y-p[3])/p[4]**2,p[0]*e*((x-p[2])**2+(y-p[3])**2)/p[4]**3],-1).reshape(-1,5)
        try: d=np.linalg.lstsq(J,(Z-m).ravel(),rcond=None)[0]
        except Exception: return None
        p=p+np.clip(d,[-1e9,-1e9,-1,-1,-.5],[1e9,1e9,1,1,.5])
        if not(.4<p[4]<5) or abs(p[2])>3 or abs(p[3])>3: return None
        if abs(d[2])+abs(d[3])<1e-4: break
    return p
def one(f,G):
    with fits.open(f,memmap=False) as h:
        q=next(x for x in h if x.header.get('NAXIS')==2 and x.header.get('NAXIS1',0)>3000 or x.header.get('ZNAXIS')==2 or getattr(x,'shape',()) and len(x.shape)==2); H=q.header.copy(); sat=float(H.get('SATURATE',60000)); both='A_ORDER' in H and any(re.fullmatch(r'PV\d_\d+',k) for k in H)
        for k in [k for k in H if re.fullmatch(r'(A|B|AP|BP)_(ORDER|DMAX|\d+_\d+)',k)]: del H[k]
        H['CTYPE1'],H['CTYPE2']='RA---TPV','DEC--TPV'; W=WCS(H); mjd=float(H['MJD-OBS'])+float(H.get('EXPTIME',30))/172800; yr=2000+(mjd-51544.5)/365.25
        d=np.radians(G[:,1]); t=yr-2016; ra=G[:,0]+G[:,2]*t/3.6e6/np.cos(d); de=G[:,1]+G[:,3]*t/3.6e6; ra=np.where(np.isfinite(ra),ra,G[:,0]); de=np.where(np.isfinite(de),de,G[:,1]); X,Y=W.all_world2pix(ra,de,0,quiet=True); ny,nx=q.shape; X=np.where(np.isfinite(X),X,-1e5); Y=np.where(np.isfinite(Y),Y,-1e5)
        lone=np.array([len(v) for v in cKDTree(np.c_[X,Y]).query_ball_point(np.c_[X,Y],8)])==1; ok=lone&(G[:,4]>=13)&(G[:,4]<=15)&np.isfinite(G[:,2])&(np.hypot(G[:,2],G[:,3])<100)&(G[:,5]<1.4)&(X>8)&(X<nx-9)&(Y>8)&(Y<ny-9); I=np.nonzero(ok)[0]; I=I[np.argsort(Y[I])]; R=[]; top=-1; A=None
        for i in I:
            c,r=int(round(X[i])),int(round(Y[i]))
            if A is None or r+7>=top: lo=max(0,r-7); top=min(ny,lo+400); A=np.array(q.section[lo:top,:],dtype=np.float32)
            Z=A[r-lo-6:r-lo+7,c-6:c+7].astype(float)
            if Z.shape!=(13,13) or not np.isfinite(Z).all() or Z.max()>.6*sat: continue
            p=gauss(Z,float(H.get('FWHM',2.4))/2.355)
            if p is None or p[0]<=0: continue
            R.append((i,c+p[2],r+p[3]))
    R=np.array(R); i=R[:,0].astype(int); a,b=W.all_pix2world(R[:,1],R[:,2],0); e=(((a-ra[i]+180)%360)-180)*np.cos(d[i])*3.6e6; n=(b-de[i])*3.6e6; k=np.ones(len(i),bool)
    for _ in range(10): m=np.array([e[k].mean(),n[k].mean()]); s=np.sqrt((((e-m[0])**2+(n-m[1])**2)[k]).mean()/2); k=np.hypot(e-m[0],n-m[1])<3.5*s
    cell=(np.minimum(R[:,2]*8//ny,7)*8+np.minimum(R[:,1]*8//nx,7)).astype(int); q8=np.array([[e[k&(cell==j)].mean(),n[k&(cell==j)].mean()] for j in range(64) if (k&(cell==j)).sum()>=5])
    return dict(year=yr,stars=int(k.sum()),scatter=float(s),east=float(m[0]),north=float(m[1]),pm_east=float(G[i,2][k].mean()),pm_north=float(G[i,3][k].mean()),bend=float(np.sqrt(q8.var(0).mean())),cells=len(q8),both_forms=both,refcat=str(H.get('WCSRFCAT','')),ra=float(H['CRVAL1']),dec=float(H['CRVAL2']),filter=str(H.get('FILTER','')))
if __name__=='__main__':
    done=[json.loads(l) for l in open(O+'pics.jsonl')] if os.path.exists(O+'pics.jsonl') else []; L=json.load(open(O+'list.json'))
    for w,x in enumerate(L):
        for y in x['list']:
            old=[z for z in done if z['id']==y['id']]
            if old and 'useless' in old[0]: continue
            if old: break
            get(y['url'],S+'now.fits'); T=time.time()
            with fits.open(S+'now.fits') as h: hd=next(q.header for q in h if 'CRVAL1' in q.header); c=(float(hd['CRVAL1']),float(hd['CRVAL2']))
            G=gaia(*c,S+'now.tsv'); T=time.time()
            try: m=one(S+'now.fits',G)
            except Exception as z: m=dict(useless=type(z).__name__+' '+str(z)[:90])
            if 'useless' not in m and (m['stars']<300 or m['scatter']>400): m['useless']='by the rule'
            m|=dict(id=y['id'],date=y['date'],source=x['source'],place=w); open(O+'pics.jsonl','a').write(json.dumps(m)+'\n'); done.append(m); print(w,x['source'],y['date'][:16],m.get('stars'),'stars','%.0f MB'%(os.path.getsize(S+'now.fits')/1e6),'%.0f s'%(time.time()-T),'scatter %.0f'%m.get('scatter',0),m.get('useless',''),flush=True)
            if 'useless' not in m: break
