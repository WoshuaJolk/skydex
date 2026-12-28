"""Rough test: what if the step at 8206 A is moved, as we expect in dense gas? Plants 60 spectra per model, line width and case, with the search rules unchanged.
Cases: published (as the models are), moved (electron density from the model's central density and temperature, Saha), moved_half (half that electron density).
Merging of the last Paschen and Balmer lines: occupation probability of Hummer and Mihalas (1988), light beyond the edge as in Dappen, Anderson and Mihalas (1987).
Two of the 64 models have no row in the authors' density tables and are left out. Counts are for S/N 5 to 20. Writes planted_moved_step.csv"""
import os,sys,glob,csv; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from score import *
from rebin import rebin
O='data/'; rng=np.random.default_rng(2712)   # same data folders as plant.py; the authors' *NuggetProperties.csv in data/repo
cat=pd.read_csv(O+'desicat/DESI_DR1_catalogue_1.0.csv.gz',usecols=['WDJname','specType'],low_memory=False); ex=pd.read_csv(O+'desicat/DESI_DR1_exposures_1.0.csv.gz',usecols=['WDJname','TARGETID'],dtype={'TARGETID':'int64'}).drop_duplicates()
dc=set(ex[ex.WDJname.isin(cat[cat.specType=='DC'].WDJname)].TARGETID); F=[];I=[]
for p in sorted(glob.glob(O+'desi/w1_*.npz')):
    q=np.load(p); k=[i for i,t in enumerate(q['targetid']) if int(t) in dc]
    if not k: continue
    fl,iv,ms,wl=q['flux'],q['ivar'],q['mask'],q['wave']
    for i in k: a,b=rebin(wl,fl[i],iv[i]*(~ms[i])); F.append(a); I.append(b)
    if len(F)>=993: break
F,I=np.array(F),np.array(I); f=np.where(I>0,F,0).astype(float); sm,_=smooth(f,I*GOOD); lev=np.median(sm[:,(LAM>6000)&(LAM<7000)],1); R=1.09677583e7
def saha(n,t): q=2.4146e15*t**1.5*np.exp(-157888/t)/n; return n*(-q+np.sqrt(q*q+4*q))/2
def w(n,ne): K=np.where(n>3,16/3*(n/(n+1))**2*(n+7/6)/(n*n+n+.5),1.); return np.exp(-7.945e-23*n**6/K**1.5*ne)
def merge(t,ne):
    t=t.copy()
    for lo,edge in((2,3647.),(3,8205.9)):
        a=np.median(t[(LAM>8100)&(LAM<8185)]) if lo==3 else np.percentile(t[:4],25); s=LAM>edge; n=1/np.sqrt(1/lo**2-1e10/(R*LAM[s])); D=1-w(n,ne)/w(float(lo),ne); t[s]=np.where(D>1e-3,D*a*(edge/LAM[s])**2+(1-D)*t[s],t[s])
    return t
out=[]; seen=[]; half=[]
for j,p in enumerate(INFO):
    if p['MG']>=15 or any(abs(p['MG']-a)<.001 and abs(p['col']-b)<.001 for a,b in seen): continue
    seen.append((p['MG'],p['col'])); v=[r for r in ([float(a) for a in r] for r in list(csv.reader(open(f"data/repo/{p['rho']:g}NuggetProperties.csv")))[1:]) if abs(r[0]-np.log10(p['xi']))+abs(r[3]-np.log10(p['mass']))<.02 and abs(r[5]-p['MG'])<.02]
    if not v: print('no density listed, left out:',round(p['MG'],3)); continue
    nH=10**v[0][1]/1.6735e-24; te=10**v[0][4]; ne=saha(nH,te); l=np.arange(8210,9800,2.); half+=[(l[np.argmin(abs(w(1/np.sqrt(1/9-1e10/(R*l)),ne*c)-.5))],c,nH) for c in(1,.5)]
    i=rng.choice(len(F),60,replace=False); q=rng.normal(0,.05,(60,3)); cal=1+q[:,[0]]*x[None]+q[:,[1]]*(x**2-.33)[None]+q[:,[2]]*(x**3)[None]
    for wd in(0,1):
        for case,c in(('published',0),('moved',1),('moved_half',.5)):
            t=T[j,wd].astype(float); t=merge(t,ne*c) if c else t; o=pd.DataFrame(score(t[None]*cal*lev[i][:,None]+(f[i]-sm[i]),I[i])); o=o[(o.sn>=5)&(o.sn<20)]; ok=hits(o)|hits2(o)
            out.append(dict(M_G=round(p['MG'],3),bp_rp=round(p['col'],3),hydrogen_per_cm3=f'{nH:.2g}',electrons_per_cm3=f'{ne:.2g}',line_width_A=(3,8)[wd],case=case,planted=len(o),recovered=int(ok.sum()),recovered_misfit_removed_above_0p62=int((ok&(o.D/np.clip(o.c0-o.npix,1,None)>.62)).sum())))
    if j%16==0: print(j,flush=True)
pd.DataFrame(out).to_csv('planted_moved_step.csv',index=False); h=np.array(half); pc=lambda v: np.percentile(v,[10,50,90]).round(1)
for c in(1,.5): print('step moved to (half of the light left; 10, 50, 90% of the models), share of the electron density',c,pc(h[h[:,1]==c,0]),'A')
print('hydrogen per cm3 at the centre, 10, 50, 90%:',*['%.1e'%v for v in np.percentile(h[:,2],[10,50,90])])
