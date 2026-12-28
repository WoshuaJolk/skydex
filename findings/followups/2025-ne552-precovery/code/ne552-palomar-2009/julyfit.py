"""Evaluate Gaia DR3 reference image shifts and recover the July 2009 candidate."""
import io,numpy as np,pandas as pd
from pathlib import Path
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from astropy.wcs import WCS
from astropy.io import fits
from scipy.optimize import least_squares
from scipy.ndimage import map_coordinates

def catalog():
 s=Path('july.tsv').read_text().splitlines()
 rows=[x for x in s if x and not x.startswith('#')]
 return pd.read_csv(io.StringIO('\n'.join([rows[0]]+rows[3:])),sep='\t',na_values=['',' '],skipinitialspace=True).dropna().query("14.5<=Gmag<=18.9 & RUWE<1.4").copy()
def places(g,mjd):
 t=Time(mjd,format="mjd",scale="utc")
 x,y,z=get_body_barycentric('earth',t).xyz.to_value('au')
 dt=t.jyear-2016.
 a,d=np.radians(g.RA_ICRS),np.radians(g.DE_ICRS)
 p=np.maximum(g.Plx,0)
 ra=g.RA_ICRS+(g.pmRA*dt+p*(x*np.sin(a)-y*np.cos(a)))/(3600000*np.cos(d))
 de=g.DE_ICRS+(g.pmDE*dt+p*((x*np.cos(a)+y*np.sin(a))*np.sin(d)-z*np.cos(d)))/3600000
 return ra.values,de.values
def mad(v,axis=None):
 return 1.4826*np.nanmedian(abs(v-np.nanmedian(v,axis=axis,keepdims=True)),axis=axis)
def patch(im,w,ra,de):
 x,y=w.all_world2pix(ra,de,0)
 a,b=int(np.rint(x)),int(np.rint(y))
 z=im[b-10:b+11,a-10:a+11].astype(float)
 if z.shape!=(21,21) or not np.isfinite(z).all():return
 med=np.median(z);sig=mad(z)
 if sig<=0:return
 j,i=np.mgrid[-10:11,-10:11]
 return (z-med)/sig,i+a-x,j+b-y
def star(q,w,ra,de):
 z,u,v=q
 model=lambda x:x[0]+x[1]*np.exp(-((u-x[2])**2+(v-x[3])**2)/(2*x[4]**2))
 a=least_squares(lambda x:(model(x)-z).ravel(),[0,z.max(),0,0,.9],bounds=([-np.inf,0,-3,-3,.4],[np.inf,np.inf,3,3,2.0]))
 b,c,dx,dy,s=a.x
 if c<6 or s<.56 or s>1.5 or np.hypot(dx,dy)>2 or np.linalg.norm(a.fun)>75:return
 x,y=w.all_world2pix(ra,de,0)
 r,d=w.all_pix2world(x+dx,y+dy,0)
 return (r-ra)*3600*np.cos(np.radians(de)),(d-de)*3600,s,c
def prepare():
 g=catalog();sc=pd.read_csv('ptf_target.csv').query("date=='2009-07-22'").rename(columns={'pra':'ra_both','pde':'dec_both','mjd':'mid'}).reset_index(drop=True)
 rr=[];meta=[];poses=[]
 steps=np.array([(0,0)]+[(i*14,j*14) for i in range(-7,8)for j in range(-7,8) if np.hypot(i,j)>=2])
 for t,r in sc.iterrows():
  im,hdr=fits.getdata(str(r.expid)+'.fits',header=True)
  w=WCS(hdr)
  ra,de=places(g,r.mid)
  for k,(a,d) in enumerate(zip(ra,de)):
   p=patch(im,w,a,d)
   if p is None:continue
   m=star(p,w,a,d)
   if m is None:continue
   east,north,s,c=m
   rr.append([t,g.Source.iloc[k],a,d,g.Gmag.iloc[k],np.hypot((r.ra_both-a)*np.cos(np.radians(d)),r.dec_both-d)*3600,east,north,s,c])
  h=np.array(rr)
  sub=h[h[:,0]==t];off=np.median(sub[:,6:8],axis=0);psf=np.median(sub[:,8])
  a=r.ra_both+off[0]/3600/np.cos(np.radians(r.dec_both));d=r.dec_both+off[1]/3600
  x,y=w.all_world2pix(a,d,0)
  der=(w.all_world2pix([[a+1/3600/np.cos(np.radians(d)),d],[a,d+1/3600]],0)-[x,y])
  meta.append([psf,*der.ravel()])
  ss=[]
  for e,n in steps:
   v=patch(im,w,a+e/3600/np.cos(np.radians(d)),d+n/3600)
   ss.append(np.full((3,21,21),np.nan) if v is None else np.asarray(v))
  poses.append(ss)
  print(t,len(g),len(sub),'median',off,'scatter',mad(sub[:,6:8],0),'psf',psf,'inner',np.sum(sub[:,5]<300),np.median(sub[sub[:,5]<300,6:8],axis=0),flush=True)
 pd.DataFrame(rr,columns='frame Gaia ra dec G dist east north psf peak'.split()).to_csv('ptf_stars.csv',index=False)
 np.savez_compressed('ptf_fields.npz',meta=meta,steps=steps,stamps=np.asarray(poses,dtype=np.float32))
if __name__=='__main__':prepare()
