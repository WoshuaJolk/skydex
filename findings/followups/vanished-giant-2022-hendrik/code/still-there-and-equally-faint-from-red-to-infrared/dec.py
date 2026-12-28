"""Giant and field stars in DECam r images: round openings of 1 arcsec radius, all images put on one scale with field stars"""
import glob,numpy as np,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
f_=lambda v:np.nan if v=='null' else float(v);L=np.array([[f_(v) for v in (l.split()[0],l.split()[1],*l.split()[5:10])] for l in open('field.tbl') if l[0] not in'\\|']);cd=np.cos(np.radians(36.714))
X=(L[:,0]-263.59529)*cd*3600;Y=(L[:,1]+36.71401)*3600;G=L[:,2];i0=np.argmin(np.hypot(X,Y));sep=np.hypot(X[:,None]-X,Y[:,None]-Y);iso=np.array([all(G[j]>G[i]+2 for j in np.where((sep[i]<3)&(sep[i]>0))[0]) for i in range(len(G))]);o={}
fig,ax=plt.subplots(1,5,figsize=(20,4.4))
for a,f in zip(ax,sorted(glob.glob('dc/c20*.fits'))):
    h=fits.open(f)[0];H=h.header;d=h.data.astype(float);w=WCS(H);t=(H['MJD']-57388)/365.25;px,py=w.all_world2pix(L[:,0]+np.nan_to_num(L[:,5])*t/3.6e6/cd,L[:,1]+np.nan_to_num(L[:,6])*t/3.6e6,0);yy,xx=np.mgrid[:d.shape[0],:d.shape[1]]
    # shift from bright field stars
    def cen(i):
        x,y=int(round(px[i])),int(round(py[i]))
        if not(12<x<d.shape[1]-12 and 12<y<d.shape[0]-12):return None
        c=d[y-6:y+7,x-6:x+7]-np.median(d[y-12:y+13,x-12:x+13]);m=np.hypot(*np.mgrid[-6:7,-6:7])<5;c=np.clip(c,0,None)*m;return (c*np.arange(-6,7)[None]).sum()/c.sum()+x-px[i],(c*np.arange(-6,7)[:,None]).sum()/c.sum()+y-py[i]
    st=[i for i in range(len(G)) if iso[i] and 15.5<G[i]<17.8 and i!=i0];s=np.array([v for v in map(cen,st) if v]);sh=np.median(s,0)
    def ap(i):
        x,y=px[i]+sh[0],py[i]+sh[1]
        if not(18<x<d.shape[1]-18 and 18<y<d.shape[0]-18):return np.nan
        s=np.s_[int(y)-16:int(y)+17,int(x)-16:int(x)+17];r=np.hypot(xx[s]-x,yy[s]-y);c=d[s];sky=np.percentile(c[(r>9)&(r<16)],30);wt=np.clip(3.8+.5-r,0,1);return ((c-sky)*wt).sum()
    o[f[4:8]]=np.array([ap(i) for i in range(len(G))]);x,y=px[i0]+sh[0],py[i0]+sh[1];q=d[int(y)-45:int(y)+46,int(x)-45:int(x)+46];sk=np.median(q);n=1.48*np.median(abs(q-sk));a.imshow(q,origin='lower',cmap='gray_r',vmin=sk-2*n,vmax=sk+12*n);a.plot(45,45,'r+',ms=34);a.set_title(Time(H['MJD'],format='mjd').iso[:10]+' r');print(f,len(st),'shift',sh.round(2),'seeing px',H['FW'])
plt.tight_layout();plt.savefig('dec.png',dpi=55)
ref='2017';k=iso&(G>15.8)&(G<18.8)&np.isfinite(o[ref])&(np.arange(len(G))!=i0)
for y in sorted(o):
    r=o[y][k]/o[ref][k];z=np.nanmedian(r);print(y,'field stars %d, spread %.3f'%(np.isfinite(r).sum(),1.48*np.nanmedian(abs(r/z-1))),'| giant / giant in 2017: %.4f'%(o[y][i0]/o[ref][i0]/z), '| 2.5 arcsec neighbour etc:',[(round(float(sep[i0,j]),1),round(float(o[y][j]/o[ref][i0]/z),3)) for j in np.argsort(sep[i0])[1:4]])
    f=[np.nanmedian(np.abs(o[y][j]))for j in [0]]
# empty places
v={y:o[y][i0]/o[ref][i0]/np.nanmedian(o[y][k]/o[ref][k]) for y in o};m=np.median([v[y] for y in('2014','2017','2019')]);print('against the middle of 2014, 2017 and 2019 (%.3f):'%m,{y:round(float(v[y]/m),3) for y in v},'| against the faintest and brightest of the three:',{y:(round(float(v[y]),3),round(float(v[y]/min(v[q] for q in('2014','2017','2019'))),3)) for y in('2024','2025')})
