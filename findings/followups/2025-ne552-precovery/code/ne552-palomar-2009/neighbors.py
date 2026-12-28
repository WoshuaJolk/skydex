import pandas as pd,numpy as np,gzip,hashlib
from pathlib import Path
from jplephem.spk import SPK
from astropy.time import Time
eph=SPK.open('de440s.bsp');au=149597870.7
gm=np.array([.00029591220828559115,4.9125001948893e-11,7.2434523326441e-10,8.9970113901999e-10,9.5495486955508e-11,2.8253458408339e-7,8.459706073245e-8,1.292024825783e-8,1.524357347885e-8])
def catalog():
 rows=[]
 f=Path('Distant.txt')
 if not f.exists():
  import requests
  q=requests.get('https://www.minorplanetcenter.net/iau/MPCORB/Distant.txt',timeout=90)
  q.raise_for_status();f.write_bytes(q.content)
 print('MPC SHA-256',hashlib.sha256(f.read_bytes()).hexdigest())
 with f.open("rt",errors="ignore") as fh:
  for l in fh:
   try:
    if float(l[92:103])<12:continue
    M,w,O,i,e,n,a=map(float,l[26:103].split())
    k=l[20:25]
    from datetime import datetime
    ep=(datetime((ord(k[0])-55)*100+int(k[1:3]),int(k[3],36),int(k[4],36))-datetime(1858,11,17)).days
   except:continue
   rows.append(['MPC',l[166:194].strip(),ep,a,e,i,w,O,M])
 d=pd.DataFrame(rows,columns='cat name epoch a e inc w Om M'.split())
 d=d[(d.e<1)&(d.epoch>35000)&(d.epoch<61700)].reset_index(drop=True)
 return d
def norm(x):return np.linalg.norm(x,axis=-1)
def start(d):
 t=d.epoch.values
 M,w,O,i=np.deg2rad(d[['M','w','Om','inc']].to_numpy().T)
 a,e=d.a.values,d.e.values
 M=(M+np.pi)%(2*np.pi)-np.pi
 E=np.where(M>0,np.pi,-np.pi)
 for _ in range(24):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 c,s=np.cos,np.sin
 ob=np.deg2rad(84381.448/3600)
 rot=np.array([[1,0,0],[0,c(ob),s(ob)],[0,-s(ob),c(ob)]])
 P=np.column_stack([c(w)*c(O)-s(w)*s(O)*c(i),c(w)*s(O)+s(w)*c(O)*c(i),s(w)*s(i)])@rot
 Q=np.column_stack([-s(w)*c(O)-c(w)*s(O)*c(i),-s(w)*s(O)+c(w)*c(O)*c(i),c(w)*s(i)])@rot
 x0,v0=eph[0,10].compute_and_differentiate(t+2400000.5)
 x=(a*(c(E)-e))[:,None]*P+(a*np.sqrt(1-e*e)*s(E))[:,None]*Q+x0.T/au
 v=np.sqrt(gm[0]/a)[:,None]*(-s(E)[:,None]*P+(np.sqrt(1-e*e)*c(E))[:,None]*Q)/(1-e*c(E))[:,None]+v0.T/au
 return x,v
def accel(x,p):
 a=0.
 for b,k in zip(p,gm):
  y=b-x;a+=y*(k/norm(y)**3)[:,None]
 return a
def old(d):
 x,v=start(d)
 rem=d.epoch.values.copy().astype(float)
 for sign in [1,-1]:
  t=61200.-sign*np.arange(0,abs(min(rem)-61200)+32,8.)[::-1] if sign==1 else np.arange(61704.,61199.,-8.)
  pos=np.stack([eph[0,p].compute(t+2400000.5).T/au for p in [10,1,2,3,4,5,6,7,8]],axis=1)
  for j in range(len(t)-1):
   I=(rem-t[j+1])*sign<0
   if not I.any():continue
   h=(t[j+1]-rem[I])[:,None];r=x[I];u=v[I]
   a=accel(r,pos[j])
   b=accel(r+u*h/2+a*h*h/8,(pos[j]+pos[j+1])*.5)
   c=accel(r+u*h+b*h*h/2,pos[j+1])
   x[I]=r+u*h+h*h*(a+2*b)/6
   v[I]=u+h*(a+4*b+c)/6
   rem[I]=t[j+1]
 assert np.all(rem==61200)
 return x,v
def screen(d):
 x,v=start(d)
 m=d.epoch.values!=61200
 x[m],v[m]=old(d[m])
 print('elliptical inputs',d.groupby('cat').size().to_dict(),flush=True)
 from geom import sky
 u=pd.read_csv('positions.csv').query("mjd<61199 and site in ['W84','X05','F51']")
 p=pd.read_csv('ptf_target.csv')[['mjd','pra','pde']].copy()
 z=pd.read_csv('scores.csv').query("status=='usable'")[['mid','ra_both','dec_both']].copy()
 p.columns=z.columns=['mjd','ra','dec']
 z['site']='F51'
 p['site']='I41'
 obs=pd.concat([u,p,z],ignore_index=True)
 obs['source']='2025 NE552'
 tm,ob,_,ok=sky(obs.mjd.values,obs.site.values)
 assert ok.all()
 obs['tdb']=tm
 obs[['x','y','z']]=ob
 t=np.arange(61200.,54700,-4.)
 found=[]
 pos=np.stack([eph[0,p].compute(t+2400000.5).T/au for p in [10,1,2,3,4,5,6,7,8]],axis=1)
 for j in range(0,len(t)-2,2):
  a=accel(x,pos[j])
  for row in obs.itertuples():
   if not t[j+2]<=row.tdb<t[j]:continue
   station=np.array([row.x,row.y,row.z])
   y=x-station
   for _ in range(3):
    dt=row.tdb-t[j]-norm(y)/173.1446327
    y=x-station+dt[:,None]*v+.5*dt[:,None]**2*a
   ra,de=np.deg2rad([row.ra,row.dec])
   u=np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)])
   sep=norm(y/norm(y)[:,None]-u)*206264.806
   ek=(d.name==row.source).to_numpy()
   own=sep[ek][0]
   sep[ek]=np.inf
   i=np.argmin(sep)
   found.append([row.source,row.mjd,row.site,row.ra,row.dec,d.name.iloc[i],sep[i],own])
  b=accel(x-4*v+8*a,pos[j+1]);c=accel(x-8*v+32*b,pos[j+2])
  x=x-8*v+64*(a+2*b)/6;v=v-8*(a+4*b+c)/6

 f=pd.DataFrame(found,columns='source mjd site ra dec nearest_other sep_arcsec own_catalog_sep_arcsec'.split()).sort_values('mjd')
 assert len(f)==len(obs)
 print(f.groupby(['source','site']).agg({'sep_arcsec':['count','min'],'own_catalog_sep_arcsec':['min','max']}))
 f.to_csv('nearest.csv',index=False)
if __name__=='__main__':screen(catalog())
