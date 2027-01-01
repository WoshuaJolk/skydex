# independent position in SPHEREx (2025-26) vs the WISE place, fitted from zero motion
import sys;sys.path.insert(0,'work')
import inspect,re,numpy as np,sx
src=inspect.getsource(sx.one).replace('def one(','def one2(')
src=src.replace("    A=np.array([c[g] for c in cols]).T;","    e=.25; cols+=[(psf(d,x+e,y,xx,yy)-psf(d,x-e,y,xx,yy))/(2*e),(psf(d,x,y+e,xx,yy)-psf(d,x,y-e,xx,yy))/(2*e)]\n    A=np.array([c[g] for c in cols]).T;")
src=re.sub(r"    return lam,bw.*","    ch=max(chi,1); J=w.pixel_to_world_values([[x,y],[x+1,y],[x,y+1]]) if 0 else w.all_pix2world([[x,y],[x+1,y],[x,y+1]],0)\n    c0=np.cos(np.radians(J[0,1])); ex=(J[1]-J[0])*3600*np.array([c0,1]); ey=(J[2]-J[0])*3600*np.array([c0,1])\n    return lam,s[0],s[-2],s[-1],C[0,0]*ch,C[-2,-2]*ch,C[-1,-1]*ch,ex,ey,mjd",src)
exec(src,sx.__dict__)
from ts import nbrs
orig=sx.one
def go(a):
    nm,ra,de,pa,pd=a.split(','); ra,de,pa,pd=map(float,(ra,de,pa,pd))
    nb,o=nbrs(ra,de); nb=nb[np.hypot(o[:,0],o[:,1])>3.5]
    sx.one=sx.one2
    n,R=sx.spec(ra,de,0,0,2016.6,nb)
    R=[r for r in R if (1.2<r[0]<1.33 or 1.52<r[0]<1.66 or 3.8<r[0]<4.5) and r[1]>2*r[4]**.5]
    # weighted: displacement = s_dx/flux, model I(x-dx) => deriv col = -dx*F with sign: psf(x+dx)=psf+dx*dpsf
    lam=np.array([r[0] for r in R]); D=[];S=[]
    med={b:np.median([r[1] for r in R if lo<r[0]<hi]) for b,lo,hi in (('J',1.2,1.33),('H',1.52,1.66),('M',3.8,4.5)) if any(lo<r[0]<hi for r in R)}
    for r in R:
        F=med['J' if r[0]<1.4 else 'H' if r[0]<1.7 else 'M']; D.append((r[2]*r[7]+r[3]*r[8])/F); S.append(((r[5]+r[6])/2)**.5/F*6.15)
    D,S=np.array(D),np.array(S); q=S<4; D,S=D[q],S[q]; yr=2000+(np.mean([r[9] for r in R])-51544.5)/365.25-2016.6
    out=[]
    for i in (0,1):
        m=np.median(D[:,i]); k=abs(D[:,i]-m)<3*1.48*np.median(abs(D[:,i]-m)); w=1/S[k]**2; v=(w*D[k,i]).sum()/w.sum(); e=max(w.sum()**-.5,D[k,i].std()/k.sum()**.5); out.append((v,e))
    print(nm,'n',len(S),'yr %.1f'%yr,'offset E %.2f±%.2f N %.2f±%.2f'%(*out[0],*out[1]),' expected E %.2f N %.2f'%(pa*yr,pd*yr),flush=True)
for a in sys.argv[1:]: go(a)
