# TESS: dips of eclipse length at every phase of the velocity orbit, all 20 stars; each orbit measured against a local cubic
import re,glob,json,numpy as np
from astropy.io import fits
from concurrent.futures import ProcessPoolExecutor
from screen import orbit
L=re.findall(r'^(\d{17,19}) ',open('entry.txt').read(),re.M)
def load(s):
    T=[]
    for f in sorted(glob.glob(f'tess/{s}_*.fits')):
        try: h=fits.open(f)[1].data
        except Exception: continue
        N=h.names; c=next(x for x in('PDCSAP_FLUX','SAP_FLUX','KSPSAP_FLUX','DET_FLUX') if x in N); q=h['QUALITY'] if 'QUALITY' in N else h['quality']; t,y=h['TIME'].astype(float),h[c].astype(float); g=np.isfinite(t)&np.isfinite(y)&(q==0); t,y=t[g],y[g]
        if len(t)<300: continue
        T.append((int(f.split('_')[1]),t,y/np.median(y)))
    return T
def cadence_bin(t,y):  # 2-minute data to about 6 minutes: faster
    d=np.median(np.diff(t))*1440
    if d>3: return t,y
    k=3; n=len(t)//k*k; a,b=t[:n].reshape(-1,k),y[:n].reshape(-1,k); g=np.ptp(a,1)<.01; return a.mean(1)[g],np.median(b,1)[g]
def meas(T,P,Tc,D,inj=0,L_=.92):
    d,w=[],[]
    for _,t,y in T:
        k=np.round((t-Tc)/P); z=t-Tc-k*P; near=abs(z)<1.3*D; st=np.median(np.diff(t))
        for j in np.unique(k[near]):
            i=near&(k==j); u=z[i]; q=y[i]; m=(abs(u)<D/2*L_)*1.; q=q-inj*m; o=(abs(u)>D/2*1.05)
            if m.sum()<max(2,.5*D/st) or (o&(u<0)).sum()<4 or (o&(u>0)).sum()<4: continue
            A=np.c_[np.vander(u/D,4),-m]; g=(m>0)|o
            for _ in range(4):
                p,*_r=np.linalg.lstsq(A[g],q[g],rcond=None); r=q-A@p; sd=1.4826*np.median(abs(r[g]))+1e-7; g=((m>0)|o)&(r<3.5*sd)&(r>-5*sd)
                if g.sum()<8: break
            if g.sum()<8 or m[g].sum()<2: continue
            C=np.linalg.pinv(A[g].T@A[g]); d.append(p[-1]); w.append(1/(C[-1,-1]*sd**2))
    if len(d)<2: return 0,1,len(d)
    d,w=np.array(d),np.array(w); w=np.minimum(w,np.median(w)*5); md=np.median(d); sc=max(1,1.4826*np.median(abs(d-md)*w**.5)); g=abs(d-md)*w**.5<5*sc; return (d*w)[g].sum()/w[g].sum(),sc/w[g].sum()**.5,int(g.sum())
def run(s):
    T=[(k,*cadence_bin(t,y)) for k,t,y in load(s)]
    if not T: return None
    o=orbit(s); P,D=o['P'],o['D']; st=max(np.median(np.diff(t)) for _,t,_ in T); D=max(D,2.2*st) if D<2.2*st else D; ph=np.arange(0,1,D/4/P); T0=o['Tfront']; R=np.array([meas(T,P,T0+h*P,D) for h in ph]); z=R[:,0]/R[:,1]; hb=((o['Tbehind']-T0)/P)%1; i=z.argmax(); inj=meas(T,P,T0+.4*P,D,inj=.005)[0]-meas(T,P,T0+.4*P,D)[0]
    near=lambda c:[(round(1e6*R[j,0]),round(1e6*R[j,1]),round(float(z[j]),1)) for j in[max((j for j in range(len(ph)) if abs((ph[j]-c+.5)%1-.5)<=max(.02,D/P)),key=lambda j:z[j])]][0]
    a=dict(o,s=s,sectors=len(T),D=D,best=(float(ph[i]),1e6*R[i,0],1e6*R[i,1],float(z[i])),behind=hb,front=near(0.),back=near(hb),zrms=float(z.std()),ppm=float(np.median(R[:,1])*1e6),zneg=float(z.min()),inj=1e6*inj); np.save(f'tess/scan_{s}.npy',np.c_[ph,R]); return a
if __name__=='__main__':
    with ProcessPoolExecutor(9) as ex: R=[x for x in ex.map(run,L) if x]
    json.dump(R,open('tdip.json','w'),default=float)
    for r in R: print(r['s'],'%.0fpc P %.4f R %.2f m2 %.2f, dip %.0f min, need tilt>%.1f | %d sec, err %.0f ppm zrms %.1f zmin %.1f | best z %.1f %.0f ppm at %.3f (behind=%.3f) | front'%(r['d'],r['P'],r['R'],r['m2'],r['D']*1440,np.degrees(np.arccos(r['R']/r['a'])),r['sectors'],r['ppm'],r['zrms'],r['zneg'],r['best'][3],r['best'][1],r['best'][0],r['behind']),r['front'],'behind',r['back'],'inj5000:%.0f'%r['inj'])
