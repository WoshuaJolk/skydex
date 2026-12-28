"""One common sky offset, separate nonnegative amplitudes and backgrounds in each warp.
Control experiments include the same centroid search as the primary one."""
import numpy as np,pandas as pd
from scipy.optimize import least_squares
def mad(x):return 1.4826*np.median(np.abs(x-np.median(x,axis=0)),axis=0)
def run():
 a=np.load('ptf_fields.npz'); m=a['meta']
 d=a['stamps'].astype(float); keep=np.isfinite(d).all(axis=(0,2,3,4))
 z,u,v=d[:,keep].transpose(2,1,0,3,4).reshape(3,sum(keep),2,-1)
 steps=a['steps'][keep];u,v=u.astype(float),v.astype(float)
 sig=m[:,0,None];der=m[:,1:].reshape(-1,2,2)
 records=pd.read_csv('ptf_target.csv').query("date=='2009-07-22'").rename(columns={'pra':'ra_both','pde':'dec_both','mjd':'mid'}).reset_index(drop=True)
 epoch=records.mid.mean()
 ra,de=records.ra_both.values,records.dec_both.values
 arc=np.array([(ra-ra.mean())*np.cos(np.radians(de))*3600,(de-de.mean())*3600]).T
 def runfit(k,mask=np.array([0,1]),inject=None,velocity=1):
  def shape(x):
   q=np.einsum('ij,ijk->ik',x+arc*(velocity-1),der)[:,:,None]
   return np.exp(-((u[k]-q[:,0])**2+(v[k]-q[:,1])**2)/(2*sig**2))
  data=z[k].copy()
  if inject is not None:data+=shape(np.zeros(2))*inject[:,None]
  data-=data.mean(1,keepdims=True)
  def res(x,full=False):
   g=shape(x);g-=g.mean(1,keepdims=True)
   amp=(g*data).sum(1)/(g*g).sum(1)
   score=amp*np.sqrt((g*g).sum(1))
   amp=np.maximum(amp,0)
   if full:return amp,score
   return (data-g*amp[:,None])[mask].ravel()
  r=least_squares(res,[0,0],bounds=(-1.5,1.5),ftol=1e-10)
  amp,scores=res(r.x,True)
  return np.array([*r.x,np.linalg.norm(np.maximum(scores[mask],0)),*amp,*scores])
 base=runfit(0);print('joint',base,'arc',arc)
 others=[]
 for j in range(2):
  for mode,mask in [('alone',[j]),('omit',np.delete(np.arange(2),j))]:
   q=runfit(0,np.asarray(mask))
   others.append([mode,j,*q]);print(mode,j,q[:3])
 stationary=runfit(0,velocity=0);print('stationary',stationary[:3])
 results=[];rec=[]
 srows=[]
 for i in range(1,len(z)):
  v0=runfit(i);v1=runfit(i,inject=base[3:5])
  srows.append(runfit(i,velocity=0))
  results.append([*steps[i],*v0,*v1])
  rec.append(v1[:2])
 rec=np.asarray(rec)
 vv=np.array(results)
 print('control fields',len(rec),'equal/higher',sum(vv[:,4]>=base[2]),'bias',np.median(rec,0),'MAD',mad(rec),'abs68',np.percentile(abs(rec),68,axis=0),'r68',np.percentile(np.linalg.norm(rec,axis=1),68))
 cols='east north score amp1 amp2 response1 response2'.split()
 pd.DataFrame(srows,columns=cols).to_csv("july_stationary.csv",index=False)
 pd.DataFrame([['joint',-1,*base],['stationary',-1,*stationary],*others],columns=['mode','frame']+cols).to_csv('julycentroids.csv',index=False)
 pd.DataFrame(results,columns=['control_E','control_N']+cols+['injected_'+q for q in cols]).to_csv('july_injections.csv',index=False)
 stars=pd.read_csv('ptf_stars.csv')
 med=stars.groupby('frame')[['east','north']].median()
 ref=stars[['east','north']].values-med.loc[stars.frame].values
 pos=np.array([ra.mean()+base[0]/3600/np.cos(np.radians(de.mean())),de.mean()+base[1]/3600])
 err=np.hypot(mad(ref),np.percentile(abs(rec),68,axis=0))
 print('position',epoch,pos,'field scatter',mad(ref),'axis err',err)
 pd.DataFrame([[epoch,*pos,*base[:2],*mad(ref),*err,len(rec),sum(vv[:,4]>=base[2]),np.percentile(np.linalg.norm(rec,axis=1),68)]],columns='mjd_utc ra_deg dec_deg offset_E offset_N field_E field_N err_E err_N controls as_high r68'.split()).to_csv('julycandidate.csv',index=False)
if __name__=='__main__':run()
