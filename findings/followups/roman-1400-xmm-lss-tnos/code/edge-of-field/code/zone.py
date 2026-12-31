"""Final maps, from the outlines in the headers of the files on disk. A: rule can be met without F213, could not be met at Christmas. B: needs F213. Writes zone.npz and list.json. No detections are read."""
import json,os,re,collections,numpy as np,pyarrow.parquet as pq; from scipy.ndimage import binary_dilation
DIRS=["catalogues_christmas","catalogues_later"]  # folders with the detector catalogues; the first holds those linked at Christmas
F={}; NEED={"ra_psf","dec_psf","ra_psf_err","dec_psf_err","psf_flux","psf_flux_err","semimajor","sharpness","psf_gof","x_psf","y_psf","label","warning_flags"}
for n,d in enumerate(DIRS):
    for f in os.listdir(d):
        if re.match(r"r0140001\d+_.*\.parquet$",f) and f[:-8] not in F: F[f[:-8]]=(n,d+"/"+f)
EP=["61F087","61F146","62F087","62F146","72F129","72F106","73F129","73F106","63F146","75F213","76F213"]; st=.01; ra=np.arange(33.4,38.0,st); de=np.arange(-7.0,-2.6,st); X0,Y0=np.meshgrid(ra,de,indexing="ij"); C=np.zeros((len(EP),)+X0.shape,int); CO=C.copy(); P={}; bad=[]
for o,(n,p) in F.items():
    s=pq.read_schema(p); m=s.metadata; v=[w for k,w in m.items() if k.endswith(b"wcsinfo.s_region")][0].decode(); q=np.array(v.split()[2:],float).reshape(-1,2); P[o]=q; e=EP.index(o[9:11]+o[-4:].upper())
    if not NEED<=set(s.names): bad.append(o); continue
    i0,i1=np.searchsorted(ra,[q[:,0].min(),q[:,0].max()]); j0,j1=np.searchsorted(de,[q[:,1].min(),q[:,1].max()]); X,Y=X0[i0:i1,j0:j1],Y0[i0:i1,j0:j1]; z=np.array([(q[(i+1)%4,0]-q[i,0])*(Y-q[i,1])-(q[(i+1)%4,1]-q[i,1])*(X-q[i,0]) for i in range(4)]); k=(z>0).all(0)|(z<0).all(0); C[e][i0:i1,j0:j1]+=k
    if n==0: CO[e][i0:i1,j0:j1]+=k
def can(L): t=(L>0).sum(0); return (L.sum(0)>=6)&(t>=3)&((t>=4)|(L.sum(0)>=8))&(L.max(0)>=2)
o,a9,a11=can(CO),can(C[:9]),can(C); A=a9&~o; Bz=a11&~o&~a9; ar=st*st*np.cos(np.radians(Y0)); Z=A|Bz; W=binary_dilation(Z,iterations=8)
print("files",len(F),"lacking columns",len(bad),collections.Counter(b[8:11] for b in bad)); print("possible at Christmas %.2f; zone A %.2f (of it RA>=36.6 %.2f); zone B %.2f; widened %.2f; development (widened, possible at Christmas) %.2f"%tuple(ar[k].sum() for k in(o,A,A&(X0>=36.6),Bz,W,W&o)))
pat=collections.Counter(); [pat.update({"".join("x" if v else "." for v in C[:9,i,j]>0):ar[i,j]}) for i,j in zip(*np.where(A))]; print("epochs covered in A (61b 61i 62b 62i 72y 72j 73y 73j 63i):",[(k,round(v,2)) for k,v in pat.most_common(8)])
print("exposures in A without F213, 10/50/90 per cent",np.percentile(C[:9].sum(0)[A],[10,50,90]),"; covered twice by F213: %.2f"%ar[A&(C[9:].sum(0)>=2)].sum())
np.savez("zone.npz",ra=ra,de=de,o=o,Z=Z,ZA=A,ZB=Bz,W=W,C=C)
L=[]
for f,q in P.items():
    i0,i1=np.searchsorted(ra,[q[:,0].min(),q[:,0].max()]); j0,j1=np.searchsorted(de,[q[:,1].min(),q[:,1].max()])
    if W[i0:i1,j0:j1].any() and f not in bad: L.append((f,F[f][1]))
json.dump([p for _,p in sorted(L)],open("list.json","w")); print("files in the widened zone",len(L))
