"""hubble_limits.py <folder with the Hubble cut-outs> [filter,filter,...] : how faint a star next to KIC 2437595 would each public Hubble image still show?
The star is removed by subtracting the median of its own image turned by 90, 180 and 270 degrees. FAKE stars are real ones: the image of the cluster member 2.5 arcsec away (G 19.10, 1.30 mag fainter than KIC 2437595) from the same Hubble image, made fainter and added at 36 angles; then everything is repeated.
Found = 5 times the scatter on the ring at the right place. Limit = faintest FAKE stars of which at least 90% are found. Every filter by itself, so that a red star cannot hide in an average. Writes hubble_limits.csv and hubble_limits.txt."""
import glob,os,sys,csv,numpy as np,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from scipy.signal import fftconvolve; from scipy.optimize import minimize
RA,DE=290.2365543,37.7683814; NE,NN=2.23,-1.17; CD=np.cos(np.radians(DE)); PX=.04; N=48; g=np.arange(-N,N+1)*PX; X,Y=np.meshgrid(g,g); RR=np.hypot(X,Y)     # X = east, Y = north, arcsec
SEP=(.15,.2,.25,.3,.35,.4,.5,.6,.8,1.,1.3,1.6); MAG=np.arange(2,9.6,.25); ANG=np.arange(0,360,10.); FILT=['f475w','f547m','f555w','f606w','f814w_acs','f814w','f160w']; DM=1.30
if len(sys.argv)>2: FILT=sys.argv[2].split(',')
TAG=('_'+FILT[0]) if len(sys.argv)>2 else ''
def load(f):
    H=fits.open(f); h=[q for q in H if q.data is not None and getattr(q.data,'ndim',0)==2][0]; I=np.nan_to_num(h.data.astype(float)); w=WCS(h.header); return I-np.median(I),lambda e,n:[float(v) for v in w.all_world2pix(RA+e/3600/CD,DE+n/3600,0)]
def grid(I,pos,e0,n0,X=X,Y=Y): x0,y0=pos(e0,n0); xe,ye=pos(e0+1,n0); xn,yn=pos(e0,n0+1); return map_coordinates(I,[y0+X*(ye-y0)+Y*(yn-y0),x0+X*(xe-x0)+Y*(xn-x0)],order=1)
def centre(I,pos,e,n,a,b):      # the place where the light between a and b arcsec is most alike in all four quarters
    m=(RR>a)&(RR<b); q=lambda p:(lambda S:np.abs(S-np.rot90(S,2))[m].sum()/np.abs(S)[m].sum())(grid(I,pos,e+p[0],n+p[1])); best=min(((q((u,v)),u,v) for u in np.arange(-.12,.121,.02) for v in np.arange(-.12,.121,.02))); r=minimize(q,best[1:],method='Nelder-Mead',options=dict(xatol=.001,fatol=1e-6)); return e+r.x[0],n+r.x[1],r.fun
clean=lambda S: S-np.median([np.rot90(S,k) for k in (1,2,3)],0); T=[]; out=[]
for name in FILT:
    f=[q for q in glob.glob(sys.argv[1]+'/*.fits') if ('acs_wfc_f814w' in q if name=='f814w_acs' else ('wfc3_uvis_f814w' in q if name=='f814w' else q.endswith('_'+name+'.fits')))][0]; I,pos=load(f); e1,n1,q1=centre(I,pos,0,0,.12,.6); e2,n2,q2=centre(I,pos,NE,NN,.06,.3); S=grid(I,pos,e1,n1); P=grid(I,pos,e2,n2); ring=(RR>.45)&(RR<.6); P=P-np.median(P[ring]); P=np.where(RR<.32,P,0); ap=lambda A:A[RR<.3].sum(); K=np.where(RR<.13,P,0); K=K/(K**2).sum()
    fit=lambda R: fftconvolve(R,K[::-1,::-1],mode='same')      # brightness of a star at every place, in units of the cluster member
    R=clean(S); A=fit(R); sig={d:1.4826*np.median(np.abs(A[np.abs(RR-d)<.04]-np.median(A[np.abs(RR-d)<.04]))) for d in SEP}; med={d:np.median(A[np.abs(RR-d)<.04]) for d in SEP}; lim={}; share={}
    for d in SEP:
        for m in MAG:
            k=0
            for t in np.radians(ANG):
                x,y=d*np.cos(t),d*np.sin(t); F=map_coordinates(P,[(Y-y)/PX+N,(X-x)/PX+N],order=1)*10**(-.4*(m-DM)); B=fit(clean(S+F)); j,i=int(round(y/PX))+N,int(round(x/PX))+N; k+=B[j-1:j+2,i-1:i+2].max()-med[d]>5*sig[d]
            share[d,m]=k/len(ANG)
            if share[d,m]<.9: break
            lim[d]=m
    T.append((name,lim)); m=(RR>.35)&(RR<1.7); Z=np.zeros_like(A)
    for j,i in np.argwhere(m): d=RR[j,i]; Z[j,i]=(A[j,i]-np.interp(d,SEP,[med[s] for s in SEP]))/np.interp(d,SEP,[sig[s] for s in SEP])
    pk=sorted(((Z[j,i],X[j,i],Y[j,i],DM-2.5*np.log10(max(A[j,i],1e-9))) for j,i in np.argwhere(m) if Z[j,i]>5 and Z[j,i]==Z[j-2:j+3,i-2:i+3].max()),reverse=True)[:12]; j,i=int(round(.22/PX))+N,int(round(.52/PX))+N
    out.append('%-10s centre %+.3f E %+.3f N | light within 0.3 arcsec, star / cluster member: %.2f (Gaia 3.31) | limits (mag fainter): %s | at 0.52 E 0.22 N: %.1f sigma | spots above 5 sigma from 0.35 to 1.7 arcsec: %s'%(name,e1,n1,ap(S-np.median(S[RR>1.5]))/ap(P),' '.join('%.2f:%s'%(d,'%.2f'%lim[d] if d in lim else 'none') for d in SEP),Z[j,i],'; '.join('%.1f sigma at %+.2f E %+.2f N, %.1f mag fainter'%p for p in pk) or 'none')); print(out[-1],flush=True)
open('hubble_limits%s.txt'%TAG,'w').write('\n'.join(out)+'\n'); w=csv.writer(open('hubble_limits%s.csv'%TAG,'w',newline='')); w.writerow(['separation_arcsec']+[n for n,_ in T]); [w.writerow([d]+[l.get(d,'') for _,l in T]) for d in SEP]
