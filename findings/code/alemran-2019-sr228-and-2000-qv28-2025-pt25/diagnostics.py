"""Evaluate fixed sky offsets and old background images. Use after measure.py --plots."""
from measure import *
from scipy.ndimage import gaussian_filter
def references():
 refs=rows('ref.csv');ps=rows('ps.csv');inp=rows('image-inputs.csv');out=[]
 for r in ps+[p for p in inp if p['file'].startswith(('220918_072','221020','221023','240318','240319','240416_023','240417_012','240416_235'))]:
  f=r['file']
  key=('ps22' if f.startswith('o98') else 'ps24') if f.startswith('o') else next(p['id'] for p in refs if f[:6]==p['id'][:6] and (f[:6]!='240416' or f==p['id']))
  a,b=[float(r.get('mpc_'+k,'') or r[k]) for k in ['ra','dec']]
  with fits.open(cache/('r'+key+'.fits')) as h:
   w=WCS(h[0].header);im=h[0].data.astype(float); p=w.all_world2pix([[a,b]],0)[0]
   inv=np.linalg.inv(matrix(w,p))
   z=score(im,p,1.35/.261/2.355,[0,0],inv)
   out.append(dict(file=f,reference=key,ra=a,dec=b,forced=round(z[0],3),n=np.isfinite(z[1:]).sum(),higher=(z[1:]>=z[0]).sum()))
 save('background.csv',out)
def groups(data):
 # Same (east, north) offsets across all exposures. No optimization over shifts. All groups exploratory.
 tests={'September 18':['220918'],'October 20':['221020'],'October 23':['221023'],'October 20 and 23':['221020','221023'],'All usable 2022 DECam':['22'],'ZTF October 4':['ztf'],'March 18 and 19':['2403'],'April 16 early':['240416_01','240416_02'],'April 16 and 17 late':['240416_23','240417_00'],'All 2024 DECam except blended':['2403','240416','240417_00']}
 out=[]
 for tag,pre in tests.items():
  v=np.array([data[k] for k in data if k.startswith(tuple('controls_'+t for t in pre))]);total=v.sum(0)
  joint=total/np.sqrt(len(v));lo=v.min(0)
  def ranks(x):
   return np.isfinite(x[1:]).sum(),(x[1:]>=x[0]).sum(),round(x[0],3)
  n,g,s=ranks(joint);n2,g2,s2=ranks(lo)
  out.append(dict(group=tag,frames=len(v),offsets=n,scaled_sum=s,as_high=g,weakest=s2,weakest_as_high=g2))
  print(tag,len(v),n,s,g,s2,g2)
 save('translated.csv',out)
if __name__=='__main__':
 groups(np.load('images.npz'));references()
