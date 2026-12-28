"""Test T2a: partner lines expected if the 4.49 micron line is magnesium or argon.   python3 partner_lines.py
"""
import os
# T2a: partner lines under the two readings of the 4.49 um line; single exposures; null = same fit at 200 other wavelengths in the same detector band
import numpy as np; c=299792.458
cen={'A':4.4885,'B':4.5009,'C':4.4968}
RD={'Mg':(4.4871,{'[Al V] 2.905':2.9045,'[Al VI] 3.660':3.6597,'[Mg VIII] 3.028':3.0279,'[Si VII] 2.481':2.4807,'[Si VI] 1.963':1.9646}),'Ar':(4.5295,{'[Ca IV] 3.207':3.2068,'[Ca V] 4.159':4.1585,'[K III] 4.618':4.618,'[S III] 0.953':0.9533})}
D={k:np.array([[float(x) for x in l.split(',')[1:]] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'knot_exposures.csv')) if l.split(',')[0]==k]) for k in 'ABC'}
def amp(s,l,excl):
    R=l/np.interp(l,np.sort(s[np.isfinite(s).all(1)][:,0]),s[np.isfinite(s).all(1)][np.argsort(s[np.isfinite(s).all(1)][:,0]),5])
    w,f,e=s[:,0],s[:,1],s[:,2]; hw=3.0*l/R; m=np.isfinite(s[:,:3]).all(1)&(abs(w-l)<hw)&(e>0)&(e<3000)
    for a in excl: m&=~((abs(w-a)<1.3*a/R)&(abs(l-a)>1e-3))
    if m.sum()<6: return np.nan,np.nan
    w,f,e=w[m],f[m],e[m]; g=np.exp(-((w-l)*R*2.355/l)**2/2); 
    if (g>.5).sum()<2: return np.nan,np.nan
    A=np.stack([g,np.ones_like(w),w-l],1); W=1/e
    for _ in range(5):
        C=np.linalg.pinv((A*W[:,None]).T@(A*W[:,None])); q=C@((A*W[:,None]).T@(f*W)); r=(f-A@q)/e; W=1/e*np.where(abs(r)>4*max(1,1.48*np.median(abs(r))),.1,1)
    return q[0],C[0,0]**.5
for nm,(l0,P) in RD.items():
    for p,lr in P.items():
        out=[]
        for k in 'ABC':
            v=cen[k]/l0-1; l=lr*(1+v); ex=[cen[k]]; a,e=amp(D[k],l,ex); band=[(0.74,1.12),(1.12,1.66),(1.66,2.41),(2.43,3.8),(3.83,4.4),(4.55,4.98)]; b=next(b for b in band if b[0]<=l<b[1]) if any(b[0]<=l<b[1] for b in band) else (l-.1,l+.1)
            N=[amp(D[k],x,ex) for x in np.linspace(max(b[0],l-.45),min(b[1],l+.45),200) if abs(x-l)>.03*l/1.0*.7]; z=np.array([x/y for x,y in N]); z=z[np.isfinite(z)]; sc=max(1,1.48*np.median(abs(z-np.median(z)))); out.append((a,e*sc,np.median(z)*e))
        a=np.array(out); a=a[np.isfinite(a).all(1)]
        if not len(a): print(nm,p,'no data'); continue
        W=1/a[:,1]**2; m=((a[:,0]-a[:,2])*W).sum()/W.sum(); s=W.sum()**-.5
        print(f'{nm} {p:16s} joint {m:6.0f} +- {s:4.0f} uJy = {m/s:+.1f} sigma | '+' '.join(f'{k}:{x[0]:.0f}+-{x[1]:.0f}' for k,x in zip('ABC',out)))
# both 4.49/4.53 lines, common speed
for k in 'ABC':
    s=D[k]; m=np.isfinite(s[:,:3]).all(1)&(s[:,0]>4.42)&(s[:,0]<4.62)&(s[:,2]<900); w,f,e=s[m,0],s[m,1],np.hypot(s[m,2],.05*np.nanmax(s[m,1])); R=w/s[m,5]; best={}
    for lab,(a,b) in {'main=Mg, partner Ar':(4.4871,4.5295),'main=Ar, partner Mg':(4.5295,4.4871)}.items():
        for l in np.arange(4.475,4.515,.0005):
            v=l/a; A=np.stack([np.exp(-((w-x)*R*2.355/x)**2/2) for x in (l,b*v)]+[np.ones_like(w),w-4.5],1)/e[:,None]; C=np.linalg.pinv(A.T@A); q=C@A.T@(f/e); x=((f/e-A@q)**2).sum()
            if lab not in best or x<best[lab][0]: best[lab]=(x,l,(v-1)*c,q[0],q[1],C[1,1]**.5*max(1,x/(len(w)-5))**.5)
    print(k,len(w),{a:[round(float(y),4) if i==1 else round(float(y)) for i,y in enumerate(b)] for a,b in best.items()})
