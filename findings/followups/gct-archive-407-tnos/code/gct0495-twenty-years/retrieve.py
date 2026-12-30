"""Optional validation against the public FITS files. Run inside this directory."""
import requests,warnings
from sample import *
from local import search
extras=[]
from scipy.ndimage import maximum_filter
warnings.filterwarnings('ignore',category=Warning,module='astropy')
def get(url,sha):
 x=requests.get(url,timeout=200)
 x.raise_for_status()
 assert hashlib.sha256(x.content).hexdigest()==sha, 'Different bytes. Check archive version before comparing.'
 return fits.open(io.BytesIO(x.content),memmap=False)
def region(h,p):
 w=WCS(h.header,naxis=2)
 x,y=w.all_world2pix([p],0)[0];ny,nx=h.shape
 i,j=np.clip(np.rint([x,y]).astype(int),100,[nx-101,ny-101])
 D=w.all_world2pix(np.array(p)+np.eye(2)/[3600*np.cos(np.radians(p[1])),3600],0)-[x,y]
 return h.section[j-100:j+101,i-100:i+101],np.array([x-i+100,y-j+100]),D
trials=pd.read_csv('trial.csv')
data=pd.read_csv('signal.csv')
expected=np.loadtxt('grid.csv',delimiter=',')
for k,v in data.groupby('key'):
 r=trials[trials.key==k].iloc[0]
 with get(v.url.iloc[0],v.sha.iloc[0]) as fitsfile:
  im,c,D=region(fitsfile[-1],[r.ra,r.de])
  im=im.astype('f4');p=np.array([r.dra,r.dde])
  for b in v.itertuples():
   s,z,stamp=measure(im,c if b.orbit=='joint' else c-p@D,D,b.fwhm)
   assert np.allclose(z,expected[b.Index],atol=.001,equal_nan=True)
   assert abs(s['offset']-b.offset)<.002
   if b.orbit=='joint' and Path(k+'.csv').exists():
    assert np.allclose(stamp,np.loadtxt(k+'.csv',delimiter=',')[:121],atol=.001)
  extras.extend(search(k,im,c,D,b.fwhm,r))
  a=im.astype(float);a[~np.isfinite(a)]=np.nanmedian(a)
  u=v.fwhm.iloc[0]/2.355
  z=gaussian_filter(a,u)-gaussian_filter(a,3*u)
  field=z[30:-30,30:-30]
  z=(z-np.median(field))/(1.4826*np.median(abs(field-np.median(field))))
  y,x=np.where((maximum_filter(z,size=5)==z)&(z>3))
  pos=(np.c_[x,y]-c)@np.linalg.inv(D)
  inside=np.linalg.norm(pos+p,axis=1)<=4
  print(k,'local peaks near CFHT prediction',inside.sum(),np.linalg.norm(pos[inside],axis=1))
t=pd.read_csv('itf.csv').rename(columns={'dec':'de'})
t['key']=['T09-1','T09-2']
q=pd.concat([trials,t]).set_index('key')
ref=pd.read_csv('refmeasure.csv');rg=np.loadtxt('refgrid.csv',delimiter=',')
for record in map(json.loads,Path('ps1.txt').read_text().splitlines()):
 d=Path(record['file']).name
 with get(record['url'],record['sha']) as f:
  for row in ref[(ref.date==d[4:14])&(ref.band==d[15])].itertuples():
   r=q.loc[row.key]
   im,c,D=region(f[-1],[r.ra,r.de])
   s,z,stamp=measure(im,c,D,4.5)
   assert np.allclose(z,rg[row.Index],atol=.001,equal_nan=True)
   if row.band=='r' and Path(row.key+'.csv').exists():
    assert np.allclose(stamp,np.loadtxt(row.key+'.csv',delimiter=',')[121:],atol=.001)
  print(d,'passed')

fresh=pd.DataFrame(extras).sort_values(['key','grid']).reset_index(drop=True)
old=pd.read_csv('local.csv').sort_values(['key','grid']).reset_index(drop=True)
assert fresh.key.equals(old.key)
for col in ('grid','n','miss','peak','east','north'):
 assert np.allclose(fresh[col],old[col],atol=.001,equal_nan=True)
print('Archive images and local peak tests agree.')
