"""Control: plants every different model brighter than M_G 15 into every one of 993 real featureless (DC) white dwarf spectra, at the star's own brightness, and applies the search rules.
Planted flux = reddened model x 5% smooth calibration error x the star's own level, plus the star's own residuals from its smooth fit (its real noise, real sky faults).
fw: H-alpha width in km/s from one Gaussian, for up to 60 recovered 3 A plants per model. Writes data/plant_models.parquet"""
import os,sys,time,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from score import *
from rebin import rebin
from scipy.optimize import curve_fit
O='data/'   # DESI DR1 white dwarf catalogue tables (Swan et al. 2026) in data/desicat, DESI spectra in data/desi
cat=pd.read_csv(O+'desicat/DESI_DR1_catalogue_1.0.csv.gz',usecols=['WDJname','specType'],low_memory=False); ex=pd.read_csv(O+'desicat/DESI_DR1_exposures_1.0.csv.gz',usecols=['WDJname','TARGETID'],dtype={'TARGETID':'int64'}).drop_duplicates()
dc=set(ex[ex.WDJname.isin(cat[cat.specType=='DC'].WDJname)].TARGETID); F=[];I=[]
for p in sorted(glob.glob(O+'desi/w1_*.npz')):
    q=np.load(p); k=[i for i,t in enumerate(q['targetid']) if int(t) in dc]
    if not k: continue
    fl,iv,ms,wl=q['flux'],q['ivar'],q['mask'],q['wave']
    for i in k: a,b=rebin(wl,fl[i],iv[i]*(~ms[i])); F.append(a); I.append(b)
    if len(F)>=993: break
F,I=np.array(F),np.array(I); print('DC spectra',len(F),flush=True)
f=np.where(I>0,F,0).astype(float); sm,_=smooth(f,I*GOOD); lev=np.median(sm[:,(LAM>6000)&(LAM<7000)],1); ext=lambda e:10**(-.4*e*3.1*np.interp(1e4/LAM,[1.02,1.25,1.82,2.27,2.73],[.40,.58,1.,1.32,1.56]))
js=[];seen=[]
for j,p in enumerate(INFO):
    if p['MG']>=15: continue
    if any(abs(p['MG']-a)<.001 and abs(p['col']-b)<.001 for a,b in seen): print('repeated run, skipped',j,round(p['MG'],3)); continue
    seen.append((p['MG'],p['col'])); js.append(j)
print('models',len(js),flush=True); G=lambda X,a,m,q,c,b:a*np.exp(-.5*((X-m)/q)**2)+c+b*(X-6500)/100
def width(y,iv):
    k=(abs(LAM-6564.6)<110)&(iv>0); best=None
    for s0 in(2,6,14):
        try: q,_=curve_fit(G,LAM[k],y[k],p0=[max(y[k].max()-np.median(y[k]),.1),6564.6,s0,np.median(y[k]),0],sigma=1/np.sqrt(iv[k]),bounds=([0,6549.6,.6,-np.inf,-np.inf],[np.inf,6579.6,45,np.inf,np.inf]),maxfev=4000); c2=(((y[k]-G(LAM[k],*q))**2)*iv[k]).sum()
        except Exception: continue
        if best is None or c2<best[0]: best=(c2,q)
    return 2.3548*best[1][2]/6564.6*299792 if best else np.nan
rows=[]; t0=time.time(); n=len(F)
for a,j in enumerate(js):
    rng=np.random.default_rng([8,j])
    wd=rng.integers(0,3,n); eb=rng.uniform(0,.1,n); q=rng.normal(0,.05,(n,3)); cal=1+q[:,[0]]*x[None]+q[:,[1]]*(x**2-.33)[None]+q[:,[2]]*(x**3)[None]
    pl=T[j,wd]*np.array([ext(e) for e in eb])*cal*lev[:,None]+(f-sm); o=pd.DataFrame(score(pl,I)); o['ok']=hits(o)|hits2(o); o['j']=j; o['MGm']=INFO[j]['MG']; o['colm']=INFO[j]['col']; o['wtrue']=np.array([3,8,20])[wd]; o['fw']=np.nan
    s=np.where(o.ok&(wd==0)&(o.W>5*o.eW))[0]; s=s[:60]; o.loc[s,'fw']=[width(pl[i],I[i]) for i in s]
    rows.append(o[['sn','D','Dinv','c0','npix','W','eW','P','eP','ok','j','MGm','colm','wtrue','fw']])
    if a%8==0 or a==len(js)-1: print(a,j,round(INFO[j]['MG'],2),'rec(sn>5) %.3f'%o.ok[o.sn>5].mean(),'%.0f s'%(time.time()-t0),flush=True)
d=pd.concat(rows,ignore_index=True); d.to_parquet('data/plant_models.parquet'); print(len(d),'done %.0f s'%(time.time()-t0))
