"""Colour-dependent refraction and blending checks"""
from fitall import *;import epochs as E
A=E.A;D=joint(raw_gaia(),[new()]);P,e,tp=best_orbit(D)[1:];_,q=lsq(D,xorb(D,P,e,tp));nl=D.L.shape[1]
def orb(t):
    pa,pd_=pf(t);t=np.asarray(t)-2017.5;o,z=np.ones(len(t)),np.zeros(len(t));B=np.r_[:4,nl:len(q)];return np.column_stack([o,z,t,z,pa,xorb(D,P,e,tp,t,o,z)])@q[B],np.column_stack([z,o,z,t,pd_,xorb(D,P,e,tp,t,z,o)])@q[B]
T=A[(A.star==E.TID)].copy();a,d=orb(T.t.values);x0,y0=E.straight(T.t.values);T['rE']=T.x-T.mx+x0-a;T['rN']=T.y-T.my+y0-d
for i in T.index:
    k=T.img[i]
    if k in E.EDGE:T.loc[i,'sx']=max(T.sx[i],E.mad(E.EDGE[k].x));T.loc[i,'sy']=max(T.sy[i],E.mad(E.EDGE[k].y))
T=T[T.edge>.12];T['hemi']=np.where(T.zx>0,'ha-','ha+')
def s(q):w,v=1/q.sx**2,1/q.sy**2;return pd.Series(dict(n=len(q),E=(q.rE*w).sum()/w.sum(),eE=w.sum()**-.5,N=(q.rN*v).sum()/v.sum(),eN=v.sum()**-.5))
print('residual from the joint orbit, mas');print(T.groupby(['sv','band']).apply(s,include_groups=False).round(1).to_string())
# slope against refraction direction (mas per unit tan z), all images
for sv,Q in(('decam+vista',T[T.sv!='ps1']),('ps1',T[T.sv=='ps1'])):
    for c,z,sg in(('rE','zx','sx'),('rN','zy','sy')):
        w=1/Q[sg]**2;X=np.column_stack([np.ones(len(Q)),Q[z]]);C=np.linalg.inv((X.T*w.values)@X);b=C@((X.T*w.values)@Q[c]);print(sv,c,'slope %.1f +- %.1f mas per tan z'%(b[1],C[1,1]**.5))
# PSF residuals of the target against like stars
import glob
for f in sorted(glob.glob('meas/*.csv')):
    m=pd.read_csv(f)
    if E.TID not in m.source_id.values:continue
    m['G']=E.g.G.reindex(m.source_id).values;t=m[m.source_id==E.TID].iloc[0];c=m[abs(m.G-t.G)<.5];r=c.rms/c.flux;print(t.img[:28],str(t.filt)[:2],'fwhm %.2f'%t.fwhm,'rms/flux pct %.0f of %d'%((r<t.rms/t.flux).mean()*100,len(c)),'mag-G excess %.2f'%(-2.5*np.log10(t.flux)-t.G-np.median(-2.5*np.log10(c.flux)-c.G)),end=' ; ')
