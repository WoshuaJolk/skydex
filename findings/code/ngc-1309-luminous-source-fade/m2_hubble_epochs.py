# Measurement 2, step 2: epoch means, neighbours, position
"""Epoch means, zero-point check on neighbours, target light curve and colours, neighbours with the same behaviour, position of the 2025 source.
python -I hst_an.py <prefix>"""
import sys,os,warnings; warnings.filterwarnings('ignore')
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import least_squares
P=sys.argv[1]; z=np.load(P+'_phot.npz',allow_pickle=True); L=z['L']; i0=int(z['i0']); F=z['F']; E=z['E']; A2=z['A2']; cor=z['cor']; ep=z['ep']; fl=z['filt']; f=z['f']; flam=z['flam']; plam=z['plam']; mjd=z['mjd']
EE10={'F435W':.909,'F555W':.915,'F814W':.914}   # 10 px (0.5 arcsec) to infinity, Bohlin 2016, from memory: +-0.01
VEGA={'F435W':-.102,'F555W':-.005,'F814W':.425}  # AB minus Vega for ACS/WFC
ab=-2.5*np.log10(flam)-21.1-5*np.log10(plam)+18.6921
ds=np.hypot(*(L[:,:2]-L[i0,:2]).T); near=(ds>1.6)
# flux on one common scale: AB flux with zero point 25, total
G=np.array([10**(-.4*(ab[i]-25))*cor[i]/EE10[fl[i]] for i in range(len(f))]); X=F*G[:,None]; XE=E*G[:,None]; X2=A2*G[:,None]/cor[:,None]
C={}  # relative correction to the 2019 mean of the same filter from bright constant neighbours
key=[(a,b) for a in ('2005','2006','2016','2018','2019','2025') for b in ('F435W','F555W','F814W') if ((ep==a)&(fl==b)).any()]
def refflux(b): 
    m=(fl==b)&np.isin(ep,('2005','2019')); return np.nanmedian(X[m],0)
S=np.ones(len(f))
for b in ('F435W','F555W','F814W'):
    r=refflux(b); 
    for i in np.nonzero(fl==b)[0]:
        g=near&(r>1.2)&np.isfinite(X[i])&(ds<260); q=X[i][g]/r[g]; m=np.median(q); 
        for _ in range(4): k=np.abs(q-m)<3*1.4826*np.median(np.abs(q-m)); m=np.median(q[k])
        S[i]=1/m
print('per-image scale from neighbours (1 = none):'); 
for b in ('F435W','F555W','F814W'): print(' ',b,{e:(np.round(S[(fl==b)&(ep==e)].mean(),3),np.round(S[(fl==b)&(ep==e)].std(),3)) for e in sorted(set(ep[fl==b]))})
Y=X*S[:,None]; YE=XE*S[:,None]; Y2=X2*S[:,None]
M={};Er={};Sd={};M2={}
for k in key:
    m=(ep==k[0])&(fl==k[1]); w=1/YE[m]**2; M[k]=np.nanmedian(Y[m],0) if m.sum()>2 else np.nansum(Y[m]*w,0)/np.nansum(w,0); Er[k]=np.sqrt(1/np.nansum(w,0)); Sd[k]=np.nanstd(Y[m],0,ddof=1) if m.sum()>1 else np.full(len(L),np.nan); M2[k]=np.nanmedian(Y2[m],0)
mag=lambda x: 25-2.5*np.log10(np.where(x>0,x,np.nan))
print('\nTARGET (AB flux, zero point 25; magnitudes AB and Vega)')
for k in key:
    m=(ep==k[0])&(fl==k[1]); n=m.sum(); v=M[k][i0]; # noise floor from neighbours of similar flux
    e=max(Er[k][i0],(Sd[k][i0]/np.sqrt(n)) if n>1 else 0); print(' ',k,'n',n,'flux %.3f +- %.3f  visit scatter %.3f'%(v,e,Sd[k][i0]),'AB %.2f Vega %.2f'%(mag(v),mag(v)-VEGA[k[1]]),'err %.3f'%(1.0857*e/v),'| aperture r=2: rel',np.round(M2[k][i0],3))
print('\ncolours Vega (F555W-F814W, F435W-F555W)')
for e in ('2005','2016','2019','2025'):
    a,b,c=[mag(M[(e,q)][i0])-VEGA[q] for q in('F435W','F555W','F814W')]; print(' ',e,'V-I %.2f'%(b-c),'B-V %.2f'%(a-b))
print('single visits F555W and F814W, F435W:'); 
for b in('F435W','F555W','F814W'): print(' ',b,' '.join('%s_%s:%.2f'%(ep[i],f[i].split('_')[2],Y[i][i0]) for i in np.argsort(f) if fl[i]==b))
# neighbours
def dm(a,b,q): return -2.5*np.log10(np.clip(M[(a,q)],Er[(a,q)],None)/np.clip(M[(b,q)],Er[(b,q)],None))   # mag(a)-mag(b)
t={ (a,b,q):dm(a,b,q)[i0] for a,b in(('2005','2019'),('2025','2019'),('2025','2005')) for q in('F435W','F555W','F814W')}
print('\nmagnitude change of target (first minus second; positive = first epoch fainter)'); 
for k,v in t.items(): print(' ',k,'%.2f'%v)
ok=near&(ds<275)&np.isfinite(L[:,2]); peak=np.maximum(np.maximum(M[('2005','F555W')],M[('2019','F555W')]),M[('2025','F555W')]); pk8=np.maximum(np.maximum(M[('2005','F814W')],M[('2019','F814W')]),M[('2025','F814W')])
for lim in (4.,2.,1.,.5,.3):
    g=ok&(peak>lim)&(pk8>lim); print('\nneighbours with peak flux >%.1f (AB<%.2f) in both F555W and F814W: %d'%(lim,25-2.5*np.log10(lim),g.sum()))
    for a,b in(('2005','2019'),('2025','2019'),('2025','2005')):
        for q in('F555W','F814W'):
            d=dm(a,b,q)[g]; m=np.median(d); s=1.4826*np.median(np.abs(d-m)); print('   ',a,b,q,'median %.3f robust scatter %.3f  max|d| %.2f  target %.2f'%(m,s,np.abs(d).max(),t[(a,b,q)]))
    sig=lambda a,b,q: np.abs(M[(a,q)]-M[(b,q)])/np.hypot(np.hypot(Er[(a,q)],Er[(b,q)]),.03*np.maximum(M[(a,q)],M[(b,q)]))
    fade=(dm('2025','2019','F555W')>.5*t[('2025','2019','F555W')])&(dm('2025','2019','F814W')>.5*t[('2025','2019','F814W')])&(sig('2025','2019','F555W')>5)&(sig('2025','2019','F814W')>5)
    rise=(dm('2005','2019','F555W')>.5*t[('2005','2019','F555W')])&(dm('2005','2019','F814W')>.5*t[('2005','2019','F814W')])&(sig('2005','2019','F555W')>5)&(sig('2005','2019','F814W')>5)
    print('    fade 2019-2025 like target (half size, both filters, >5 sig):',int((fade&g).sum()),' rise 2005-2019 like target:',int((rise&g).sum()),' both:',int((fade&rise&g).sum()))
    for j in np.nonzero((fade|rise)&g)[0][:12]: print('      star',j,'dist px %.0f'%ds[j],'xy',L[j,:2].round(1),'F555W',[round(float(M[(e,'F555W')][j]),2) for e in('2005','2016','2019','2025')],'F814W',[round(float(M[(e,'F814W')][j]),2) for e in('2005','2016','2019','2025')])
    any1=g&((np.abs(dm('2025','2019','F555W'))>1)&(sig('2025','2019','F555W')>5)); print('    any change >1 mag 2019-2025 in F555W at >5 sig:',int(any1.sum()))
print('\nstars in list within 5 px of target:',[(int(j),round(float(ds[j]),2),[round(float(M[(e,'F814W')][j]),2) for e in('2005','2019','2025')]) for j in np.nonzero((ds<5)&(ds>0))[0]])
# position of the source in 2019 and 2025, F814W and F555W, in aligned stacks
st=np.load(P+'_stacks.npz'); 
def cen(im,x,y,h=2):
    x0,y0=int(round(x)),int(round(y)); s=im[y0-h:y0+h+1,x0-h:x0+h+1]; yy,xx=np.mgrid[-h:h+1,-h:h+1]; 
    r=least_squares(lambda p:(p[0]*np.exp(-((xx-p[1])**2+(yy-p[2])**2)/2/p[3]**2)+p[4]-s).ravel(),[s.max(),x-x0,y-y0,1.,0]); return x0+r.x[1],y0+r.x[2]
for a,b in(('2005_F814W','2019_F814W'),('2025_F814W','2019_F814W'),('2005_F555W','2019_F555W')):
    g=np.nonzero(ok&(M[tuple(a.split('_'))]>1)&(M[tuple(b.split('_'))]>1)&(ds<200))[0]; d=[]
    for j in g:
        try: u=cen(st[a],*L[j,:2]); v=cen(st[b],*L[j,:2]); d.append((u[0]-v[0],u[1]-v[1],L[j,0],L[j,1]))
        except Exception: pass
    d=np.array(d); d=d[np.abs(d[:,:2]).max(1)<1.5]; u=cen(st[a],*L[i0,:2]); v=cen(st[b],*L[i0,:2]); med=np.median(d[:,:2],0); mad=1.4826*np.median(np.abs(d[:,:2]-med),0)
    print('position',a,'minus',b,'target',np.round([u[0]-v[0]-med[0],u[1]-v[1]-med[1]],3),'px; neighbours scatter',mad.round(3),'n',len(d))
print('\nvisit-to-visit scatter inside an epoch, neighbours with flux > 2, and target (relative)')
for k in key:
    m=(ep==k[0])&(fl==k[1])
    if m.sum()<2: continue
    g=ok&(M[k]>2); r=np.nanstd(Y[m][:,g],0,ddof=1)/M[k][g]; print('  ',k,'n',g.sum(),'median %.3f  90%% %.3f  max %.3f'%(np.median(r),np.quantile(r,.9),r.max()),'target %.3f'%(Sd[k][i0]/M[k][i0]))
