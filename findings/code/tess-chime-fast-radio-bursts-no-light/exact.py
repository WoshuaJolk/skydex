# exact places: light at the place of the burst in the picture being exposed when it arrived, minus the mean of the two pictures before and the two after. Own forced photometry on the kept cut-outs.
import sys,glob,os,re,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
A,MATCH,OUT=sys.argv[1:4]; rng=np.random.default_rng(1)
def wcs(z):
    h=fits.Header(); h['CTYPE1']='RA---TAN-SIP'; h['CTYPE2']='DEC--TAN-SIP'
    for k,v in zip(z['wk'],z['wv']):
        if np.isfinite(v): h[str(k)]=int(v) if 'ORDER' in k else float(v)
    return WCS(h)
def mjd(f): y,d,h,m,s=map(int,re.search(r'tess(\d{4})(\d{3})(\d\d)(\d\d)(\d\d)-',str(f)).groups()); return pd.Timestamp(y,1,1).to_julian_date()-2400000.5+d-1+(h*3600+m*60+s)/86400
def design(ny,nx,x,y,s=.9):
    "least-squares weights for a star image of width s on a flat sky within 3.6 pixels; result = total light"
    yy,xx=np.mgrid[:ny,:nx]; m=np.hypot(xx-x,yy-y)<=3.6; g=np.exp(-((xx-x)**2+(yy-y)**2)/2/s**2)/(2*np.pi*s*s); B=np.c_[g[m],np.ones(m.sum())]; return m,np.linalg.pinv(B)[0]
def series(pix,x,y): m,w=design(*pix.shape[:2],x,y); return np.tensordot(w,pix[m],1)
def dif(f,ok,t,dt,hold):
    d=np.full(len(f),np.nan); free=ok&~hold
    for k in range(2,len(f)-2):
        j=[k-2,k-1,k+1,k+2]
        if ok[k] and t[k+2]-t[k-2]<4.5*dt:
            lo=[i for i in j[:2] if free[i]]; hi=[i for i in j[2:] if free[i]]
            if lo and hi: d[k]=f[k]-.5*(f[lo].mean()+f[hi].mean())
    return d
M=pd.read_csv(MATCH); M=M[(M.src!='chime')&(M.err<=5)].copy(); M['src0']=np.where(M.rep.fillna('')!='',M.rep,M.name); R=[]; W=[]; PL=[]
for (nm,s,a,c),g in M.groupby(['src0','sector','cam','ccd']):
    z=np.load(f'{A}/{nm}_{s}_{a}_{c}.npz'); t=np.array([mjd(u) for u in z['ffi']]); o=np.argsort(t); t=t[o]; q=z['q'][o].astype(int); pix=z['pix'][:,:,o].astype(float); dt=np.median(np.diff(t)); x,y=wcs(z).all_world2pix(g.ra.iloc[0],g.dec.iloc[0],0); x=float(x)-int(z['c0']); y=float(y)-int(z['r0'])
    K={}
    for u in g.itertuples():
        k=int(np.searchsorted(t,u.t,'right'))-1
        if k>=0 and u.t<t[k]+dt: K.setdefault(k,[]).append(u.name)
    hold=np.zeros(len(t),bool); hold[list(K)]=True; f=series(pix,x,y); ok=((q&(1|2|4|8|16|32|128))==0)&np.isfinite(f); d=dif(f,ok,t,dt,hold)
    pp=[]
    while len(pp)<40:
        u,v=rng.uniform(8,pix.shape[1]-9),rng.uniform(8,pix.shape[0]-9)
        if np.hypot(u-x,v-y)>4: pp.append(dif(series(pix,u,v),ok,t,dt,hold))
    for k,n in K.items():
        if not np.isfinite(d[k]): R.append((nm,s,' '.join(n),len(n),np.nan,np.nan,round(dt*1440,1))); W.append(None); PL.append(None); continue
        i=np.isfinite(d)&(abs(t-t[k])<(1.5 if dt>.015 else .6)); i[k-2:k+3]=False; i[hold]=False; e=1.4826*np.median(abs(d[i]-np.median(d[i]))); R.append((nm,s,' '.join(n),len(n),d[k],e,round(dt*1440,1))); W.append(d[i])
        PL.append(np.array([p[k]/(1.4826*np.nanmedian(abs(p[i]-np.nanmedian(p[i])))) for p in pp if np.isfinite(p[k])]))
R=pd.DataFrame(R,columns='source sector bursts n flux error minutes'.split()); R['ok']=np.isfinite(R.flux); print('pictures',len(R),'usable',R.ok.sum(),'bursts',R.n[R.ok].sum(),'sources',R.source[R.ok].nunique()); R.round(3).to_csv(OUT,index=False)
for lab,sel in (('all',R.ok),('without FRB20220912A',R.ok&(R.source!='FRB20220912A')),('one-off sources',R.ok&(R.source==R.bursts))):
    i=np.flatnonzero(sel); w=1/R.error.values[i]**2; m=(w*R.flux.values[i]).sum()/w.sum(); b=np.array([(w*np.array([rng.choice(W[j]) for j in i])).sum()/w.sum() for _ in range(3000)]); p=np.array([(w*np.array([rng.choice(PL[j])*R.error[j] for j in i])).sum()/w.sum() for _ in range(3000)]); u=max(m,0)+1.645*b.std()
    print(f'{lab}: {len(i)} pictures, {R.n.values[i].sum()} bursts, mean {m:.2f} +- {b.std():.2f} e/s (formal {w.sum()**-.5:.2f}); wrong times as high {np.mean(b>=m):.2f}, random places as high {np.mean(p>=m):.2f}; 95% limit {u:.2f} e/s = T {20.44-2.5*np.log10(u):.2f}')
z=(R.flux/R.error)[R.ok]; print('single pictures: mean z %.2f sd %.2f max %.2f'%(z.mean(),z.std(),z.max())); print(R.round(2).to_string())
