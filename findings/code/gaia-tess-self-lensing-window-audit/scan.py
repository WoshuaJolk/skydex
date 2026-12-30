import numpy as np,pandas as pd,glob
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)

from astropy.io import fits
def read(t,f='SAP_FLUX'):
 arr=[]
 for fn in sorted(glob.glob('tess/%s-*.fits'%int(t))):
  with fits.open(fn) as h:
   d=h[1].data
   tt=d['TIME'].astype(float);y=d[f].astype(float)
   mask=(d['QUALITY']==0)&np.isfinite(tt+y)&(y>0)
   if mask.sum()<50:continue
   tt=tt[mask];y=y[mask];v=(y/np.median(y)-1)*1e6
   noise=np.maximum(1,np.median(abs(np.diff(v)))*1.04836)
   dt=np.median(np.diff(tt))
   s=int(fn.split('-')[-1].split('.')[0])
   arr.append(np.array([tt,v,tt*0+noise,tt*0+dt,tt*0+s]))
 if not arr:return np.zeros((5,0))
 q=np.hstack(arr);return q[:,q[0].argsort()]
def box(data,p,w,ref=0,stepfac=6):
 good=abs(data[1])<1e5
 t,y,err,dt,sec=data[:,good]
 n=max(72,round(p*stepfac/w));P=p/n;phase=(t-ref)%p
 ind=np.rint(phase/P).astype(int)%n
 def roll(v,a,b):
  x=np.bincount(ind,weights=v,minlength=n)
  return sum(np.roll(x,i) for i in range(a,b+1))
 b=stepfac//2;m=round(.86*stepfac);h=round(1.65*stepfac)
 def value(a,b):
  mm=roll(y/err**2,a,b); ww=roll(err**-2,a,b);obs=roll(dt,a,b)
  return mm/np.maximum(1e-24,ww),1/np.maximum(1e-24,ww),obs/w
 a,bn,o=value(-b,b-1);l,l2,lo=value(-h,-m);r,r2,ro=value(m,h)
 e=np.sqrt(bn+(l2+r2)/4)
 pulse=a-(l+r)/2
 flag=(o>.58)&(lo>.38)&(ro>.38)&(e<1e7)
 snr=pulse/e
 scale=1.4826*np.median(abs(snr[flag]-np.median(snr[flag]))) if sum(flag)>4 else np.nan
 xs=np.arange(n)*P+P/2
 return xs,pulse,np.where(flag,snr/max(1.,scale),np.nan),scale
def cycle(data,p,w,tref):
 t,y,err,dt,sec=data
 k=np.rint((t-tref)/p)
 rr=(t-tref-k*p)/w
 out=[]
 for j in np.unique(k):
  q=k==j
  def stat(q):
   return np.sum(dt[q])/w, np.mean(y[q]) if q.any() else np.nan,np.sqrt(np.sum(err[q]**2))/max(1,q.sum())
  a,x,dx=stat(q&(abs(rr)<.5));b,l,dl=stat(q&(rr> -1.65)&(rr<-.86));c,r,dr=stat(q&(rr<1.65)&(rr>.86))
  if a>.55 and b>.38 and c>.38:
   e=np.sqrt(dx**2+(dl**2+dr**2)/4)
   out.append([int(j),tref+j*p,int(np.median(sec[q])),x-(l+r)/2,e])
 return np.array(out).reshape((-1,5))
def list_targets():
 f=pd.read_csv('forecasts.csv').drop_duplicates('tic')
 g=pd.read_csv('orbits.csv')
 small=f.merge(g,on=['source_id','solution_type'])
 rows=[(382044802,'control',21.705295,4.0,0.0),(272090787,'control',79.603105,4.0,0.0)]
 rows.extend([(r.tic,'forecast',r.period,r.duration_hr,r.btjd) for r in small.itertuples()])
 rows.extend([(r.tic,'long',r.period,4.0,0.0) for r in pd.read_csv('long.csv').itertuples()])
 return rows
def work(row):
 t,group,p,h,ref=row;w=h/24
 d=read(t)
 arow=dict(tic=t,group=group,period=p,width_h=h,ref=ref,n_files=len(glob.glob('tess/%d-*.fits'%t)),n_cadences=d.shape[1])
 if not d.shape[1]:return arow,[]
 x,a,z,sc=box(d,p,w,ref)
 if not np.isfinite(z).any():return arow,[]
 i=np.nanargmax(z);j=np.nanargmin(z)
 tr=ref+x[i];cy=cycle(d,p,w,tr)
 parity=cy[:,0]%2==0
 def combine(g):
  if not len(g):return np.nan
  return np.average(g[:,3],weights=g[:,4]**-2)
 signs=[combine(cy[parity]),combine(cy[~parity])]
 nt=len(cy)
 if nt>1:loo=min(combine(np.delete(cy,i,axis=0)) for i in range(nt))
 else:loo=np.nan
 arow.update(peak_time=tr,peak_ppm=a[i],peak_snr=z[i],offphase_scale=sc,dip_snr=z[j],usable_cycles=nt,n_positive=(cy[:,3]>0).sum(),odd_ppm=signs[1],even_ppm=signs[0],min_leaveone_ppm=loo)
 rows=[[t,int(q[0]),q[1],q[3],q[4]] for q in cy]
 # Inject narrow synthetic boosts for the long-period stress sample only.
 if group=='long':
  for ampl in [1000,5000]:
   ns=0;ok=0
   for shift in np.arange(1,20,2)/20:
    tref=ref+p*shift
    rr=((d[0]-tref+p*.5)%p-p*.5)/w
    if ((abs(rr)<.5)*d[3]).sum()/w<.55:continue
    ns+=1
    new=d.copy();new[1]+=ampl*(abs(rr)<.5)
    gx,ga,gz,_=box(new,p,w,ref)
    k=np.nanargmax(gz)
    if abs(gx[k]-shift*p)<.5*w and gz[k]>6:ok+=1
   arow[f'used{ampl}']=ns;arow[f'rec{ampl}']=ok
 if group=='control':
  # phase profile after subtracting a local linear fit to both shoulders
  t0,v,e,dt,sec=d;cp=np.rint((t0-tr)/p);r=(t0-tr-p*cp)/w
  pts=[]
  for k in cy[:,0]:
   mask=(cp==k)&(abs(r)<2)
   side=mask&(abs(r)>.86)&(abs(r)<1.65)
   if side.sum()<5:continue
   b=np.polyfit(r[side],v[side],1)
   u=r[mask];res=v[mask]-np.polyval(b,u)
   for j in range(-12,12):
    a=res[(6*u>=j)&(6*u<j+1)]
    if a.size:pts.append([int(k),(j+.5)*h/6,np.mean(a),len(a)])
  pd.DataFrame(pts,columns=['cycle','offset_hr','flux_ppm','n']).to_csv(f'profile-{t}.csv',float_format='%.8g',index=False)
 return arow,rows
if __name__=='__main__':
 scan=[];cycles=[]
 for row in list_targets():
  s,r=work(row);scan.append(s);cycles.extend(r)
  print(row[0],s['n_files'],round(s.get('peak_snr',0),1),flush=True)
 pd.DataFrame(scan).to_csv('search.csv',index=False,float_format='%.12g')
 pd.DataFrame(cycles,columns='tic cycle peak_time contrast_ppm formal_ppm'.split()).to_csv('cycles.csv',index=False,float_format='%.10g')
