from analysis import *
import warnings,io
from scipy.ndimage import gaussian_filter
warnings.simplefilter('ignore')
def grid():
 u=np.arange(-12,13)*2.55
 x,y=np.meshgrid(u,u);k=np.hypot(x,y)>4
 return np.r_[[[0.,0.]],np.c_[x[k],y[k]]]
def get(r):
 with fits.open(path(r))as h:
    w=WCS(h[1].header);f=h[1].data.astype('f8')
    s=r.ps;x,y=r.x,r.y
    a,b=max(0,int(x)-360),max(0,int(y)-360);f=f[b:int(y)+360,a:int(x)+360]
    f-=np.nanmedian(f);f=np.nan_to_num(f)
 scale=np.array([3600*np.cos(np.deg2rad(r.pde)),3600])
 k=np.arange(-6,7);p=np.exp(-.5*k**2/s**2);p=np.outer(p,p);p/=p.sum();p-=p.mean()
 from scipy.signal import fftconvolve
 im=fftconvolve(f,p,'same')/(p*p).sum();im-=np.median(im)
 sd=1.482602*np.median(abs(im))
 def score(U):
    X=w.all_world2pix((U+[r.de,r.dn])/scale+[r.pra,r.pde],0)-[a,b]
    return map_coordinates(im,X[:,::-1].T,order=3,cval=np.nan)/sd
 return score,sd
def run(yr=17):
 q=pd.read_csv(f'data{yr}.csv')
 scale=[3600*np.cos(np.deg2rad(q.pde.mean())),3600]
 g=grid()
 stat={}
 for side,cols in [('joint',['pra','pde']),('later',['oldra','oldde'])]:
    d=q[cols].values
    V=(d-d.mean(0))*scale
    offset=(d-q[['pra','pde']].values)*scale
    for k in ['forward','stationary','reverse']:stat[k]=[]
    for i,r in enumerate(q.itertuples()):
        s,sd=get(r); scores=[]
        for m,k in enumerate(['forward','stationary','reverse']):
            p=s(g+offset[i]-m*V[i]);stat[k].append(p);scores.append(p[0])
        print(r.key,side,np.round(scores,2),r.zp-2.5*np.log10(sd*scores[0]),flush=True)
    u=pd.DataFrame(g,columns=['east','north'])
    for k in stat:
      a=np.stack(stat[k]);u[[k+str(i)for i in range(len(q))]]=a.T
      v=np.nanmean(np.clip(a,-5,5),axis=0);v[np.isfinite(a).sum(0)<.75*len(q)]=np.nan;u[k]=v
    u['gain']=u.forward-np.maximum(u.stationary,u.reverse)
    for k in ['forward','gain']:
       print(side,k,u[k][0],np.sum(u[k].iloc[1:]>=u[k][0]),np.isfinite(u[k].iloc[1:]).sum(),flush=True)
    u.to_csv(f'rank{yr}-'+side+'.csv',index=False,float_format='%.6g')
if __name__=='__main__':run(15);run(17)
