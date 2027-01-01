import zread,gzip,io,sys,numpy as np
from astropy.io import fits; from astropy.wcs import WCS; import warnings; warnings.filterwarnings('ignore')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, pandas as pd
from scipy.ndimage import map_coordinates
from fetch_cut import ROOT,POS
_ix={}
def load(k,nm):
    if nm not in _ix.get(k,{}): _ix[k]=zread.index(ROOT+k+'.zip')
    b=zread.read(ROOT+k+'.zip',_ix[k][nm]); return fits.open(io.BytesIO(gzip.decompress(b)))[0]
def names(k): return list(zread.index(ROOT+k+'.zip'))
def stamp(h,ra,de,half=100,px=1.5,dx=0,dy=0):
    w=WCS(h.header); g=np.arange(-half,half+.1,px); X,Y=np.meshgrid(-g[::1],g)   # x axis: west at right => east left
    r=ra+(X+dx)/3600/np.cos(np.radians(de)); d=de+(Y+dy)/3600; x,y=w.all_world2pix(r,d,0)
    return map_coordinates(np.nan_to_num(h.data.astype(float)),[y,x],order=1,mode='constant')
if __name__=='__main__':
    k=sys.argv[1]; half=float(sys.argv[2]); want=sys.argv[3].split(','); have={n.split('_')[0]:n for n in names(k)}
    e=pd.read_csv(f'tables/exps_{k}.csv'); e['p']=e.series+e.platenum.astype(str).str.zfill(5); e=e.set_index('p')
    want=[w for w in want if w in have]; nc=5; nr=-(-len(want)//nc); f,ax=plt.subplots(nr,nc,figsize=(3.2*nc,3.35*nr)); ax=np.ravel(ax)
    for a in ax: a.axis('off')
    for a,p in zip(ax,want):
        s=stamp(load(k,have[p]),*POS[k],half=half); v=s[s!=0]; 
        if v.size<10: continue
        lo,hi=np.percentile(v,[5,99.7]); a.imshow(s,origin='lower',cmap='gray_r',vmin=lo,vmax=hi,extent=[half,-half,-half,half])
        for q in((14,0),(-14,0),(0,14),(0,-14)): a.plot([q[0],q[0]*2],[q[1],q[1]*2],'r-',lw=1)
        r=e.loc[p]; r=r.iloc[0] if hasattr(r,'iloc') and getattr(r,'ndim',1)>1 else r
        a.set_title(f'{p} {str(r.expdate)[:16]}\nlim {max(r.limMagApass if r.limMagApass==r.limMagApass else 0,r.limMagAtlas if r.limMagAtlas==r.limMagAtlas else 0):.1f} exp {r.exptime:.0f}',fontsize=8)
    plt.tight_layout(); plt.savefig(sys.argv[4],dpi=75)
