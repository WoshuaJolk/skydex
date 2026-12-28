"""For reference: comparison of the source lists of the two Decembers, first reduction (needs the daily maps, see README.md). Median picture of each camera-December, point-source filter, every peak brighter than 10.6 in one December against the brightest value within 2 px in the other."""
import glob,csv,numpy as np,cv2,warnings; warnings.filterwarnings('ignore'); cv2.setNumThreads(1)
from astropy.coordinates import SkyCoord
PX=20/3600.; SETS={'c1_25':('c1','202512',.78,12.585),'c1_26':('c1','202612',.78,12.585),'c2_26':('c2','202612',1.04,12.632)}
NY=2736; A0,A1=int(243/PX),int(284/PX); W=700; PAD=12
def filt(m,s): k=np.exp(-.5*(np.arange(-5,6)/s)**2).astype('f4'); k/=k.sum(); K=float((k**2).sum()**2); b=~np.isfinite(m); a=cv2.sepFilter2D(np.where(b,0,m).astype('f4'),-1,k,k)/K; w=cv2.sepFilter2D((~b).astype('f4'),-1,k,k); a[(w<.97)|b]=np.nan; return a
meta={t:[(f,)+tuple((lambda z:(int(z['ix0']),z['m'].shape[1],float(z['c'].max())))(np.load(f))) for f in sorted(glob.glob(f'data/st/{c}_{p}*[0-9].npz'))] for t,(c,p,_,_) in SETS.items()}
out=[]; area=np.zeros(3); L=[]
for a in range(A0,A1,W):
    P={}; N={}
    for t,(c,p,s,z0) in SETS.items():
        S=[]
        for f,ix,w,cm in meta[t]:
            l,r=max(a-PAD,ix),min(a+W+PAD,ix+w)
            if r-l<50 or f.endswith('c1_20261222.npz'): continue
            z=np.load(f); m=z['m'][:,l-ix:r-ix].astype('f4').copy(); q=z['c'][:,l-ix:r-ix]; m[q<max(8,.3*cm)]=np.nan
            bg=cv2.resize(np.nan_to_num(np.nanmedian(m[:NY//24*24,:(r-l)//24*24].reshape(NY//24,24,(r-l)//24,24).transpose(0,2,1,3).reshape(NY//24,(r-l)//24,-1),-1)),((r-l)//24*24,NY//24*24),interpolation=cv2.INTER_LINEAR); o=np.full((NY,W+2*PAD),np.nan,'f4'); mm=np.full(m.shape,np.nan,'f4'); mm[:bg.shape[0],:bg.shape[1]]=m[:bg.shape[0],:bg.shape[1]]-bg; o[:,l-a+PAD:r-a+PAD]=mm; S.append(o)
        if not S: P[t]=np.full((NY,W+2*PAD),np.nan,'f4'); N[t]=np.zeros((NY,W+2*PAD),int); continue
        S=np.array(S); N[t]=np.isfinite(S).sum(0); P[t]=filt(np.nanmedian(S,0),s)
    y26=np.isfinite(P['c1_26'])|np.isfinite(P['c2_26']); area+=np.array([(np.isfinite(P['c1_25'])[:,PAD:-PAD]).sum(),y26[:,PAD:-PAD].sum(),(y26&np.isfinite(P['c1_25']))[:,PAD:-PAD].sum()])*PX**2
    mag={t:SETS[t][3]-2.5*np.log10(np.maximum(np.nan_to_num(P[t]),1e-3)) for t in P}
    for t,o in (('c1_25','c1_26'),('c1_25','c2_26'),('c1_26','c1_25'),('c2_26','c1_25')):
        v=np.nan_to_num(P[t]); pk=(mag[t]<10.6)&(v==cv2.dilate(v,np.ones((7,7)))); cov=cv2.erode(np.isfinite(P[o]).astype('u1'),np.ones((7,7))); q=cv2.dilate(np.nan_to_num(P[o]),np.ones((5,5))); 
        for y,x in zip(*np.where(pk)):
            if not(PAD<=x<W+PAD): continue
            m2=SETS[o][3]-2.5*np.log10(max(q[y,x],1e-3)); L.append((t,o,(x+a-PAD+.5)*PX,(y-NY//2+.5)*PX,mag[t][y,x],m2 if cov[y,x] else np.nan,N[t][y,x],N[o][y,x]))
    print(a,len(L),flush=True)
print('area deg2: Dec 2025 %.0f, Dec 2026 (either camera) %.0f, both %.0f'%tuple(area))
csv.writer(open('lists.csv','w')).writerows([('seen_in','other','lon','lat','mag','mag_other','days','days_other')]+L)
for t,o in (('c1_25','c1_26'),('c1_25','c2_26'),('c1_26','c1_25'),('c2_26','c1_25')):
    R=[r for r in L if r[0]==t and r[1]==o]; k=[r for r in R if r[4]<10]; c=[r for r in k if r[5]==r[5]]; d=np.array([r[5]-r[4] for r in c]); print(t,'against',o,': sources <10:',len(k),'covered',len(c),'median diff %.3f'%np.median(d),'scatter %.3f'%(1.48*np.median(abs(d-np.median(d)))),'fainter by >1 mag:',(d>1).sum())
    for r in sorted(R,key=lambda r:r[4]):
        if r[5]==r[5] and r[5]-r[4]>.7: e=SkyCoord(r[2],r[3],unit='deg',frame='barycentricmeanecliptic').icrs; print('   %.4f %.4f lon %.2f lat %.2f  %.2f -> %.2f days %d %d'%(e.ra.deg,e.dec.deg,*r[2:]))
