"""Brightness of the star in every single Pan-STARRS image: aperture relative to neighbours in the same image"""
import numpy as np,glob,csv,warnings
from astropy.io import fits
from astropy.wcs import WCS
warnings.filterwarnings('ignore');T='282679289838317184'
S=list(csv.DictReader(open('near.csv')))
def run(ap=6.):    # radius in pixels of 0.25 arcsec
    o=[]
    for f in sorted(glob.glob('w/*.npz')):
        z=np.load(f);d=z['d'];w=WCS(fits.Header.fromstring(str(z['hdr'])));yr=(float(z['mjd'])-57936.875)/365.25;q={}
        for s in S:
            pr,pd=[float(s[k] or 0) for k in('pmra','pmdec')];ra=float(s['ra'])+pr*yr/3.6e6/np.cos(np.radians(59.58));de=float(s['dec'])+pd*yr/3.6e6;x,y=w.all_world2pix(ra,de,0);x-=z['x0'];y-=z['y0']
            if not(20<x<d.shape[1]-20 and 20<y<d.shape[0]-20):continue
            i,j=int(round(float(x))),int(round(float(y)));c=d[j-20:j+21,i-20:i+21];Y,X=np.mgrid[-20:21,-20:21]
            for _ in range(3):      # centre
                r2=(X+i-x)**2+(Y+j-y)**2;b=np.nanmedian(c[(r2>12**2)&(r2<19**2)]);k=r2<5**2;v=np.clip(np.nan_to_num(c[k]-b),0,None)
                if v.sum()<=0:break
                x=.5*x+.5*((X+i)[k]*v).sum()/v.sum();y=.5*y+.5*((Y+j)[k]*v).sum()/v.sum()
            r=np.sqrt((X+i-x)**2+(Y+j-y)**2);k=r<ap+.5;wt=np.clip(ap+.5-r,0,1)
            if np.isnan(c[k]).any():continue
            a=(r>12)&(r<19);sk=1.48*np.nanmedian(abs(c[a]-b));fl=((c-b)*wt)[k].sum();q[s['source_id']]=(fl,sk*np.sqrt(wt[k].sum()*(1+wt[k].sum()/a.sum())))
        o.append((str(z['filt']),float(z['mjd'])+float(z['exp'])/2/86400,float(z['exp']),q))
    return o
def cal(o,b,tgt=T):
    I=[x for x in o if x[0]==b and tgt in x[3]];M={s['source_id'] for s in S if s['source_id']!=tgt and 14.5<float(s['phot_g_mean_mag'])<18.3};M=[m for m in M if sum(m in x[3] for x in I)>.7*len(I)]
    L=np.array([[-2.5*np.log10(x[3][m][0]) if m in x[3] and x[3][m][0]>0 else np.nan for m in M] for x in I]);zp=np.nanmedian(L-np.nanmedian(L,0),1)
    for _ in range(4):m0=np.nanmedian(L-zp[:,None],0);R=L-zp[:,None]-m0;sc=1.48*np.nanmedian(abs(R),0);g=sc<np.nanmedian(sc)*1.5;zp=np.nanmedian((L-m0)[:,g],1)
    n=np.sum(np.isfinite(L[:,g]),1);R=(L-m0-zp[:,None])[:,g];ez=1.25*1.48*np.nanmedian(abs(R),1)/np.sqrt(np.maximum(n,1))
    return np.array([(x[1],x[3][tgt][0]*10**(.4*z),np.hypot(x[3][tgt][1],x[3][tgt][0]*np.hypot(e,.004))*10**(.4*z),nn) for x,z,e,nn in zip(I,zp,ez,n) if nn>=8]).T,np.nanmedian(sc[g])
if __name__=='__main__':
    o=run();w=csv.writer(open('ps1_images.csv','w'));w.writerow(['filter','mjd_mid_tai','flux','error','n_ref'])
    for b in 'griz':
        a,sc=cal(o,b);m=np.median(a[1]);print(b,len(a[0]),'images, neighbours scatter %.3f mag, star scatter %.3f, error %.3f'%(sc,1.48*np.median(abs(a[1]/m-1)),np.median(a[2]/m)));[w.writerow([b,'%.7f'%t,'%.5f'%(y/m),'%.5f'%(e/m),int(n)]) for t,y,e,n in a.T]
