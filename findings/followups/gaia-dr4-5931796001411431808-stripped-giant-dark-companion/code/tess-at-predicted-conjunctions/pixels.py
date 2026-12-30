"""Timing and pixel measurements. Times in BJD(TDB) - 2457000."""
from pathlib import Path
from astropy.io import fits
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
import numpy as np
import pandas as pd
import re
P=22.22255
T=613.6696
EB=2.967463
E0=2362.8832
sectors=[12,39,66,93,102,103]
# tangent plane east and north, arcsec from Gaia position
sources={'giant':(0,0),'eb':(-16.64,19.87),'v518':(-1.38,38.48),'se':(18.37,-26.81),'west':(-16.84,9.14),'close':(2.31,.89)}
def wrap(t,p):
    return (t+p/2)%p-p/2

def response(det):
    cam,ccd,x,y=det
    fs={}
    for p in Path('.').glob(f'tess*-prf-{int(cam)}-{int(ccd)}-row*-col*.fits'):
        r,c=map(int,re.search('row([0-9]+)-col([0-9]+)',p.name).groups())
        fs[c,r]=p
    xl=max(c for c,r in fs if c<x)
    xh=min(c for c,r in fs if c>x)
    yl=max(r for c,r in fs if r<y)
    yh=min(r for c,r in fs if r>y)
    a=0
    for c in (xl,xh):
        for r in (yl,yh):
            a=a+fits.getdata(fs[c,r])*(1-abs(c-x)/(xh-xl))*(1-abs(r-y)/(yh-yl))
    return a

def basis(t,p,k):
    arg=2*np.pi*t[:,None]*np.arange(1,k+1)/p
    return np.column_stack([np.cos(arg),np.sin(arg)])

def template(t,center,sigma=.30):
    return np.exp(-.5*((t-center)/sigma)**2)

class Field:
    def __init__(self,s):
        z=np.load(f's{s}.npz')
        self.s=s
        self.count,self.kept=int(z['count']),int(z['kept'])
        self.t=z['t']
        self.im=z['im']
        self.mat=z['jac']
        self.xy=z['xy']
        self.prf=response(z['det'])
        self.mid=T+P*round((self.t.mean()-T)/P)
        self.yy,self.xx=np.indices((21,21))
        self.r=np.hypot(self.xx-self.xy[0],self.yy-self.xy[1])
        self.pcs()
    def pcs(self):
        M=self.im[:,self.r>4]
        # Derive nuisance vectors without eclipse depths or target pixels.
        M=M-np.median(M,axis=0)
        M=M/np.maximum(1,np.median(np.abs(M),axis=0))
        w,u=np.linalg.eigh(M.T@M)
        self.pc=M@u[:,-10:][:,::-1]
        self.pc/=self.pc.std(0)
    def model(self,dx,dy,ap):
        x,y=self.xy+np.linalg.solve(self.mat,[dx,dy])
        v=map_coordinates(self.prf,[58+9*(self.yy[ap]-y),58+9*(self.xx[ap]-x)],order=1,mode='constant')
        return v
    def build(self,npc=5,nh=3,mask=.17,neb=4):
        seg=np.cumsum(np.r_[False,np.diff(self.t)>.35])
        self.use=(np.abs(wrap(self.t-E0,EB))>mask)&(np.bincount(seg)[seg]>=100)
        t=self.t[self.use]
        seg=seg[self.use]
        cols=[]
        for j in np.unique(seg):
            cols.append((seg==j)[:,None]*np.column_stack([np.ones(len(t)),t-t.mean(),self.pc[self.use,:npc]]))
        B=np.column_stack(cols+[basis(t-E0,2*EB,neb),basis(t-T,P,nh)])
        self.B=B
        self.Q=np.linalg.qr(B)[0]
        self.times=t
        return self
    def aperture(self,offset=(0,0),size=3):
        x,y=self.xy+np.linalg.solve(self.mat,offset)
        return (np.abs(self.xx-np.rint(x))<=size)&(np.abs(self.yy-np.rint(y))<=size)
    def imgs(self,ap):
        f=self.im[self.use][:,ap]
        return f-self.Q@(self.Q.T@f)
    def maps(self,f,centers,sigma=.30):
        G=template(self.times[:,None],np.atleast_1d(centers),sigma)
        return self.project(f,G,sigma*np.sqrt(np.pi)*48)
    def project(self,f,G,full):
        U=G-self.Q@(self.Q.T@G)
        power=np.sum(U**2,axis=0)
        m=-(U.T@f)/np.maximum(power[:,None],1.e-10)
        return m,np.sum(G**2,axis=0)/full,power/full
    def spatial(self,ap,sd=None):
        if sd is None:sd=np.ones(ap.sum())
        b=np.stack([np.ones(ap.sum()),self.xx[ap]-self.xy[0],self.yy[ap]-self.xy[1]],axis=1)
        def design(names):
            return np.column_stack([self.model(*sources[n],ap) for n in names]+[b])
        def weights(X):
            return (np.linalg.pinv(X/sd[:,None])/sd)[0]
        return weights(design(['giant'])),weights(design(['giant','eb','v518','se'])),b
    def calibrate(self):
        ap=self.aperture()
        f=self.imgs(ap)
        grid=np.arange(self.times.min()+.5,self.times.max()-.5,.125)
        maps,cov,info=self.maps(f,grid)
        # Noise map from off-conjunction windows. Pixel noise is correlated.
        k=(np.abs(wrap(grid-self.mid,P))>1.5)&(np.abs(wrap(grid-self.mid+P/2,P))>1.2)&(cov>.65)&(info>.16)
        ctrl=maps[k]
        sd=ctrl.std(axis=0)
        w,joint,b=self.spatial(ap,sd)
        return ap,f,sd,w,joint,b,ctrl

def locate(d,ap,m,sd,b):
    def cost(x):
        a=np.column_stack([d.model(*x,ap),b])
        h=np.linalg.lstsq(a/sd[:,None],m/sd,rcond=None)[0]
        return (m-a@h)/sd
    seed=min(sources.values(),key=lambda v:np.linalg.norm(cost(v)))
    r=least_squares(cost,seed,bounds=(-45,45),diff_step=1e-4)
    return r.x

def binary_map(d,ap):
    # Independently localize the much deeper eclipses of the known neighbor.
    d.build(mask=0,neb=0)
    g=np.exp(-.5*(wrap(d.times-E0,EB)/.058)**2)
    u=g-d.Q@(d.Q.T@g)
    return -(u@d.imgs(ap))/(u@u)

def fixed(d,ap,sd,w):
    m,c,i=d.maps(d.imgs(ap),[d.mid])
    return m[0]@w,c[0],i[0]

def measure(d,tables):
    d.build()
    ap,f,sd,w,joint,b,ctrl=d.calibrate()
    m,cov,info=d.maps(f,[d.mid])
    m=m[0]
    y=f@w
    g=template(d.times,d.mid)
    u=g-d.Q@(d.Q.T@g)
    amp=m@w
    pos=locate(d,ap,m,sd,b)
    # Fit baseline with central +-0.85 d masked. This time profile
    # uses no assumed eclipse shape or amplitude.
    far=np.abs(d.times-d.mid)>.85
    baseline=d.B@np.linalg.lstsq(d.B[far],y[far],rcond=None)[0]
    for t0,r,h,q in zip(d.times,y,u,y-baseline):
        tables['series'].append([d.s,t0,r,h,q])
    # Sensitivity to event time, width, and omission of a shape template.
    offsets=np.arange(-100,101)*.01
    trial,ct,it=d.maps(f,d.mid+offsets)
    scores=(trial@w)*np.sqrt(it)
    best=offsets[np.argmax(scores)]
    for z,v,a0,b0 in zip(offsets,trial@w,ct,it):
        tables['timing'].append([d.s,z,v,a0,b0])
    ac=[]
    for width in [.2,.4]:
        ac.append(d.maps(f,d.mid,width)[0][0]@w)
    core=np.abs(d.times-d.mid)<=.25
    box=np.median((baseline-y)[core])
    # Same phase in every sector. A sector can cover two edges of a cycle.
    phases=P*np.arange(-500,500)/1000
    G=np.exp(-.5*(wrap(d.times[:,None]-T-phases,P)/.30)**2)
    tt,cc,ii=d.project(f,G,.30*np.sqrt(np.pi)*48)
    for ph,v,cv,powr in zip(phases,tt@w,cc,ii):
        tables['phases'].append([d.s,ph,v,cv,powr])
    for code,(dx,dy) in refs.items():
        region=d.aperture((dx,dy),2)
        ff=d.imgs(region)
        pr=d.model(dx,dy,region)
        X=np.column_stack([pr,np.ones(len(pr)),d.xx[region],d.yy[region]])
        wt=np.linalg.pinv(X)[0]
        a,c,i=d.project(ff,G,.30*np.sqrt(np.pi)*48)
        signal=a@wt
        ok=(np.abs(phases)>1.5)&(c>.65)&(i>.16)
        tables['controls'].append([d.s,code,dx,dy,signal[500],np.std(signal[ok])])
    eb=binary_map(d,ap)
    ebxy=locate(d,ap,eb,sd,b)
    for row in zip(d.xx[ap]-d.xy[0],d.yy[ap]-d.xy[1],m,sd,w,eb,*[d.model(*z,ap) for z in sources.values()]):
        tables['maps'].append([d.s,*row])
    tables['windows'].append([d.s,int(round((d.mid-T)/P)),d.mid,d.count,d.kept,len(d.t),len(y),core.sum(),cov[0],info[0],
         amp,np.std(ctrl@w),m@joint,np.std(ctrl@joint),*pos,*ebxy,best,*ac,box])
    for npar in [(3,3,.17,4),(7,3,.17,4),(5,2,.17,4),(5,4,.17,4),(5,5,.17,4),(5,6,.17,4),(5,8,.17,4),
                 (5,3,.22,4),(5,3,.14,4),(5,3,.17,6)]:
        d.build(*npar)
        tables['sensitivity'].append([d.s,*npar,*fixed(d,ap,sd,w)])
    print(d.s,'amplitude / joint / box / center shift',np.round([amp,m@joint,box,best],3),'location/EB',np.round([*pos,*ebxy],2),flush=True)
    # Inject off-event signals at two amplitudes into the pixels before deriving
    # the nuisance components. Keep the original extraction weights for both fits.
    d.build()
    image=d.im
    stamp=d.model(0,0,np.ones((21,21),bool)).reshape(21,21)
    for offset in [-7.,-3.,3.,7.]:
        mid=d.mid+offset
        t0=d.maps(d.imgs(ap),mid)
        if t0[1][0]<.55 or t0[2][0]<.12:continue
        for depth in [20.,60.]:
            d.im=image-template(d.t,mid)[:,None,None]*stamp*depth
            d.pcs()
            d.build()
            after=d.maps(d.imgs(ap),mid)[0][0]@w
            before=t0[0][0]@w
            tables['injections'].append([d.s,offset,depth,before,after,(after-before)/depth])
        d.im=image
        d.pcs()
        d.build()

refs={'5931795142417910272':(63.299,-94.416),'5931795108058183424':(142.439,-13.155),'5931795073698435200':(142.903,-34.62),
      '5931790057175758464':(-59.038,-124.081),'5931795314216643968':(110.904,29.759)}
labels={'windows':'s E mid images quality_zero bins used core coverage information amplitude noise joint joint_noise east north eb_east eb_north shift narrow wide box',
        'series':'s time residual projected profile','timing':'s shift amplitude coverage information',
        'phases':'s shift amplitude coverage information','controls':'s source east north amplitude noise',
        'maps':'s x y deficit scatter weight eb_deficit '+' '.join(sources),
        'sensitivity':'s components harmonics mask binary_harmonics amplitude coverage information',
        'injections':'s shift depth before after recovery'}
if __name__=='__main__':
    tables={key:[] for key in labels}
    for sector in sectors:
        measure(Field(sector),tables)
    for key,rows in tables.items():
        pd.DataFrame(rows,columns=labels[key].split()).to_csv(key+'.csv',index=False,float_format='%.8g')
