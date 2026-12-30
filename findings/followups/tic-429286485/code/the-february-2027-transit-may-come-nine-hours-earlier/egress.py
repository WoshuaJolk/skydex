# the transit before the one of sector 36 ends just when that sector starts: which pattern does it support?
import io,contextlib,json,sys,numpy as np
sys.argv=['x','ours']
with contextlib.redirect_stdout(io.StringIO()): import pat as P, tt as T
from astropy.io import fits
def pred(Pm,m,D):
    t,e=D[:,1],np.hypot(D[:,2],XJ)/1440; w=2*np.pi*P.P0/Pm; A=lambda n:np.column_stack([np.ones(len(n)),n,np.sin(w*n),np.cos(w*n)]); M=A(P.n)/e[:,None]; c=np.linalg.lstsq(M,t/e,rcond=None)[0]; V=np.linalg.inv(M.T@M); g=A(np.array([float(m)]))[0]; return g@c,np.sqrt(g@V@g),((t/e-M@c)**2).sum()
for XJ in(0.,4.):
    for W,D in(('ours',P.ours()),('entry',P.EN)):
        for Pm in(1070,1358,1581): a,s,x=pred(Pm,-46,D); f,sf,_=pred(Pm,87,D); print('extra scatter %.0f min, times %-5s pattern %d d: chi2 %.1f; middle of the transit before sector 36: %.4f +- %.4f, so it ends %.4f; Feb 2027 %s'%(XJ,W,Pm,x,a,s,a+.0675,P.utc(f)))
XJ=0
for n,f,c in(('SPOC 2 min','lc/SPOC_36_120.fits','SAP_FLUX'),('TESS-SPOC 10 min','lc/TESS-SPOC_36_600.fits','SAP_FLUX'),('QLP 10 min','lc/QLP_36_600.fits','SAP_FLUX')):
    d=fits.open(f)[1].data; t=d['TIME']; k=np.isfinite(t)&np.isfinite(d[c])&(t<2281.5); print(n,'first times and quality:',[(round(float(a),4),int(q)) for a,q in zip(t[k][:8],d['QUALITY'][k][:8])])
    y=d[c][k]/np.median(d[c][k]); b=np.arange(2280.9,2281.5,.02); print('   flux in 29-min steps (ppm):',[int(1e6*(np.median(y[(t[k]>=a)&(t[k]<a+.02)])-1)) if ((t[k]>=a)&(t[k]<a+.02)).any() else None for a in b])
