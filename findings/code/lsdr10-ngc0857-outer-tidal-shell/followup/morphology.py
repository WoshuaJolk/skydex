import numpy as np, json,hashlib
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter,binary_dilation
from scipy.optimize import least_squares
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
RA,DEC=33.15396537650555,-31.944630212617
PA=np.deg2rad(115.214);RREF=152.078
stars=[(33.187364,-32.011827),(33.210383,-31.968418),(33.087220,-31.924590),(33.084996,-31.925568),(33.135405,-31.900876),(33.159108,-31.876181)]
# fixed template; alternative model comparisons, no calibrated likelihood
def grid(filename,star_rad=16.):
 h=fits.getheader(filename);im=np.squeeze(fits.getdata(filename)).astype(float)
 w=WCS(h);y,x=np.indices(im.shape);ra,dec=w.all_pix2world(x,y,0)
 E=(ra-RA)*np.cos(np.deg2rad(DEC))*3600;N=(dec-DEC)*3600
 U=E*np.sin(PA)+N*np.cos(PA)-RREF;V=E*np.cos(PA)-N*np.sin(PA)
 r=np.hypot(E,N);hp=im-gaussian_filter(im,4 if 'DSS' in filename else 8);t=(r>190)&(r<230);sig=1.4826*np.median(abs(hp[t]-np.median(hp[t])))
 mask=~np.isfinite(im)|binary_dilation((hp>5*sig)&(r>30),iterations=3 if 'DSS' in filename else 6)
 for a,d in stars:mask|=np.hypot((ra-a)*np.cos(np.deg2rad(d))*3600,(dec-d)*3600)<star_rad
 edges=np.arange(-54,57,3.)
 tot=np.histogram2d(U.ravel(),V.ravel(),bins=[edges,edges])[0];g=~mask
 cnt=np.histogram2d(U[g],V[g],bins=[edges,edges])[0];sumv=np.histogram2d(U[g],V[g],bins=[edges,edges],weights=im[g])[0]
 data=np.divide(sumv,cnt,out=np.full_like(sumv,np.nan),where=cnt>0);m=(cnt>=.6*tot)&(cnt>0)&np.isfinite(data)
 mid=(edges[1:]+edges[:-1])/2;u,v=np.meshgrid(mid,mid,indexing='ij');bg=np.median(data[m]);norm=np.percentile(data[m],95)-np.percentile(data[m],5)
 return u,v,(data-bg)/norm,m,float(norm),float(bg),np.arange(len(mid)),cnt
def profiles(name,u,v,par):
 # coordinates relative to patch center; true shell R uses host position
 A,du,dv,a,b,c,theta=par[:7]
 ca,sa=np.cos(theta),np.sin(theta)
 X=(u-du)*ca+(v-dv)*sa; Y=-(u-du)*sa+(v-dv)*ca
 if name=='sersic':
  q=b;nn=c
  z=np.sqrt(X**2+Y**2/q**2)/a
  bn=2*nn-1/3+4/(405*nn)+46/(25515*nn**2)
  return A*np.exp(-bn*z**(1/nn))
 if name=='ribbon':
  z=X; w=np.where(z<=0,a,b);return A*np.exp(-.5*(z/w)**2-.5*(Y/c)**2)
 # host-centred circular shell: radius, center azimuth set by radial-and-tangential centre point
 RR=np.hypot(RREF+u,v); R0=np.hypot(RREF+du,dv); phi=np.arctan2(v,RREF+u)-np.arctan2(dv,RREF+du)
 z=RR-R0;w=np.where(z<=0,a,b)
 # angular profile width c corresponds to arc length
 return A*np.exp(-.5*(z/w)**2-.5*(R0*phi/c)**2)
def model(name,u,v,par,quadratic):
 z=profiles(name,u,v,par)
 k=par[7:];u=u/54;v=v/54
 return z+k[0]+k[1]*u+k[2]*v+(k[3]*u*u+k[4]*u*v+k[5]*v*v if quadratic else 0)
def fit(name,u,v,z,train,quad):
 # one shell uses same dummy theta param (unidentified but ignored); no advantage in score
 g=3+(3 if quad else 0)
 if name=='sersic':
  lo=[0,-22,-22,4,.15,.14,-np.pi];hi=[8,22,22,60,1,4,np.pi];init=[[1,0,0,20,.55,.5,np.pi/2],[1,0,0,15,.5,1,0]]
 else:
  lo=[0,-22,-22,3,2,5,-np.pi/2];hi=[8,22,22,60,60,65,np.pi/2];init=[[1,0,0,15,8,28,0],[1,5,0,8,18,22,.3]]
 best=None
 for init0 in init:
  res=least_squares(lambda p:(model(name,u[train],v[train],p,quad)-z[train]),init0+[0]*g,bounds=(lo+[-5]*g,hi+[5]*g),loss='soft_l1',f_scale=.12,max_nfev=350)
  if best is None or res.cost<best.cost:best=res
 return best.x
def run(filename):
 u,v,z,valid,norm,bg,mid,cnt=grid(filename)
 # four checkerboard folds in independent 12"x12" blocks; no pixelwise splitting 
 fold=((np.floor((u+54)/12).astype(int)%2)*2+np.floor((v+54)/12).astype(int)%2).astype(int)
 res={'file':filename,'input_sha256':hashlib.sha256(Path(filename).read_bytes()).hexdigest(),'valid_bins':int(valid.sum()),'scale':norm,'background':bg,'fits':{}}
 panels={}
 for quad in [False,True]:
  row={}
  for name in ['shell','ribbon','sersic']:
   pred=np.full_like(z,np.nan);params=[]
   for f in range(4):
    train=valid&(fold!=f);test=valid&(fold==f)
    q=fit(name,u,v,z,train,quad);pred[test]=model(name,u[test],v[test],q,quad);params.append(q.tolist())
   errs=pred[valid]-z[valid];rmse=np.sqrt(np.mean(errs**2));mae=np.mean(abs(errs))
   allq=fit(name,u,v,z,valid,quad);full=model(name,u,v,allq,quad);row[name]={'heldout_rmse_norm':float(rmse),'heldout_mae_norm':float(mae),'fold_rmse':[float(np.sqrt(np.mean((pred[valid&(fold==f)]-z[valid&(fold==f)])**2))) for f in range(4)],'fit_params':allq.tolist(),'n':int(valid.sum())}
   if not quad:panels[name]=full
  res['fits']['quadratic' if quad else 'plane']=row
 return res,(z,valid,panels)
def main():
 src=['ls-dr10-r.fits','des-dr1-r.fits','DSS2-Red.fits'];res=[];imgs=[]
 for f in src:
  if not Path(f).exists():continue
  try:
   r,img=run(f);res.append(r);imgs.append(img);print(f,{bg:{m:round(v['heldout_rmse_norm'],4) for m,v in row.items()} for bg,row in r['fits'].items()},flush=True)
  except Exception as e:print(f,type(e).__name__,str(e),flush=True);continue
  Path('morphology-results.json').write_text(json.dumps(res,indent=2))
 fig,axs=plt.subplots(len(imgs),4,figsize=(12,3.3*len(imgs)),squeeze=False)
 for i,(z,mask,pred) in enumerate(imgs):
  imgs2=[np.where(mask,z,np.nan)]+[np.where(mask,pred[m],np.nan) for m in ['shell','ribbon','sersic']]
  for j,(a,title) in enumerate(zip(imgs2,['Data','Host-centred shell','Straight asymmetric patch','Elliptical Sérsic'])):
   axs[i,j].imshow(a.T,origin='lower',extent=[-54,54,-54,54],vmin=-.35,vmax=.9,cmap='gray_r');axs[i,j].set_title((res[i]['file']+'\n' if j==0 else '')+title);axs[i,j].set_xlabel('radial direction →');axs[i,j].set_ylabel('tangential')
 fig.suptitle('NGC 0857 candidate morphology: same sky-plane nuisance model, no host subtraction');fig.tight_layout();fig.savefig('NGC0857-morphology-models.png',dpi=130)
if __name__=='__main__':main()
