from raw import *
from astropy.wcs import WCS
import warnings
warnings.simplefilter('ignore')
def smad(a):
 return np.nanmedian(abs(a-np.nanmedian(a)))*1.482602
def measure(n,r,D):
 z=np.load('raw/'+n+'.npz');raw=z['cube'].astype(float)
 p=np.load('cal/'+n+'.npz')
 h=fits.Header.fromstring(p['header'].item(),sep='\n');w=WCS(h)
 k=json.load(open('cal/'+n+'.json'))
 u=raw[-1]-raw[0]
 valid=(p['dq']==0)&np.isfinite(p['im'])
 corr=np.corrcoef(np.clip(u[valid],-100,300),np.clip(p['im'][valid],-.3,1.5))[0,1]
 A=np.sign(corr)*(raw[5]-raw[3]-raw[2]+raw[0]);A[~valid]=np.nan
 A-=np.nanmedian(A,axis=0)[None,:];A-=np.nanmedian(A,axis=1)[:,None]
 A=np.clip(A/smad(A),-6.,6.)
 deg=np.array([np.cos(np.deg2rad(r.de)),1])*3600.
 xy=w.all_world2pix(np.array([r.ra,r.de])+np.array([[0,0],[.05,0],[0,.05]])/deg,0)
 J=(xy[1:]-xy[0]).T/.05
 center=xy[0]-[k['x1'],k['y1']]+J@[r.d_e,r.d_n]
 delta=np.array([r.vr,r.vd])*1.5*53.684/3600.
 shift=np.vstack([delta,[-delta[1],delta[0]]])@J.T
 points=D@J.T+center
 sig=k['psf']
 u,v=np.meshgrid(np.arange(-4,5),np.arange(-4,5));off=np.stack([u.ravel(),v.ravel()],axis=1)
 pix=np.rint(points[:,None,:]).astype(int)+off
 rel=pix-points[:,None,:]
 val=A[pix[:,:,1],pix[:,:,0]]
 ok=np.isfinite(val)
 b=np.nan_to_num(val)
 s=[]
 for step in shift:
    P=np.exp(-.5*((rel-step)**2).sum(2)/sig**2)-np.exp(-.5*((rel+step)**2).sum(2)/sig**2)
    P=P*ok;P-=ok*P.sum(1)[:,None]/ok.sum(1)[:,None]
    norm=np.sqrt(np.sum(P**2,axis=1))
    score=(b*P).sum(1)/norm
    score[norm<.65*np.nanmedian(norm)]=np.nan
    s.append(score)
 return np.stack(s),corr,center,shift[0]
def run():
 z=pd.concat([pd.read_csv('sw'+str(i)+'.csv')for i in range(2)],ignore_index=True)
 a=np.arange(-65,66)*.065
 grid=np.stack(np.meshgrid(a,a),axis=-1).reshape(-1,2)
 D=np.vstack([[0.,0.],grid[np.linalg.norm(grid,axis=1)>.5]])
 out=[]
 for r in z.itertuples():
    score,corr,c,s=measure(r.obs_id,r,D)
    print(r.obs_id,round(corr,2),c.round(2),s.round(2),score[:,0].round(2),flush=True);out.append(score)
 S=np.stack(out)
 np.savez_compressed('audit.npz',scores=S.astype('f4'),D=D)
 z['raw']=S[:,0,0];z['cross']=S[:,1,0];z.to_csv('ramp.csv',index=False)
 for j,ix in enumerate([np.arange(0,12),np.arange(12,24),np.arange(24)]):
    for m in range(2):
        q=S[ix,m,:];v=np.nansum(q,0);cnt=np.isfinite(q).sum(0);v/=np.sqrt(cnt);v[cnt<.9*len(ix)]=np.nan
        print(j,m,len(ix),cnt[0],np.round([v[0],np.nanmedian(v[1:]),smad(v[1:]),np.nanmax(v[1:])],3),sum(v[1:]>=v[0]),sum(np.isfinite(v[1:])),flush=True)
if __name__=='__main__':run()
